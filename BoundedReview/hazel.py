import math
import numpy as np

def policy(K, T, Q, rng):
    K = int(K)
    arms = np.arange(K)
    D = np.zeros(K)
    for i in arms:
        D[i] = yield int(i)
    c = int(D.argmax())
    if Q == 0:
        while True:
            yield c
    J = (K - 1).bit_length()
    N = 1 << J
    a = max(1., math.sqrt(Q / N))
    reset = max(2, math.ceil((J - math.log2(Q)) / 2))
    F = D[c]

    def batch(ids, size, r, L):
        m = math.ceil(size / r)
        count = len(ids) * m * r
        order = rng.permutation(max(L, count))
        data = np.zeros((len(ids), r, m))
        for t in order:
            if t < count:
                data.flat[t] = yield int(ids[t // (r * m)])
            else:
                yield c
        return np.median(data.mean(axis=2), axis=1)

    h = 1
    while True:
        n = 1 << h
        e = a / n
        if h == reset:
            D = yield from batch(arms, 3, 3, N * n)
            reset = (11 * h + 9) // 10
        top = 2 * h // 5
        ids = arms[(D >= F - 4 ** (top + 1) * e) | (arms == c)]
        for b in range(top, -1, -1):
            s = 4 ** b
            r = (3 if b else 9) if n >= 9 else 1
            L = N * r * math.ceil(n / (r * s ** .15))
            Y = yield from batch(ids, n / s ** 1.25, r, L)
            keep = (Y >= F - e * s) | (ids == c)
            ids = ids[keep]
            Y = Y[keep]
        priority = rng.exponential(size=K)
        r = 9 if n >= 9 else 1
        for j in range(J):
            k = N >> j
            if len(ids) <= k // 2:
                continue
            if j:
                m = math.ceil(n * 2 ** (.75 * j) / r)
                Y = yield from batch(ids, r * m, r, k * r * m)
            score = Y + .05 * e * 2 ** (-.25 * j) * priority[ids]
            ids = ids[np.argpartition(score, -(k // 2))[-(k // 2):]]
        c = int(ids[0])
        F = (yield from batch(ids, n * 2 ** (.75 * J), r, 0))[0]
        h += 1
