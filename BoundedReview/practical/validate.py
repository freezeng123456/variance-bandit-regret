"""Independent replay of the frozen finite-field experiment.

Run python validate.py [--kernel] [results_directory] after the two NPZ files
are complete. This audits the realized fields, conditional laws and controls.
Latent Gaussian draws, independence and unplayed action probabilities cannot
be inferred from these files.
"""

import argparse
import math
from pathlib import Path

import numpy as np


N, R, KMAX, TMAX = 96, 4, 40, 2048
METHODS = {"MOSS", "Greedy", "Kernel", "Bucket", "Bucket-pooled",
           "Cedar", "Cedar-pooled", "Iris", "Iris-pooled"}
EPS = 1e-12


def check(ok, label):
    if not np.all(ok):
        fail = tuple(map(int, np.argwhere(~np.asarray(ok, dtype=bool))[0]))
        raise ValueError(f"{label} failed at {fail}")


def compare(got, wanted, label, atol=0.0):
    a, b = np.broadcast_arrays(got, wanted)
    ok = a == b if atol == 0 else np.abs(a - b) <= atol
    if not np.all(ok):
        idx = tuple(map(int, np.argwhere(~ok)[0]))
        raise ValueError(f"{label} at {idx}, got {a[idx]!r}, expected {b[idx]!r}")


def read_arrays(file, schema):
    arrays = {}
    with np.load(file, allow_pickle=False) as archive:
        for key, (shape, kinds) in schema.items():
            x = archive[key]
            if x.shape != shape or x.dtype.kind not in kinds:
                raise ValueError(f"{file.name}/{key} has shape {x.shape}, dtype {x.dtype}")
            if kinds == "f":
                check(x.itemsize == 8, f"{key} float64")
                check(np.isfinite(x), f"{key} finite")
            arrays[key] = x
    return arrays


def read(directory):
    schema = {key: ((N,), "iu") for key in ("panel", "family", "k", "horizon")}
    schema.update({key: ((N,), "f") for key in ("Q", "amplitude", "length", "scale", "block")})
    schema.update(theta=((N, KMAX), "f"), gram=((N, KMAX, KMAX), "f"),
                  mu=((N, KMAX), "f"), uniform=((N, R, TMAX), "f"), coin=((N, R, TMAX), "f"))
    d = read_arrays(directory / "data.npz", schema)
    cells = [(p, f, k, t) for p in range(2) for f in range(1, 5)
             for k in (5, 10, 20, 40) for t in (384, 1024, 2048)]
    if sorted(zip(d["panel"], d["family"], d["k"], d["horizon"])) != cells:
        raise ValueError("Missing, repeated or invalid panel/family/K/T cell")

    shape = (len(METHODS), N, R, TMAX)
    r = read_arrays(directory / "paths.npz", {
        "names": ((len(METHODS),), "US"), "actions": (shape, "i"),
        "loss": (shape, "f"), "probabilities": (shape, "f"), "regret": (shape[:-1], "f")
    })
    names = r["names"].astype(str).tolist()
    if set(names) != METHODS:
        raise ValueError(f"Unexpected methods {names}")
    return d, r, names


def field(d, j, k, label):
    theta, g, mu = (d[x][j] for x in ("theta", "gram", "mu"))
    s, ell = d["scale"][j], d["length"][j]
    check(.04 <= s <= .30 and .35 <= ell <= 1.25, label + " field parameters")
    for x in (theta[k:], g[k:, :], g[:, k:], mu[k:]):
        compare(x, 0, label + " field padding")
    position = theta[:k] * (k / (2 * np.pi))
    nearest = np.rint(position)
    check(np.abs(position - nearest) <= .4 + EPS, label + " site jitter")
    compare(np.sort(nearest % k), np.arange(k), label + " site coverage")
    points = np.column_stack((np.cos(theta[:k]), np.sin(theta[:k])))
    chord = np.linalg.norm(points[:, None] - points[None, :], axis=2)
    z = np.sqrt(3.) * chord / ell
    compare(g[:k, :k], (1 + z) * np.exp(-z), label + " Gram", EPS)
    mu = mu[:k]
    compare([mu.min(), mu.max()], [.5 - s, .5 + s], label + " range", EPS)
    return mu, g[:k, :k]


