"""Private scenario generator. Supply policies only K, T, Q and private randomness."""
from collections import Counter
from math import fsum, sqrt
from operator import index
import numpy as np

_BASE = 1934936396
_K = (2, 3, 4, 6, 8, 10, 12, 16, 20, 24, 32, 48)
_PANELS = {
    "first": (
        ("ordinary", "small_gap", "beta", "symmetric_cross", "burst", "decoy"),
        (433, 1657, 820, 2353, 1496, 994, 3128, 752, 2041, 1259, 2545, 3037),
    ),
    "stress": (
        ("tight_groups", "hidden_tail", "edge_tail", "skew_cross", "comb", "slack"),
        (1279, 503, 2189, 1261, 659, 1537, 2903, 1997, 1069, 2333, 1723, 2561),
    ),
}


def _stream(seed, channel):
    return np.random.Generator(np.random.PCG64([seed, channel]))


def tasks(panel):
    families, horizons = _PANELS[panel]
    offset = 72 * int(panel == "stress")
    for f, family in enumerate(families):
        for j, K in enumerate(_K):
            # Crossover slots have T/K >= 47 to fit both support constructions.
            T = horizons[(j + f - 3) % 12]
            seed = _BASE + offset + 12 * f + j
            yield _one(seed, family, j, K, T)


