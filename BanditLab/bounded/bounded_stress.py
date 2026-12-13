"""Independent held-out bounded-reward panel. No policy or result dependencies.

tasks() yields 96 specifications.  tape(task, path) returns one independent
calendar-time array, for path 0 or 1.  Every atom and mass is dyadic.  Run
this module directly to verify the full panel by exact moment arithmetic.
"""

import hashlib
from collections import Counter

import numpy as np


FAMILIES = ("complements", "arches", "binary", "ceiling", "bimodal", "binomial")
PROFILES = ("carousel", "exchange", "retreat", "shutters")
SHAPES = ("symmetric", "upticks", "downticks", "inverting")
LEVELS = ("dust", "broad", "rough", "full")
_K = (3, 5, 6, 7, 9, 11, 13, 15, 17, 21, 24, 27, 31, 36, 43, 48)
_T = (1800, 2101, 2407, 2780, 3110, 3373, 3787, 4211,
      4703, 5000, 5501, 6077, 6600, 7373, 8125, 9000)
_LEVEL_TICKS = dict(zip(LEVELS, (1, 1024, 1536, 2048)))
_GATE = 1 << 19
_VERSION = 0x536B7931


def _rng(seed, stream):
    ss = np.random.SeedSequence([_VERSION, int(seed), int(stream)])
    return np.random.Generator(np.random.PCG64(ss))


