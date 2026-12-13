"""Count old records on the played labels from the frozen trajectories only."""
from pathlib import Path
import numpy as np
import csv, math, sys
out=Path(__file__).resolve().parent/"results"
with np.load(out/"data.npz") as d, np.load(out/"paths.npz") as z:
    p,Y,A=(z[k] for k in ("probabilities","loss","actions"))
    w=csv.writer(sys.stdout)
    w.writerow(["panel","policy","total","eligible","old_index","old_distinct_value","empty_with_latest","ambiguous"])
    for b in [0,1]:
        for method in ("Cedar","Iris"):
            c=list(z["names"]).index(method)
            total=valid=old=changed=empty=near=0
            for j in np.flatnonzero(d["panel"]==b):
                T=d["horizon"][j]
                total+=4*T
                if d["Q"][j]==0: continue
                for r in range(4):
                    prev={}; cell={}; count={}
                    for t in range(T):
                        ix=c,j,r,t
                        i=A[ix]
                        x=-math.log2(p[ix])
                        # p is normalized for the action draw. Flag any possible
                        # cell ambiguity at the driver's normalization tolerance.
                        if 0<round(x)<128 and abs(x-round(x))<2e-9: near+=1
                        key=i,min(127,int(x))
                        if count.get(i,0)>=(2 if method=="Cedar" else 1):
                            valid+=1
                            if key not in cell: empty+=1
                            elif cell[key]!=prev[i]:
                                old+=1
                                changed+=int(Y[c,j,r,cell[key]]!=Y[c,j,r,prev[i]])
                        count[i]=count.get(i,0)+1
                        prev[i]=cell[key]=t
            w.writerow([["fixed","responsive"][b],method,total,valid,old,changed,empty,near])
