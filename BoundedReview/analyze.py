"""Frozen comparisons. The unit of resampling is a complete objective."""
from collections import Counter
import numpy as np
import csv
from bench import METHODS, OUT, save, verify


def report(panel):
    with (OUT/(panel+'.csv')).open() as f:
        records=list(csv.DictReader(f))
    ids=sorted({(r['family'],int(r['seed'])) for r in records})
    assert sorted(Counter(i[0] for i in ids).values())==[12]*6 and len(records)==1152
    indexed={(r['family'],int(r['seed']),int(r['path']),r['method']):r for r in records}
    def cube(key):
        return np.array([[[float(indexed[i+(p,m)][key]) for m in METHODS]
                        for p in range(4)] for i in ids])
    risk=cube('loss').mean(axis=1)
    cpu=cube('cpu_ns')/1e9
    count=cube('T')
    rng=np.random.default_rng(90713)
    ix=(rng.integers(12,size=(20000,6,12))+12*np.arange(6)[None,:,None]).reshape(20000,72)
    summary,pairs,families=[],[],[]
    for i,name in enumerate(METHODS):
        loss=risk[:,i]
        summary.append(dict(panel=panel,method=name,mean=loss.mean(),median=np.median(loss),
                            q90=np.percentile(loss,90),q95=np.percentile(loss,95),max=loss.max(),
                            cpu_seconds=cpu[:,:,i].sum(),rounds=int(count[:,:,i].sum()),
                            us_per_round=1e6*cpu[:,:,i].sum()/count[:,:,i].sum()))
    for i,j in ((0,1),(0,2),(1,2),(0,3),(1,3),(2,3)):
        delta=risk[:,i]-risk[:,j]
        lo,hi=np.percentile(delta[ix].mean(axis=1),[2.5,97.5])
        better=(delta< -1e-12).sum()
        worse=(delta>1e-12).sum()
        pairs.append(dict(panel=panel,a=METHODS[i],b=METHODS[j],diff=delta.mean(),low=lo,
                        high=hi,wins=better,ties=72-better-worse,losses=worse))
    for i in range(0,72,12):
        families.append(dict(panel=panel,family=ids[i][0],**dict(zip(METHODS,risk[i:i+12].mean(0)))))
    return summary,pairs,families


if __name__=='__main__':
    verify()
    for name,a,b in zip(('summary','pairs','family'), report('first'),report('stress')):
        save(name+'.csv',a+b)