def _one(seed, family, j, K, T):
    rng = _stream(seed, 0)
    u, near = rng.uniform(.1, 1., K), rng.uniform(.70, 1.15, K)
    u[0] = near[0] = 0.
    perm = rng.permutation(K)
    x = K / T
    private = {}
    if family == "ordinary":
        m = rng.uniform(.40, .90) * (1 - .85*u)
        Q = T * np.max(m*(1-m))
    elif family in ("small_gap", "tight_groups"):
        radius = .50 if family == "small_gap" else .46
        m = .50 - (.30, .48, .63, .78)[j % 4] * sqrt(x) * near
        if family == "tight_groups":
            m[2::2] -= .085
        Q = T * radius**2
        private.update(radius=radius)
    elif family == "beta":
        m = .72 - .50*u
        shape = (6, 16, 64, 256)[j % 4]
        Q = T / (4 * (1+shape))
        private.update(shape=shape)
    elif family in ("symmetric_cross", "skew_cross"):
        ratio = (0, .25*x, x, 4*x, .25, 1, 4, .25*x, x, 4*x, 1, 4)[j]
        Q = ratio*K
        m = .50 - .60*x*max(1., sqrt(ratio))*near
        m[2::3] -= .133
        private.update(variance=Q/T)
    elif family in ("burst", "comb"):
        if family == "burst":
            N = (K, 3*K, T//8, T//3)[j % 4]
            start = (0, (T-N)//2, T-N)[j//4]
            times = np.arange(start, start+N)
            sigma = 0.
        else:
            h = (3, 11, 29, 61)[j % 4]
            times = np.arange(j % h, T, h)
            if (j//4) == 1:
                times = rng.choice(T, len(times), replace=False)
            N, sigma = len(times), .014
        Q = N/4 + (T-N)*sigma**2
        m = .50 - 1.2*max(x, sqrt(x*Q/T))*near
        m[2::4] -= .15
        private.update(times=times, sigma=sigma, shared=(j % 2 == 0))
    elif family == "decoy":
        m = .76 - (.004 + .03*sqrt(x))*near
        m[-max(1, K//3):] = .50
        h = (1, 5, 17, 43)[j % 4]
        times = np.arange(j % h, T, h)
        sigma = (.004, .018, .060)[j//4]
        Q = len(times)/4 + (T-len(times))*sigma**2
        private.update(times=times, sigma=sigma)
    elif family == "hidden_tail":
        p = min(.35, (.5, 1, 2, 4, 8, 16)[j//2]*x)
        small = p * (0., .08, .16)[j % 3]
        if j % 2 == 0:
            base, step, prob = np.full(K, .2+.275*p), .55, np.full(K, small)
            base[0], prob[0] = .2, p
        else:
            base, step, prob = np.full(K, .8), -.55, np.full(K, p)
            base[0], prob[0] = .8-.275*p, small
        m = base + step*prob
        Q = T * step**2*p*(1-p)
        private.update(base=base[perm], step=step, prob=prob[perm])
    elif family == "edge_tail":
        scale = .012 * 2**(j//2)
        reflect = (j % 2 == 1)
        z = scale*(.4 + .6*u if reflect else 1 - .67*u)
        if j in (0, 3, 6, 9):
            z[0 if reflect else -1] = 0.
        m = 1-z if reflect else z
        Q = T * np.max(z**2*(1-z)/(1+z))
        private.update(z=z[perm], reflect=reflect)
    elif family == "slack":
        sigma = (0., .001, .009)[j//4]
        m = .63 - .04*near
        m[2::3] -= .35
        if sigma == 0:
            m[0], m[-1] = 1., 0.
        Q = (T*sigma**2, K, T/4, T/4)[j % 4]
        private.update(sigma=sigma)
    else:
        raise ValueError(family)
    return dict(family=family, seed=seed, T=T, K=K, Q=float(Q), means=m[perm], **private)


def _atoms(t):
    """Return y0, y1, P(y1), broadcastable to the full table."""
    f, m, T, K = t["family"], t["means"], t["T"], t["K"]
    if f == "ordinary":
        return 0., 1., m
    if f in ("small_gap", "tight_groups"):
        r = t["radius"]
        return .50-r, .50+r, .50+(m-.50)/(2*r)
    if f in ("symmetric_cross", "slack"):
        s = sqrt(t["variance"]) if f == "symmetric_cross" else t["sigma"]
        return m-s, m+s, .5
    if f == "skew_cross":
        # Reverse skew by label and quarter, before any observations.
        phase = (4*np.arange(T)[:, None]//T + np.arange(K)) % 2
        d = t["variance"]/.30
        a, b = np.where(phase, .30, d), np.where(phase, d, .30)
        return m-a, m+b, a/(a+b)
    if f == "hidden_tail":
        return t["base"], t["base"] + t["step"], t["prob"]
    if f in ("burst", "comb", "decoy"):
        times, s = t["times"], t["sigma"]
        if f == "decoy":
            active = np.zeros((T, K), dtype=bool)
            active[times, np.resize(np.flatnonzero(m == .5), len(times))] = True
        else:
            active = np.zeros((T, 1), dtype=bool)
            active[times] = True
        return np.where(active, 0., m-s), np.where(active, 1., m+s), np.where(active, m, .5)
    raise ValueError(f)


def draw(task, path):
    channel = index(path) + 1
    if channel not in range(1, 5):
        raise ValueError("path must be 0, 1, 2 or 3")
    rng = _stream(task["seed"], channel)
    T, K, m = task["T"], task["K"], task["means"]
    if task["family"] == "beta":
        s = task["shape"]
        return rng.beta(s*m, s*(1-m), size=(T, K))
    u = rng.random((T, 1 if task.get("shared", False) else K))
    if task["family"] == "edge_tail":
        z = task["z"]
        y = -np.expm1(np.log1p(-u) * (z/(1-z)))
        return 1-y if task["reflect"] else y
    y0, y1, p = _atoms(task)
    return np.where(u < p, y1, y0)


def _validate_law(t):
    K, T, Q, m = t["K"], t["T"], t["Q"], t["means"]
    assert 2 <= K <= 48 and 400 <= T <= 3200 and 0 <= Q <= T/4
    assert m.shape == (K,) and np.all((0 <= m) & (m <= 1))
    assert (m == m.max()).sum() == 1
    if t["family"] == "beta":
        a, b = t["shape"]*m, t["shape"]*(1-m)
        assert np.all((a > 0) & (b > 0))
        mean, v = a/(a+b), a*b/((a+b)**2*(1+a+b))
    elif t["family"] == "edge_tail":
        z = t["z"]
        assert np.all((0 <= z) & (z < 1))
        h = z/(1-z)
        mean, v = h/(1+h), 1/(1+2*h) - 1/(1+h)**2
        if t["reflect"]:
            mean = 1-mean
    else:
        y0, y1, p = _atoms(t)
        for a in (y0, y1, p):
            assert np.all((0 <= a) & (a <= 1))
        mean, v = y0 + p*(y1-y0), (y1-y0)**2*p*(1-p)
    assert np.max(abs(mean-m)) < 1e-14
    actual = fsum(np.broadcast_to(v, (T, K)).max(axis=1))
    assert 0 <= actual <= Q + 1e-12*max(Q, 1.)
    if t["family"] not in ("beta", "slack"):
        assert abs(actual-Q) <= 1e-12*max(Q, 1.)


def validate():
    """Check the laws exactly up to floating-point rounding. No reward sampling."""
    seen = set()
    for panel in _PANELS:
        cases = list(tasks(panel))
        counts = Counter(t["family"] for t in cases)
        assert len(counts) == 6 and set(counts.values()) == {12}
        assert sum(t["T"] for t in cases) <= 2000*len(cases)
        for t in cases:
            assert t["seed"] not in seen
            seen.add(t["seed"])
            _validate_law(t)


if __name__ == "__main__":
    validate()
    print("144 scenario laws validated. No rewards drawn.")
