"""Companion summaries for the locked paired experiment."""
import numpy as np
import csv
from pathlib import Path
import os
os.chdir(Path(__file__).resolve().parent)
out=Path("results")
def emit(name,rows):
    with (out/(name+".csv")).open("w",newline="") as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
with np.load(out/"data.npz") as d:
    group=d["family"]
    panel=d["panel"]
    horizon=d["horizon"]
with np.load(out/"paths.npz") as z:
    names=z["names"]
    regret=z["regret"].mean(axis=2)
    counts=z["counts"]
    actions=z["actions"]
    cpu=z["cpu"]
labels=["fixed","responsive"]
summary=[]
contrasts=[]
families=[]
weights=[]
for b in range(2):
    sel=np.flatnonzero(panel==b)
    fam=[sel[group[sel]==i] for i in range(1,5)]
    assert all(len(v)==12 for v in fam)
    rng=np.random.default_rng(194501)
    boot=np.concatenate([rng.choice(idx,size=(20000,12),replace=True) for idx in fam],axis=1)
    n=int(horizon[sel].sum())*4
    for i,name in enumerate(names):
        vals=regret[i,sel]
        req,pop,alt,old=counts[i,sel].sum(axis=(0,1))
        record=dict(panel=labels[b],method=name,mean=vals.mean(),p90=np.quantile(vals,.90),
                    actions=n,cpu_us_per_step=1e6*cpu[i,sel].sum()/n,
                    requests=int(req),cell_hits=int(pop),different_from_latest=int(alt),populated_diff=int(old))
        summary.append(record)
        for f,idx in enumerate(fam):
            families.append(dict(panel=labels[b],family=f+1,method=name,mean=regret[i,idx].mean()))
        if name in ("Bucket","Iris","Cedar"):
            controls=[0,1,2,i+1]
            if name!="Bucket": controls.append(3)
            if name=="Cedar": controls.append(7)
            for c in controls:
                dif=regret[i]-regret[c]
                scores=dif[sel]
                avg=scores.mean()
                left,right=np.quantile(dif[boot].mean(1),[.025,.975])
                count=int(np.sum(actions[i,sel]!=actions[c,sel]))
                contrasts.append(dict(panel=labels[b],method=name,control=names[c],mean=avg,lo=left,hi=right,
                                     wins=int(np.sum(scores< -1e-12)),ties=int(np.sum(abs(scores)<=1e-12)),
                                     losses=int(np.sum(scores>1e-12)),actions_differ=count,share=count/n))
                if c==i+1:
                    for k,idx in enumerate(fam):
                        weights.append(dict(panel=labels[b],method=name,family=k+1,
                                            difference=dif[idx].mean(),
                                            share_different=np.sum(actions[i,idx]!=actions[c,idx])/(4*horizon[idx].sum())))
emit("summary",summary)
emit("contrasts",contrasts)
emit("families",families)
emit("intervention",weights)
