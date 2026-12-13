"""Run from this directory with the locked submissions and fixed seeds."""
from pathlib import Path
import ctypes as C
import hashlib, itertools, math, os, shutil, subprocess, sys, tempfile, time
import numpy as np

root = Path(__file__).resolve().parent
os.chdir(root)
out = Path("results")
out.mkdir(exist_ok=True)
names = np.array(["MOSS","Greedy","Kernel","Bucket","Bucket-pooled","Cedar","Cedar-pooled","Iris","Iris-pooled"])

def data():
    rng = np.random.default_rng(int(Path("records/seed").read_text().strip(),16))
    d = {key:np.zeros(96,dtype=int) for key in ["panel","family","k","horizon"]}
    for key in ["Q","amplitude","length","scale","block"]:
        d[key] = np.zeros(96)
    d["theta"]=np.zeros((96,40))
    d["mu"]=np.zeros((96,40))
    d["gram"]=np.zeros((96,40,40))
    for j,(panel,f,k,t) in enumerate(itertools.product([0,1],[1,2,3,4],[5,10,20,40],[384,1024,2048])):
        for key,x in zip(("panel","family","k","horizon"),(panel,f,k,t)):
            d[key][j]=x
        th=2*np.pi*rng.permutation(np.arange(k)+rng.uniform(-.4,.4,k))/k
        ell=rng.uniform(.35,1.25)
        s=rng.uniform(.04,.30)
        z=2*math.sqrt(3)*np.abs(np.sin((th[:,None]-th[None,:])/2))/ell
        G=(1+z)*np.exp(-z)
        y=np.linalg.cholesky(G)@rng.standard_normal(k)
        if f==3: y-=2*G[:,rng.integers(k)]
        if f==4: y[rng.integers(k)]-=2.5
        y=(y-y.min())/np.ptp(y)
        d["mu"][j,:k]=.5+s*(2*y-1)
        d["theta"][j,:k]=th
        d["gram"][j,:k,:k]=G
        d["length"][j]=ell
        d["scale"][j]=s
        if panel==0:
            if f==2: d["amplitude"][j]=rng.uniform(.025,.19)
            if f==3: d["block"][j]=rng.integers(t-math.ceil(t/16)+1)
            q=[0,t*d["amplitude"][j]**2/3,math.ceil(t/16)/4,t/4][f-1]
        else: q=[.1+(t-1)/32,t*.18**2,t*.8**2*.15/.85,math.ceil(t/8)/4][f-1]
        d["Q"][j]=q
    for key in ["uniform","coin"]: d[key]=rng.random((96,4,2048))
    return d

def build(temp):
    # Count calls without changing the reported values of read().
    for fname in ("controls.hpp","engine.cpp","iris.hpp","cedar.hpp"):
        shutil.copy2(fname,temp)
    h=Path("base.hpp").read_text()
    assert h.count("return pooled?")==1
    h=h.replace("explicit Memory(", "mutable long long requests=0, populated=0, changed=0, older=0;\n    explicit Memory(")
    h=h.replace("return pooled?", """++requests;
        populated+=(percell.at(i).at(cell)>=0);
        changed+=(percell.at(i).at(cell)!=latest.at(i));
        older+=(percell.at(i).at(cell)>=0 && percell.at(i).at(cell)!=latest.at(i));
        return pooled?""")
    (temp/"base.hpp").write_text(h)
    lib=temp/"trial.dylib"
    subprocess.run(["clang++","-O3","-std=c++17","-fno-fast-math","-ffp-contract=off","-shared","-fPIC",str(temp/"engine.cpp"),"-o",str(lib)],check=True)
    dll=C.CDLL(str(lib))
    f=dll.trial
    f.argtypes=[C.c_int]*6+[C.c_double]*2+[C.c_void_p]*8
    f.restype=C.c_int
    return f

def run(fn,d):
    size=(len(names),96,4,2048)
    actions=np.full(size,-1,np.int32)
    prob=np.zeros(size)
    lost=np.zeros(size)
    counts=np.zeros((*size[:3],4),np.int64)
    regret=np.zeros(size[:3])
    cpu=np.zeros(size[:3])
    for j in range(96):
        panel,f,k,t,start=[int(d[key][j]) for key in ["panel","family","k","horizon","block"]]
        mu=d["mu"][j,:k]
        for r in range(4):
            for c in (np.arange(len(names))+4*j+r)%len(names):
                p=(c,j,r)
                args=(int(c),panel,f,k,t,start,d["Q"][j],d["amplitude"][j],
                      d["gram"][j].ctypes.data,d["mu"][j].ctypes.data,
                      d["uniform"][j,r].ctypes.data,d["coin"][j,r].ctypes.data,
                      actions[p].ctypes.data,lost[p].ctypes.data,prob[p].ctypes.data,counts[p].ctypes.data)
                ts=time.process_time_ns()
                code=fn(*args)
                cpu[p]=1e-9*(time.process_time_ns()-ts)
                if code:
                    raise RuntimeError(f"Engine error {code} on {names[c]}, objective {j}, draw {r}")
                regret[p]=(mu[actions[p][:t]]-mu.min()).mean()
    return dict(names=names,actions=actions,loss=lost,probabilities=prob,regret=regret,counts=counts,cpu=cpu)

if __name__=="__main__":
    for m in ["lock","drafts","finals","benchmark"]:
        subprocess.run(["shasum","-a","256","-c",f"records/{m}.sha256"],check=True)
    d=data()
    replay="--replay" in sys.argv
    if not replay:
        if (out/"paths.npz").exists(): raise RuntimeError("Results exist. Use --replay.")
        np.savez_compressed(out/"data.npz",**d)
    with tempfile.TemporaryDirectory() as scratch:
        y=run(build(Path(scratch)),d)
    if replay:
        with np.load(out/"data.npz") as ref:
            for k in d: np.testing.assert_array_equal(d[k],ref[k])
        with np.load(out/"paths.npz") as ref:
            for k in y:
                if k!="cpu": np.testing.assert_array_equal(y[k],ref[k])
        print("Exact replay for all actions, observations, probabilities and mechanism counts.")
    else:
        np.savez_compressed(out/"paths.npz",**y)
        print("Results stored, valid actions", (y["actions"]>=0).sum())

