"""Fixed-mean bounded reward tapes. No policy code or outcomes are inputs."""
from itertools import product

import numpy as np


FAMILIES = ('needle', 'duel', 'ladder', 'crowded', 'low', 'plateau')
PROFILES = ('cooling', 'warming', 'pulses', 'sweep')
SHAPES = ('up', 'down', 'diffuse', 'sparse')
LEVELS = ('tiny', 'light', 'medium', 'heavy')


def _rng(seed, stream):
    return np.random.default_rng([int(seed), 879301, stream])


def _signal(seed, family, K):
    rng = _rng(seed, 1)
    flat = rng.uniform
    if family == 'needle':
        m = flat(.03, .30, K)
        m[0] = flat(.78, .94)
    elif family == 'duel':
        m = flat(.15, .50, K)
        m[0] = flat(.675, .85)
        m[1] = m[0] - 10.**flat(-3., -1.2)
    elif family == 'ladder':
        lo, hi = flat(.055, .175), flat(.80, .95)
        m = hi - (hi-lo) * np.linspace(0., 1., K)**flat(1., 2.25)
    elif family == 'crowded':
        top = flat(.46, .75)
        m = flat(.04, .24, K)
        m[0] = top
        m[1:3*K//4] = top - 10.**flat(-3., -1., 3*K//4-1)
    elif family == 'low':
        m = 10.**flat(-3.5, -2.2, K)
        m[0] = flat(.012, .067)
        m[1] = m[0] * flat(.4, .91)
    elif family == 'plateau':
        m = flat(.51, .85, K)
        count = max(2, K//4)
        m[:count] = flat(.92, .993)
        m[count] = m[0] - 10.**flat(-3.2, -1.6)
    else:
        raise ValueError(family)
    return rng.permutation(m)


def _clock(seed, K, T, law):
    """Return the deterministic variance multiplier and observation shape by time."""
    profile, dominant, level = law.split('/')
    t = np.arange(T)
    rng = _rng(seed, 2)
    if profile in ('cooling', 'warming'):
        v = (1 + 31 / (1 + t/(4*K))**2) / 32
        if profile == 'warming':
            v = v[::-1]
    elif profile == 'pulses':
        levels = np.repeat([1., .25, .0125], [12, 12, 40])
        v = rng.permutation(levels)[64*t//T]
    elif profile == 'sweep':
        u = (t + .5) / T
        v = .02 + .98*np.sin(np.pi*(4*u + 7*u*u + rng.random()))**2
    else:
        raise ValueError(profile)
    intensity = (.5*(K/T)**2, K/T, .20, .94)[LEVELS.index(level)]
    # Sixteen equal blocks, ten of the dominant shape and two of each other.
    order = np.array(list(SHAPES)*2 + [dominant]*8)
    modes = _rng(seed, 3).permutation(order)[16*t//T]
    return intensity*v, modes


def tasks():
    """Iterate over 96 cases. Each task has exactly two prescribed paths."""
    # Multiplication by alpha and alpha+1 in GF(4), in the basis (1, alpha).
    mul2, mul3 = (0, 2, 3, 1), (0, 3, 1, 2)
    for g, i, k in product(range(6), range(4), range(4)):
        seed = 4918073 + 421*(16*g + 4*i + k)
        family, K = FAMILIES[g], 4 << i
        T = (2048, 8192)[(i ^ mul3[k] ^ g) & 1]
        profile = PROFILES[i ^ k ^ (g % 4)]
        dominant = SHAPES[i ^ mul2[k] ^ ((g+1) % 4)]
        law = '/'.join([profile, dominant, LEVELS[k]])
        means = _signal(seed, family, K)
        v, _ = _clock(seed, K, T, law)
        Q = float(v.sum() * np.max(means*(1-means)))
        yield dict(seed=seed, family=family, K=K, T=T, means=means, Q=Q, law=law)


def _atoms(task, path):
    """Conditional distances below and above the mean, and noncentral mass."""
    if not isinstance(path, (int, np.integer)) or path not in (0, 1):
        raise ValueError('path must be 0 or 1')
    seed, K, T = task['seed'], task['K'], task['T']
    mu = task['means'][None, :]
    v, modes = _clock(seed, K, T, task['law'])
    v = v[:, None]
    exponent = np.zeros((T, K))
    exponent[modes == 'down'] = 1.
    diffuse = modes == 'diffuse'
    exponent[diffuse] = _rng(seed, 10 + 2*int(path)).random((int(diffuse.sum()), K))
    sparse = modes[:, None] == 'sparse'
    active = np.where(sparse, v, 1.)
    factor = np.where(sparse, 1., v)
    lower = mu * factor**(1-exponent)
    upper = (1-mu) * factor**exponent
    return lower, upper, active


def tape(task, path):
    """Independent observations by time and label, with all laws fixed before play."""
    lower, upper, active = _atoms(task, path)
    u = _rng(task['seed'], 11 + 2*int(path)).random(lower.shape)
    # Assign the smaller probability first to preserve tiny shock probabilities.
    rare = u < active * np.minimum(lower, upper)/(lower+upper)
    high = np.where(lower <= upper, rare, ~rare)
    mu = task['means'][None, :]
    return np.where(u >= active, mu, np.where(high, mu+upper, mu-lower))


def validate():
    """Validate the full factorial balance and conditional moments on both paths."""
    cases = list(tasks())
    assert len(cases) == len({c['seed'] for c in cases}) == 96
    for name in FAMILIES:
        layout = [(c['K'], *c['law'].split('/'), c['T']) for c in cases if c['family']==name]
        assert len(layout) == 16
        for i in range(4):
            for j in range(i+1, 5):
                counts = [sum((row[i], row[j]) == (a,b) for row in layout)
                          for a in {row[i] for row in layout} for b in {row[j] for row in layout}]
                assert len(counts) == (8 if j==4 else 16)
                assert set(counts) == ({2} if j==4 else {1})
    for c in cases:
        K, T, mu, Q = c['K'], c['T'], c['means'], c['Q']
        assert 0 < Q <= T/4 and 0 < mu.min() < mu.max() < 1
        v, modes = _clock(c['seed'], K, T, c['law'])
        assert set(modes) == set(SHAPES) and 0 < v.min() < v.max() < 1
        target = v[:, None] * (mu * (1-mu))[None, :]
        prior = None
        for p in (0, 1):
            lo, hi, active = _atoms(c, p)
            assert np.all(mu-lo >= 0) and np.all(mu+hi <= 1)
            down, up = active*hi/(lo+hi), active*lo/(lo+hi)
            first = down*(mu-lo) + up*(mu+hi) + (1-active)*mu
            var = down*lo**2 + up*hi**2
            np.testing.assert_allclose(first, np.broadcast_to(mu, first.shape), atol=1e-15, rtol=0)
            np.testing.assert_allclose(var, target, atol=0, rtol=3e-14)
            np.testing.assert_allclose(var.max(axis=1).sum(), Q, atol=0, rtol=3e-14)
            y = tape(c, p)
            assert y.shape == (T,K) and 0 <= y.min() <= y.max() <= 1
            assert np.array_equal(y, tape(c, p))
            assert prior is None or not np.array_equal(y, prior)
            prior = y
    print(f'Checked {len(cases)} tasks and {2*len(cases)} paths. '
          f'Q in [{min(c["Q"] for c in cases):.8g}, {max(c["Q"] for c in cases):.8g}].')


if __name__ == '__main__':
    validate()
