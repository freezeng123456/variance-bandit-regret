import math
import numpy as np

def policy(K, T, Q, rng):
    M = np.zeros(K)
    for i in rng.permutation(K):
        M[i] = yield int(i)
    winner = int(M.argmax())
    if Q <= (K/T)**2 or Q >= T/64:
        counts = np.ones(K)
        for _ in range(T-K):
            if Q > (K/T)**2:
                bonus = np.sqrt(np.maximum(0, np.log(T/K/counts))/counts)
                winner = int(np.argmax(M/counts + bonus))
            M[winner] += (yield winner)
            counts[winner] += 1
        return
    F = M[winner]
    r = 3 if K <= 32 else 7
    reset = max(2, math.ceil(math.log2(K/Q)))
    n = 1
    for u in range(T):
        e = max(1, math.sqrt(Q/K))/(5*n)
        h = np.maximum(0, (F-M)/e)
        if K > 32:
            P = np.log(K/rng.permutation(np.arange(1,K+1)))
        I = np.arange(K)
        Y = M.copy()
        for j in range(K):
            b = 2**(-.318*j)
            base = n * 2**(2*j/3)
            m = np.floor(base / (1+h[I])**1.03).astype(int)
            if u in (0, reset):
                m = np.maximum(m, 1)
            L = r * max(len(I)*int(base), math.ceil(K*n*2**(-.02*j)/4))
            arms = np.full(L, winner)
            arms[:r*m.sum()] = np.repeat(I, r*m)
            rewards = np.empty(L)
            for k in rng.permutation(L):
                rewards[k] = yield int(arms[k])
            start = 0
            for i, size in zip(I, m):
                if size:
                    z = rewards[start:start+r*size].reshape(r,size).mean(1)
                    start += r*size
                    center = np.median(z)
                    radius = b*e*min(1, math.sqrt(Q/K))
                    Y[i] = np.clip(z.mean(), center-radius, center+radius)
            if j == 0:
                M = Y.copy()
            if len(I) <= 32:
                winner = int(I[Y[I].argmax()])
                F = Y[winner]
                break
            scores = Y[I] + e*b*P[I]
            keep = (len(I)+1)//2
            I = I[np.argpartition(-scores, keep-1)[:keep]]
        if u == reset:
            reset = 1 + (7*u+5)//6
        n *= 2