def two_point(mu, p, first, second, label):
    """Probability p on first. Return the largest conditional variance."""
    for endpoint in (first, second):
        check(np.logical_and(0 <= endpoint, endpoint <= 1), label + " support")
    compare(p * first + (1 - p) * second, mu, label + " stationary mean", EPS)
    return np.max(p * (1 - p) * (first - second) ** 2)


def budget(panel, f, t, mu, a, block, q, label):
    """Bound the sum of conditional variance maxima, before inspecting paths."""
    width = math.ceil(t / 16)
    if panel == 0 and f == 3:
        check(block == int(block) and 0 <= block <= t - width, label + " block")
    else:
        compare(block, 0, label + " unused block")
    if panel == 0 and f == 2:
        check(.025 <= a <= .19, label + " amplitude")
    else:
        compare(a, 0, label + " unused amplitude")
    bern = two_point(mu, mu, 1., 0., label + " Bernoulli")
    if panel == 0:
        check((mu - a >= 0) & (mu + a <= 1), label + " uniform support")
        compare((mu - a + mu + a) / 2, mu, label + " uniform mean", EPS)
        bound, supplied = [(0., 0.), (t * (2 * a)**2 / 12, t * a**2 / 3),
                           (width * bern, width / 4), (t * bern, t / 4)][f - 1]
    elif f == 1:
        first = two_point(mu, 1/8, 1., (8 * mu - 1) / 7, label + " initial")
        # The later variance is paid in expectation, only on the 1/8 branch.
        bound, supplied = first + (t - 1) * bern / 8, .1 + (t - 1) / 32
    elif f == 2:
        v = two_point(mu, .5, mu - .18, mu + .18, label + " previous")
        bound, supplied = t * v, t * .18**2
    elif f == 3:
        v = two_point(mu, .15, 0., mu / .85, label + " oldest")
        bound, supplied = t * v, t * .8**2 * .15 / .85
    else:
        bound, supplied = math.ceil(t / 8) * bern, math.ceil(t / 8) / 4
    compare(q, supplied, label + " supplied Q", EPS)
    check(bound <= q + EPS, label + " analytic variance bound")


def observations(panel, f, mu, a, block, actions, u):
    """Rows are methods times paths. All masks depend only on earlier rounds."""
    rows, t = actions.shape
    means = mu[actions]
    bern = (u < means).astype(float)
    if panel == 0:
        if f == 1:
            return means
        if f == 2:
            return means + a * (2 * u - 1)
        if f == 3:
            time = np.arange(t)
            return np.where((time >= block) & (time < block + math.ceil(t / 16)), bern, means)
        return bern
    if f == 1:
        trigger = u[:, 0] < 1/8
        y = np.where(trigger[:, None], bern, means)
        y[:, 0] = np.where(trigger, 1., (8 * means[:, 0] - 1) / 7)
        return y
    if f == 2:
        previous = np.zeros_like(actions)
        previous[:, 1:] = actions[:, :-1]
        return means + np.where(actions == previous, np.where(u < .5, -.18, .18), 0.)
    if f == 3:
        last = np.full((rows, len(mu)), -1)
        selected = np.empty_like(actions, dtype=bool)
        for s in range(t):
            selected[:, s] = actions[:, s] == last.argmin(axis=1)
            last[np.arange(rows), actions[:, s]] = s
        return np.where(selected, np.where(u < .15, 0., means / .85), means)
    change = np.zeros_like(actions, dtype=bool)
    change[:, 2:] = actions[:, 1:-1] != actions[:, :-2]
    active = change & (np.cumsum(change, axis=1) <= math.ceil(t / 8))
    return np.where(active, bern, means)


