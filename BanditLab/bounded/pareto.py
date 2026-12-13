"""Stationary means and independent bounded reward vectors, with known total Q.

run() returns the chronological, zero-based arm labels.  Its observe(i) callback
must consume one reward at the next time and return a float in [0, 1].
Only NumPy and the Python standard library are required.

The default compact=True is for experiments. It uses one group per estimate
(an ordinary mean) and stage length max(ceil(K*n*(7/8)**j),
ceil(K/2**j)*ceil(n*(3/2)**j)). This accommodates the largest possible
probe count at each stage. The finite-sample proof uses compact=False,
with 1,025 median-of-means groups and ceil(4*1025*K*n*(7/8)**j) slots.
The proof's moment guarantee is not claimed for compact mode.

Both modes use independent Pareto(48) priorities, reused within each phase,
the same screening and sparse refresh rules, and one full validation block.
The first filler arm is uniform, and an empty screen keeps the last filler.
A truncated block samples only its affordable permutation prefix. No rewards
after the horizon are requested, and incomplete estimates are discarded.
"""

import math
import operator

import numpy as np


_CHUNK = 4096
_GROUPS = 1025
_DECAY = 4.0 / math.sqrt(21.0)


def _integer(value, name, lower):
    if isinstance(value, (bool, np.bool_)):
        raise ValueError(f"{name} must be an integer >= {lower}")
    try:
        result = operator.index(value)
    except TypeError as exc:
        raise ValueError(f"{name} must be an integer >= {lower}") from exc
    if result < lower:
        raise ValueError(f"{name} must be an integer >= {lower}")
    return result


def _permutation_prefix(out, length, rng):
    """Write a uniform permutation prefix in place, using only len(out) slots.

    Use the same Fisher-Yates draws for full and partial blocks. In the
    partial case a sparse map represents the untouched part of the deck.
    The full case can use the output itself for the entire deck.
    """
    count = len(out)
    if count > length:
        raise ValueError("prefix exceeds the permutation length")
    full = count == length
    if full:
        for start in range(0, count, _CHUNK):
            end = min(count, start + _CHUNK)
            out[start:end] = np.arange(start, end, dtype=np.intp)
    else:
        deck = {}
    for start in range(0, count, _CHUNK):
        end = min(count, start + _CHUNK)
        widths = np.arange(length - start, length - end, -1, dtype=np.int64)
        jumps = rng.integers(0, widths, dtype=np.int64)
        if full:
            for i, jump in enumerate(jumps, start):
                j = i + int(jump)
                out[i], out[j] = out[j], out[i]
        else:
            for i, jump in enumerate(jumps, start):
                j = i + int(jump)
                left = deck.pop(i, i)
                if i == j:
                    out[i] = left
                else:
                    out[i] = deck.get(j, j)
                    deck[j] = left


