"""Persistent exponential priorities from TOURNAMENT.md with a practical option.

compact=False uses r=819201 and C=8*r as in the proof. compact=True
uses one group, shorter batches, scale sqrt(Q/K) for the scores (with
a small floor), a smaller priority term and an earlier reuse threshold.
The numerical compact parameters are heuristics.
"""
from math import ceil, log2, sqrt
import numpy as np


def _prefix(L, n, rng):
    """First n elements of a uniform permutation of range(L)."""
    if n == L and n < 10_000_000:
        yield from rng.permutation(n)
        return
    tail = {}
    for i in range(n):
        j = int(rng.integers(i, L))
        val = tail.get(j, j)
        tail[j] = tail.get(i, i)
        yield val


def run(K, T, Q, observe, seed=0, compact=True, priority='fixed'):
    """Call observe(i) once per chronological pull. Return the actual labels.

    Use a known bound Q on the sum of maximal per-arm variances. Set
    compact=False, priority='fixed' for the theoretical schedule.
    """
    if not isinstance(K, (int, np.integer)) or not isinstance(T, (int, np.integer)):
        raise TypeError("integer arm count and horizon required")
    if min(K, T) < 1 or not np.isfinite(Q) or Q < 0:
        raise ValueError("bad inputs")
    if priority not in ('fixed','fresh','zero'):
        raise ValueError('unknown perturbation')
    Q = min(Q,T/4)
    ids = np.empty(T, dtype=int)
    t = 0
    def draw(i):
        nonlocal t
        ids[t] = i
        t += 1
        return float(observe(int(i)))
    if Q == 0 or T <= K or K == 1:
        first = [draw(i) for i in range(min(K,T))]
        leader = int(np.argmax(first))
        while t < T:
            draw(leader)
        return ids
    oldK = int(K)
    J = int(ceil(log2(oldK)))
    K = 1 << J
    r = 1 if compact else 100*8192+1
    a = max(.035 if compact else 1.,sqrt(Q/K))
    first_log = max(2,ceil(log2(K)-log2(Q)))
    # Any refresh index beyond the horizon is immaterial.
    refresh = (1 << first_log) if first_log < T.bit_length() else T+1
    rng, uniforms = [np.random.default_rng(s) for s in np.random.SeedSequence(seed).spawn(2)]
    leader = 0
    def batch(L, labels, sizes):
        # The first sum(r * sizes) virtual slots are the actual probe groups.
        # Sampling a prefix avoids allocating a theorem-sized partial batch.
        ends = np.cumsum(r*sizes,dtype=np.int64)
        used = int(ends[-1])
        if used > L:
            raise ArithmeticError('probe slots exceed batch')
        take = min(T-t,L)
        if take < L or take == T-t:
            for pos in _prefix(L, take, rng):
                i = labels[np.searchsorted(ends, pos, side='right')] if pos < used else leader
                draw(i%oldK)
            return None
        moments = np.zeros((len(labels),r))
        for pos in _prefix(L,take,rng):
            if pos >= used:
                draw(leader%oldK)
                continue
            h = int(np.searchsorted(ends, pos, side='right'))
            start = 0 if h==0 else ends[h-1]
            group = int((pos-start)//sizes[h])
            moments[h, group] += draw(labels[h]%oldK)
        return np.median(moments/sizes[:,None],axis=1)

    F = 0.
    previous = np.zeros(K)
    labels = np.arange(K)
    n = 1
    while t<T:
        e = a/n
        if n==1 or n==refresh:
            L = K if compact else 8*r*K*n
            cached = batch(L,labels,np.ones(K,dtype=np.int64))
            if cached is None:
                return ids
            if n==refresh:
                refresh = n*n
        h = np.maximum(0.,(F-previous)/e)
        shifts = uniforms.exponential(size=(J+1,K))
        active = labels
        for j in range(J+1):
            threshold = (.55 if compact else 1.)*n**.875*2.**(.25*j)
            use = (F-cached[active])/e <= threshold
            scores = cached[active].copy()
            sizes = np.ceil(n*2.**(.5*j)/(1+h[active[use]])**1.5).astype(np.int64)
            if compact:
                L = max(len(active)*ceil(n*2.**(.5*j)),ceil(K*n*2.**(-.125*j)))
            else:
                L = ceil(8*r*K*n*2.**(-.125*j))
            if len(sizes):
                fresh = batch(L,active[use],sizes)
                if fresh is None:
                    return ids
                scores[use] = fresh
            else:
                for _ in range(min(L,T-t)):
                    draw(leader%oldK)
                if t==T:
                    return ids
            if j==0:
                previous = scores.copy()
            if j==J:
                leader = int(active[0])
                F = float(scores[0])
                break
            noise = shifts[j if priority=='fresh' else 0,active] if priority!='zero' else 0.
            ranking = scores + (.32 if compact else 1.)*e*2.**(-j/16)*noise
            order = np.lexsort((active,-ranking))
            active = active[order[:len(active)//2]]
        n *= 2
    return ids