def empirical_control(name, actions, y, k, label):
    """Compute each pre-action index from all preceding observed losses."""
    t = actions.shape[1]
    compare(actions[:, :k], np.arange(k), label + " initial actions")
    pulls = actions[:, :-1, None] == np.arange(k)
    counts = np.cumsum(pulls, axis=1)[:, k-1:, :]
    totals = np.cumsum(pulls * y[:, :-1, None], axis=1)[:, k-1:, :]
    scores = totals / counts
    if name == "MOSS":
        bonus = [0.] + [math.sqrt(max(0., math.log(t / (k * n))) / n) for n in range(1, t)]
        scores -= np.asarray(bonus)[counts]
    predictions = np.empty_like(actions)
    predictions[:, :k] = np.arange(k)
    predictions[:, k:] = scores.argmin(axis=2)
    compare(actions, predictions, label + " actions")


def kernel_control(actions, y, g, q, label):
    nr, t = actions.shape
    paths = np.arange(nr)
    mean = np.full((nr, len(g)), .5)
    cov = np.tile(.04 * g, (nr, 1, 1))
    noise = max(1e-8, q / t)
    for s in range(t):
        variances = cov.diagonal(axis1=1, axis2=2)
        check(variances >= 0, label + f" variance at {s}")
        pick = (mean - 1.5 * np.sqrt(variances)).argmin(axis=1)
        compare(actions[:, s], pick, label + f" actions at {s}")
        col = cov[paths, :, pick]
        gain = col / (variances[paths, pick] + noise)[:, None]
        mean += gain * (y[:, s] - mean[paths, pick])[:, None]
        cov -= gain[:, :, None] * col[:, None, :]


def validate(directory, kernel):
    d, r, names = read(directory)
    count = 0
    for j in range(N):
        p, f, k, t = (int(d[x][j]) for x in ("panel", "family", "k", "horizon"))
        q, a, block = (d[x][j] for x in ("Q", "amplitude", "block"))
        label = f"objective {j} panel {p} family {f} K={k} T={t}"
        mu, g = field(d, j, k, label)
        budget(p, f, t, mu, a, block, q, label)
        for key in ("uniform", "coin"):
            tape = d[key][j, :, :t]
            check((0 <= tape) & (tape < 1), label + " " + key)
        for key, pad in (("actions", -1), ("probabilities", 0.), ("loss", 0.)):
            compare(r[key][:, j, :, t:], pad, label + " padded " + key)
        actions, y, prob = (r[x][:, j, :, :t] for x in ("actions", "loss", "probabilities"))
        check((0 <= actions) & (actions < k), label + " action support")
        check((0 <= y) & (y <= 1), label + " observed support")
        check((0 < prob) & (prob <= 1), label + " probability support")
        tape = np.tile(d["uniform"][j, :, :t], (len(names), 1))
        expected = observations(p, f, mu, a, int(block), actions.reshape(-1, t), tape)
        compare(y, expected.reshape(y.shape), label + " loss (method,path,time)", EPS)
        gaps = (mu[actions] - mu.min()).mean(axis=2)
        compare(r["regret"][:, j], gaps, label + " regret (method,path)", EPS)
        for name in ("MOSS", "Greedy", "Kernel"):
            m = names.index(name)
            compare(prob[m], 1., label + " " + name + " deterministic probability")
            if name != "Kernel":
                empirical_control(name, actions[m], y[m], k, label + " " + name)
            elif kernel:
                kernel_control(actions[m], y[m], g, q, label + " Kernel")
        count += actions.size
    controls = "MOSS, Greedy" + (", Kernel" if kernel else "")
    print(f"PASS {N} objectives, {N * R * len(names)} paths, {count} observations. "
          f"Verified fields, support, budgets, observation laws, gaps and actions of {controls}.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path, nargs="?", default=Path(__file__).resolve().parent / "results")
    parser.add_argument("--kernel", action="store_true", help="also compare every Kernel decision")
    args = parser.parse_args()
    validate(args.directory, args.kernel)