def _signal(seed, family, K):
    """Return the true means on a 1/256 grid, in shuffled arm order."""
    rng = _rng(seed, 1)
    if family == "complements":
        lows = rng.choice(np.arange(21, 122), K // 2, replace=False)
        lows[0] = 90
        m = np.concatenate([lows, 256 - lows, np.full(K % 2, 128, dtype=int)])
    elif family == "arches":
        # Two unequal quadratic arches sampled at irregular locations.
        phase = rng.choice(256, K, replace=False)
        d = np.abs(phase - 128)
        m = np.maximum(222 - (d * d) // 38,
                       196 - ((128 - d) ** 2) // 29)
    elif family == "binary":
        bits = (rng.choice(64, K, replace=False)[:, None] >> np.arange(6)) & 1
        m = 42 + bits @ np.array([96, 42, 17, 7, 3, 1])
    elif family == "ceiling":
        # A broad reference arm and many near the upper endpoint.
        m = 250 - rng.integers(0, 49, K)
        m[0] = 160
    elif family == "bimodal":
        m = rng.integers(50, 92, K)
        m[:max(1, K // 3)] = rng.integers(162, 208, max(1, K // 3))
    elif family == "binomial":
        m = 64 + 2 * rng.binomial(64, 0.5, size=K)
    else:
        raise ValueError("unknown signal family")
    if m.min() == m.max():
        m[-1] += 1
    return rng.permutation(m).astype(np.float64) / 256


def _parameters(task):
    """Return integer mean, gate, low coin weight and local span tables."""
    profile, shape, level = task["law"].split("/")
    T, K = task["T"], task["K"]
    m = np.rint(np.asarray(task["means"]) * 256).astype(np.int64)[None, :]
    rng = _rng(task["seed"], 2)
    t = np.arange(T, dtype=np.int64)[:, None]
    offset = rng.permutation(K)[None, :]
    rank = np.argsort(np.argsort(m, axis=1, kind="stable"), axis=1)
    clock = (t * 256) // T
    if profile == "carousel":
        # A travelling, asymmetric wave of noise with a task-specific period.
        period = int(rng.integers(59, 169))
        angle = (256 * t // period + 256 * offset // K) % 256
        duty = 32 + 224 * angle // 255
    elif profile == "exchange":
        # The higher-mean half gets noisier as the lower half quiets down.
        ramp = 8 + 248 * clock // 255
        duty = np.where(2 * rank >= K, ramp, 264 - ramp)
    elif profile == "retreat":
        # Quiet in the middle. The duration of the trough depends on the arm.
        edge = np.abs(2 * clock - 255)
        cutoff = 76 + 54 * offset // (K - 1)
        duty = np.where(edge < cutoff, 4, 256)
    elif profile == "shutters":
        # Abrupt, synchronous changes over unequally sized windows.
        borders = np.array([12, 30, 33, 83, 119, 177, 189, 222, 240])
        window = np.searchsorted(borders, clock, side="right")
        plate = np.array([248, 32, 160, 256, 12, 216, 40, 144, 8, 256])
        duty = np.where((offset % 3) == 0, 256 - plate[window], plate[window])
    else:
        raise ValueError("unknown noise calendar")
    if shape == "symmetric":
        q = np.full((1, K), 4, dtype=np.int64)
    elif shape == "upticks":
        q = 6 + (offset % 2)
    elif shape == "downticks":
        q = 1 + (offset % 2)
    elif shape == "inverting":
        q = np.where(((t // 41 + offset) % 2) == 0, 1, 7)
    else:
        raise ValueError("unknown local coin")
    gate = duty * _LEVEL_TICKS[level]
    if level == "dust":
        # Small intermittent jitter plus rare full-range observations.
        span = (duty >= 200).astype(np.int64)
    else:
        max_span = np.minimum(m // (8 - q), (256 - m) // q)
        span = max_span * duty // 512
    return m, gate, q, span


def _variance_numerator(m, gate, q, span):
    # The common denominator is 2**19 * 256**2.
    return gate * m * (256 - m) + (_GATE - gate) * q * (8 - q) * span**2


def _budget(task):
    v = _variance_numerator(*_parameters(task))
    return int(v.max(axis=1).sum(dtype=np.int64)) / (_GATE * 256**2)


def tasks():
    """Yield six families of 16 tasks, each with two independent paths."""
    # The two Latin squares separate noise severity from K and T.  The
    # permutation (0,2,3,1) acts by multiplication by x in GF(4).
    mul = (0, 2, 3, 1)
    for f, family in enumerate(FAMILIES):
        for i, profile in enumerate(PROFILES):
            for j, level in enumerate(LEVELS):
                seed = 417_900_001 + 113 * (16 * f + 4 * i + j)
                k_bin = i ^ j ^ (f % 4)
                t_bin = mul[i] ^ j ^ ((f + f // 4) % 4)
                K = _K[4 * k_bin + (j ^ ((3 * f + f // 4) % 4))]
                T = _T[4 * t_bin + (i ^ ((f + 2 * (f // 4)) % 4))]
                shape = SHAPES[mul[j] ^ i ^ (f % 4)]
                task = dict(seed=seed, family=family, K=K, T=T,
                            means=_signal(seed, family, K), Q=0.0,
                            law="/".join((profile, shape, level)))
                task["Q"] = _budget(task)
                yield task


def tape(task, path):
    """Return a (T,K) binary64 reward matrix indexed by time, then label."""
    if isinstance(path, (bool, np.bool_)) or not isinstance(path, (int, np.integer)) or path not in (0, 1):
        raise ValueError("path must be the integer 0 or 1")
    m, gate, q, span = _parameters(task)
    rng = _rng(task["seed"], 10 + int(path))
    bits = rng.integers(0, 2**32, size=(task["T"], task["K"]), dtype=np.uint32)
    # Disjoint fields of each independent random word drive the component
    # choice (19 bits), broad coin (8 bits) and local coin (3 bits).
    broad = (bits & (_GATE - 1)) < gate
    full_tick = np.where(((bits >> 19) & 255) < m, 256, 0)
    local_tick = np.where(((bits >> 27) & 7) < q, m - (8 - q) * span, m + q * span)
    return np.where(broad, full_tick, local_tick).astype(np.float64) / 256


def _verify_atoms(task):
    """Independently enumerate all four weighted atoms at every calendar cell."""
    m, gate, q, span = _parameters(task)
    assert m.shape == (1, task["K"])
    assert np.array_equal(m[0] / 256, task["means"])
    assert np.all((gate >= 0) & (gate <= _GATE))
    assert np.all((q > 0) & (q < 8))
    assert np.all(span >= 0)
    # Multiplying by 256 converts the local coin's denominator 8 to 256.
    weights = (gate * (256 - m), gate * m, (_GATE - gate) * q * 32,
               (_GATE - gate) * (8 - q) * 32)
    ticks = (0, 256, m - (8 - q) * span, m + q * span)
    denominator = 256 * _GATE
    first = np.zeros_like(gate)
    second = np.zeros_like(gate)
    assert np.all(sum(weights) == denominator)
    for weight, atom in zip(weights, ticks):
        assert np.all(weight >= 0)
        assert np.all((0 <= atom) & (atom <= 256))
        first += weight * atom
        second += weight * atom**2
    assert np.all(first == denominator * m)
    var_ticks = second - denominator * m**2
    assert np.all(var_ticks >= 0)
    assert np.all(var_ticks == 256 * _variance_numerator(m, gate, q, span))
    assert np.all(var_ticks.max(axis=0) > var_ticks.min(axis=0))
    q_exact = int(var_ticks.max(axis=1).sum(dtype=np.int64)) / (denominator * 256**2)
    assert q_exact == task["Q"] and 0 < q_exact <= task["T"] / 4
    return int(gate.size)


def validate():
    """Check all specifications, exact moments, path domains and replay hashes."""
    cases = list(tasks())
    assert len(cases) == len({case["seed"] for case in cases}) == 96
    assert Counter(c["family"] for c in cases) == Counter({f: 16 for f in FAMILIES})
    for f in FAMILIES:
        part = [c for c in cases if c["family"] == f]
        assert sorted(c["K"] for c in part) == list(_K)
        assert sorted(c["T"] for c in part) == list(_T)
        assert {(c["law"].split("/")[0], c["law"].split("/")[2]) for c in part} == {
            (p, level) for p in PROFILES for level in LEVELS}
    digest = hashlib.sha256()
    cells = 0
    for case, again in zip(cases, tasks()):
        assert set(case) == {"seed", "family", "K", "T", "means", "Q", "law"}
        for key in case:
            assert np.array_equal(case[key], again[key])
        K, T = case["K"], case["T"]
        assert 3 <= K <= 48 and K & (K - 1) and 1800 <= T <= 9000
        assert case["means"].shape == (K,) and np.ptp(case["means"]) > 0
        cells += _verify_atoms(case)
        paths = []
        for p in (0, 1):
            rewards = tape(case, p)
            assert rewards.shape == (T, K)
            assert np.all((rewards >= 0) & (rewards <= 1))
            assert np.array_equal(rewards, tape(again, p))
            paths.append(rewards)
            digest.update(rewards.astype("<f8", copy=False).tobytes(order="C"))
        assert not np.array_equal(*paths)
    ratios = [c["Q"] / c["T"] for c in cases]
    moderate = sum(x >= 1 / 32 for x in ratios)
    assert moderate >= 48
    assert sum(c["law"].endswith("/dust") for c in cases) == 24
    return dict(tasks=len(cases), paths=2 * len(cases), cells=cells,
                moderate=moderate, min_ratio=min(ratios), max_ratio=max(ratios),
                replay_sha256=digest.hexdigest())


if __name__ == "__main__":
    print(validate())