def _length(K, n, j, groups):
    """Use integer ceilings, including at dyadic phase boundaries."""
    numerator = K * n * 7**j
    divisor = 8**j
    if groups == 1:
        capacity = (K + (1 << j) - 1) >> j
        maximum = (n * 3**j + (1 << j) - 1) >> j
        return max((numerator + divisor - 1) // divisor, capacity * maximum)
    return (4 * groups * numerator + divisor - 1) // divisor


def _next_refresh(n, scale):
    threshold = math.ceil(2 * scale * n * n)
    return 1 << (threshold - 1).bit_length()


class _Stream:
    """The output array doubles as temporary storage for permutation tokens."""

    def __init__(self, T, observe, rng, groups):
        self.ids = np.empty(T, dtype=np.intp)
        self.observe = observe
        self.rng = rng
        self.groups = groups
        self.used = 0

    @property
    def done(self):
        return self.used == len(self.ids)

    def _reward(self, arm):
        y = float(self.observe(int(arm)))
        if not 0.0 <= y <= 1.0:
            raise ValueError("observe(i) must return a finite reward in [0, 1]")
        return y

    def block(self, arms, counts, length, filler):
        """Randomly scatter probes and fillers, then consume them in time order.

        counts gives the number of probes per group at each arm. A token
        identifies an arm and a group even when the filler plays that arm.
        Return no estimates if the remaining horizon interrupts this block.
        """
        take = min(length, len(self.ids) - self.used)
        if take == 0:
            return None
        arms = np.asarray(arms, dtype=np.intp)
        counts = np.asarray(counts, dtype=np.int64)
        groups = self.groups
        ends = np.cumsum(counts * groups, dtype=np.int64)
        probes = int(ends[-1]) if len(ends) else 0
        if probes > length:
            raise ArithmeticError("planned probes exceed the subblock length")
        slots = self.ids[self.used:self.used + take]
        complete = take == length
        # This array can never exceed the remaining budget. A partial
        # tournament may have billions of nominal probes and need very few.
        sums = np.zeros((len(arms), groups)) if complete else None
        if probes:
            _permutation_prefix(slots, length, self.rng)
        else:
            slots.fill(length)  # Every token is a filler.
        for start in range(0, take, _CHUNK):
            ids = slots[start:start + _CHUNK]
            paid = ids < probes
            tokens = ids[paid]
            rows = np.searchsorted(ends, tokens, side="right")
            ids.fill(filler)
            ids[paid] = arms[rows]
            if complete:
                values = np.fromiter(map(self._reward, ids), float, count=len(ids))
                if len(tokens):
                    # Count groups backwards from this arm's exclusive end.
                    cols = (ends[rows] - tokens - 1) // counts[rows]
                    np.add.at(sums, (rows, cols), values[paid])
            else:
                for arm in ids:
                    self._reward(arm)
        self.used += take
        if not complete:
            return None
        sums /= counts[:, None]
        return np.median(sums, axis=1, overwrite_input=True)


def run(K, T, Q, observe, seed=0, compact=True):
    """Play T rounds and return a length-T NumPy array of zero-based labels.

    K is positive, T is nonnegative, Q is a finite nonnegative upper bound
    on the sum of the per-round maximum variances. The effective cap is T/4.
    observe(i) is called exactly once per round, including filler rounds.
    The seed controls only private policy randomness. See the module docstring
    for the experimental and theorem parameter settings.
    """
    K = _integer(K, "K", 1)
    T = _integer(T, "T", 0)
    Q = float(Q)
    if not math.isfinite(Q) or Q < 0:
        raise ValueError("Q must be finite and nonnegative")
    if not isinstance(compact, (bool, np.bool_)):
        raise ValueError("compact must be a boolean")
    if not callable(observe):
        raise TypeError("observe must be callable")
    rng = np.random.default_rng(seed)
    groups = 1 if compact else _GROUPS
    stream = _Stream(T, observe, rng, groups)
    if T < K or K == 1 or Q == 0:
        # The arm range is never materialized when K exceeds the horizon.
        best, best_value = 0, -math.inf
        for t in range(T):
            arm = t if t < K else best
            stream.ids[t] = arm
            value = stream._reward(arm)
            if t < K and value > best_value:
                best, best_value = arm, value
        return stream.ids

    # Separate square roots keep a subnormal positive Q from rounding to zero.
    u = math.sqrt(min(Q, T / 4.0)) / math.sqrt(K)
    scale = max(1.0, 1.0 / u)
    stages = (K - 1).bit_length()
    arms = np.arange(K, dtype=np.intp)
    filler = int(rng.integers(K))
    n = refresh = 1
    while not stream.done:
        if n == refresh:
            certificate = stream.block(arms, np.ones(K, dtype=np.int64),
                                       groups * K * n, filler)
            if stream.done:
                break
            refresh = _next_refresh(n, scale)

        e = u / n
        h = np.zeros(K) if n == 1 else np.maximum(0.0, validated - raw) / e
        active = arms[h <= (scale * n)**0.9]
        priority = 1.0 + rng.pareto(48.0, size=K)
        raw = certificate.copy()
        for j in range(stages):
            counts = np.ceil(n * 1.5**j / (1.0 + h[active])**1.5).astype(np.int64)
            values = stream.block(active, counts, _length(K, n, j, groups), filler)
            if stream.done:
                return stream.ids
            if j == 0:
                raw[active] = values
            keep = (K + (1 << (j + 1)) - 1) >> (j + 1)
            if len(active) > keep:
                scores = values + (e * _DECAY**j) * priority[active]
                order = np.lexsort((active, -scores))
                active = active[order[:keep]]

        if len(active):
            filler = int(active[0])
        # Fresh validation makes the screen depend on the winner's actual
        # reward and isolates it from the scores used to choose that winner.
        value = stream.block([filler], [K * n], groups * K * n, filler)
        if stream.done:
            break
        validated = float(value[0])
        n *= 2
    return stream.ids
