"""Sealed common-random-number comparison. Run with single-threaded NumPy."""
from pathlib import Path
import hashlib
import numpy as np
import operator, csv, time, sys
import hazel, larch, unseen

ROOT=Path(__file__).resolve().parent
OUT=ROOT/'results'
METHODS=['hazel','larch','moss','greedy']


def verify():
    for lock in ['design','proposals','analysis']:
        for line in (ROOT/'records'/(lock+'.sha256')).read_text().splitlines():
            digest,name=line.split()
            if hashlib.sha256((ROOT/name).read_bytes()).hexdigest()!=digest:
                raise ValueError('Digest mismatch in '+name)


def control(K,T,optimistic):
    n=np.ones(K)
    sums=np.empty(K)
    for i in range(K):
        sums[i]=yield i
    if optimistic:
        m=np.arange(1,T+1,dtype=float)
        bonus=np.r_[0.,np.sqrt(np.maximum(0.,np.log(T/(K*m)))/m)]
        idx=np.ones(K,dtype=int)
        for _ in range(T-K):
            j=int(np.argmax(sums/n+bonus[idx]))
            sums[j]+=yield j
            idx[j]+=1
            n[j]+=1
    else:
        for _ in range(T-K):
            j=int(np.argmax(sums/n))
            sums[j]+=yield j
            n[j]+=1


def simulate(name, array, Q, seed):
    T,K=array.shape
    rng=np.random.default_rng(seed)
    actions=np.empty(T,dtype=np.uint16)
    start=time.process_time_ns()
    if name in ('hazel','larch'):
        gen=(hazel if name=='hazel' else larch).policy(K,T,Q,rng)
    else:
        gen=control(K,T,name=='moss')
    val=next(gen)
    for t in range(T):
        arm=operator.index(val)
        if not 0<=arm<K:
            raise ValueError((name,t,arm))
        actions[t]=arm
        if t+1<T:
            val=gen.send(float(array[t,arm]))
    elapsed=time.process_time_ns()-start
    gen.close()
    return actions,elapsed


def save(name,records):
    with (OUT/name).open('w',newline='') as f:
        writer=csv.DictWriter(f, fieldnames=list(records[0]))
        writer.writeheader()
        writer.writerows(records)


def main(panel):
    verify()
    rows,paths=[],[]
    tasks=list(unseen.tasks(panel))
    assert len(tasks)==72
    for index,task in enumerate(tasks):
        K,T,Q=task['K'],task['T'],task['Q']
        means=np.asarray(task['means'])
        assert means.shape==(K,)
        gap=means.max()-means
        for p in range(4):
            arr=unseen.draw(task,p)
            assert arr.shape==(T,K) and np.isfinite(arr).all() and arr.min()>=0 and arr.max()<=1
            seed=int(np.random.default_rng([146389,task['seed'],p]).integers(0,2**63-1))
            digest=hashlib.sha256(np.ascontiguousarray(arr).tobytes()).hexdigest()
            for j in range(4):
                name=METHODS[(p+index+j)%4]
                action,cpu=simulate(name,arr,Q,seed)
                rows.append(dict(panel=panel,family=task['family'],seed=task['seed'],path=p,
                                 K=K,T=T,Q=Q,private=seed,method=name,loss=gap[action].mean(),
                                 final=gap[action[-1]],cpu_ns=cpu,reward_sha256=digest))
                paths.append(action)
        if (index+1)%12==0:
            print(panel,index+1,flush=True)
    save(panel+'.csv',rows)
    np.savez_compressed(OUT/(panel+'.npz'),arms=np.concatenate(paths),
                        lengths=np.array([len(x) for x in paths]))


if __name__=='__main__':
    OUT.mkdir(exist_ok=True)
    for pan in sys.argv[1:] or ['first','stress']:
        main(pan)

