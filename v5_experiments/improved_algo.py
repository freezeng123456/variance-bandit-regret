"""
11_variance-bandit-regret (v5.1):
O(1) Mixture Quadratic-Exponential Betting-Martingale MOSS +
Verify-Before-Discard Hard Reset + Lazy Index Caching (BM-MOSS-v5.1).

Addresses all peer-review Must-Fix items against the v5 draft:
  1. Replaces the non-O(1) degree-n polynomial wealth process with the exact
     O(1) sufficient-statistic Fan-Grama-Liu / Waudby-Smith-Ramdas quadratic
     exponential supermartingale mixture over positive multipliers lambda_j
     acting on (m - X_s) [equivalently negative bets on (X_s - m) for UCB],
     requiring only (n, S_1, S_2) and O(1) evaluation per candidate m.
  2. Fixes the betting sign direction: testing H0: E[X] >= m against E[X] < m
     requires positive lambda on (m - X_s), so E[exp(lambda(m - X) -
     psi_E(lambda)(m - X)^2)] <= 1 under H0.
  3. Eliminates false-alarm selection bias in Verify-Before-Discard: if the
     3-step isolated probe confirms an upward shift, hard-reset and initialize
     solely from the 3 independent probe samples; if rejected (false alarm),
     discard the probe buffer rather than merging it into old history.
  4. Uses lazy per-arm UCB caching when log(t / (K * n)) changes by < 1% to
     accelerate pure-Python execution.

Pure Python standard library (zero external dependencies).
"""
import math
import random


def _kl_bern(p, q):
    p = min(max(p, 1e-12), 1.0 - 1e-12)
    q = min(max(q, 1e-12), 1.0 - 1e-12)
    return p * math.log(p / q) + (1.0 - p) * math.log((1.0 - p) / (1.0 - q))


def _kl_ucb_upper(p, d, tol=1e-7, max_iter=24):
    if p >= 1.0 - 1e-12 or d <= 0.0:
        return min(1.0, p)
    lo = max(p, 1e-12)
    hi = 1.0 - 1e-12
    if _kl_bern(lo, hi) <= d:
        return 1.0
    for _ in range(max_iter):
        mid = 0.5 * (lo + hi)
        if _kl_bern(p, mid) <= d:
            lo = mid
        else:
            hi = mid
        if hi - lo <= tol:
            break
    return hi


# ---------------------------------------------------------------------------
# Benchmark & Red-Team Environments (aligned with v4_experiments)
# ---------------------------------------------------------------------------

class DeceptiveVarianceBudgetEnv:
    def __init__(self, K, T, r, m_decep=6, Q=2.0, seed=0):
        self.K = int(K)
        self.T = int(T)
        self.r = float(r)
        self.m_decep = int(m_decep)
        self.Q = float(Q)
        self.rng = random.Random(seed)
        self.opt_arm = self.rng.randrange(1, K)
        self.means = [0.10] * K
        self.means[0] = 0.60
        self.means[self.opt_arm] = 0.80
        self.best_mean = 0.80
        self.opt_pulls = 0
        self.step_vars = []

    def pull(self, arm, t):
        regret = self.best_mean - self.means[arm]
        if arm != self.opt_arm:
            self.step_vars.append(0.0)
            return self.means[arm], regret, 0.0
        self.opt_pulls += 1
        if self.opt_pulls <= self.m_decep:
            if self.opt_pulls == 1:
                self.step_vars.append(0.0)
                return 0.0, regret, 0.0
            p_hi = 0.15
            var_t = (0.80 ** 2) * p_hi * (1.0 - p_hi)
            self.step_vars.append(var_t)
            y = 0.80 if self.rng.random() < p_hi else 0.0
            return y, regret, var_t
        self.step_vars.append(0.0)
        return 0.80, regret, 0.0


class ConstantDeceptivePrefixEnv:
    def __init__(self, K=5, T=20000, m_decep=25, seed=0):
        self.K = int(K)
        self.T = int(T)
        self.m_decep = int(m_decep)
        self.rng = random.Random(seed)
        self.opt_arm = self.rng.randrange(1, K)
        self.means = [0.50] * K
        self.means[self.opt_arm] = 0.80
        self.best_mean = 0.80
        self.opt_pulls = 0

    def pull(self, arm, t):
        regret = self.best_mean - self.means[arm]
        if arm != self.opt_arm:
            y = min(max(0.50 + self.rng.gauss(0.0, 0.02), 0.0), 1.0)
            return y, regret, 0.02 ** 2
        self.opt_pulls += 1
        if self.opt_pulls <= self.m_decep:
            return 0.40, regret, 0.0
        return 0.80, regret, 0.0


class MultiSwitchLadderEnv:
    def __init__(self, K, T, r=float("inf"), seed=0):
        self.K = int(K)
        self.T = int(T)
        self.r = float(r)
        self.rng = random.Random(seed)
        others = list(range(1, K))
        self.rng.shuffle(others)
        self.means = [0.10] * K
        self.means[0] = 0.40
        self.decep_len = [0] * K
        n_tiers = min(3, K - 1)
        tier_means = [0.58, 0.72, 0.85][:n_tiers]
        tier_deceps = [2, 4, 7][:n_tiers]
        for idx in range(n_tiers):
            a = others[idx]
            self.means[a] = tier_means[idx]
            self.decep_len[a] = tier_deceps[idx]
        self.best_mean = max(self.means)
        self.pulls = [0] * K

    def pull(self, arm, t):
        self.pulls[arm] += 1
        regret = self.best_mean - self.means[arm]
        dlen = self.decep_len[arm]
        if dlen > 0 and self.pulls[arm] <= dlen:
            if self.pulls[arm] == 1:
                return 0.05, regret, 0.0
            hi = self.means[arm]
            y = hi if self.rng.random() < 0.20 else 0.05
            return y, regret, (hi ** 2) * 0.16
        return self.means[arm], regret, 0.0


class StationaryLowVarBernoulliEnv:
    def __init__(self, K, T, r=float("inf"), seed=0):
        self.K = int(K)
        self.T = int(T)
        self.r = float(r)
        self.rng = random.Random(seed)
        self.means = [0.50] * K
        self.means[0] = 0.92
        self.means[1] = 0.95
        self.best_mean = 0.95

    def pull(self, arm, t):
        p = self.means[arm]
        y = 1.0 if self.rng.random() < p else 0.0
        return y, self.best_mean - p, p * (1.0 - p)


class LowVarGaussianTinyGapEnv:
    def __init__(self, K, T, sigma=0.04, gap=0.04, seed=0):
        self.K = int(K)
        self.T = int(T)
        self.sigma = float(sigma)
        self.rng = random.Random(seed)
        self.means = [0.70 - gap] * K
        self.opt_arm = self.rng.randrange(0, K)
        self.means[self.opt_arm] = 0.70
        self.best_mean = 0.70

    def pull(self, arm, t):
        mu = self.means[arm]
        y = min(max(mu + self.rng.gauss(0.0, self.sigma), 0.0), 1.0)
        return y, self.best_mean - mu, self.sigma ** 2


class HighVarBernoulliEnv:
    def __init__(self, K, T, p_best=0.55, p_sub=0.50, seed=0):
        self.K = int(K)
        self.T = int(T)
        self.rng = random.Random(seed)
        self.means = [p_sub] * K
        self.means[0] = p_best
        self.best_mean = float(p_best)

    def pull(self, arm, t):
        p = self.means[arm]
        y = 1.0 if self.rng.random() < p else 0.0
        return y, self.best_mean - p, p * (1.0 - p)


class BimodalTrapEnv:
    def __init__(self, K, T, p_best=0.35, p_sub=0.28, seed=0):
        self.K = int(K)
        self.T = int(T)
        self.rng = random.Random(seed)
        self.means = [p_sub] * K
        self.means[0] = p_best
        self.best_mean = float(p_best)

    def pull(self, arm, t):
        p = self.means[arm]
        y = 1.0 if self.rng.random() < p else 0.0
        return y, self.best_mean - p, p * (1.0 - p)


class SkewedTwoPointEnv:
    """Red-Team v5: Strongly skewed two-point law (P(X=1)=0.01, P(X=0)=0.99)."""

    def __init__(self, K=5, T=20000, p_best=0.04, p_sub=0.01, seed=0):
        self.K = int(K)
        self.T = int(T)
        self.rng = random.Random(seed)
        self.means = [p_sub] * K
        self.means[0] = p_best
        self.best_mean = float(p_best)

    def pull(self, arm, t):
        p = self.means[arm]
        y = 1.0 if self.rng.random() < p else 0.0
        return y, self.best_mean - p, p * (1.0 - p)


# ---------------------------------------------------------------------------
# v4.1 Baseline (PM-EB-MOSS-v4.1) for Direct Comparison
# ---------------------------------------------------------------------------

def run_pm_eb_moss_v41(
    env,
    K,
    T,
    c_var=0.75,
    c_lin=3.20,
    scales=(8, 16, 32, 64),
    scale_priors=(0.15, 0.25, 0.30, 0.30),
    use_kl_cap=True,
):
    max_w = max(scales)
    counts = [0] * K
    sums = [0.0] * K
    sq_sums = [0.0] * K
    recent = [[] for _ in range(K)]
    resets = 0
    total_regret = 0.0
    init_pulls = 2
    pull = env.pull
    log = math.log
    exp = math.exp
    sqrt = math.sqrt
    two_cvar = 2.0 * c_var
    base_alpha_log = log(max(T * K, 16))
    inv_K = 1.0 / float(K)

    for t in range(1, T + 1):
        reinit_arm = -1
        for a in range(K):
            if counts[a] < init_pulls:
                reinit_arm = a
                break
        if reinit_arm != -1:
            arm = reinit_arm
        else:
            best_a = 0
            best_v = -1e18
            log_t = log(t)
            log_t_kl = log_t + 3.0 * log(max(log_t, 1.0))
            for a in range(K):
                n = counts[a]
                mu = sums[a] / n
                ev = max(0.0, sq_sums[a] / n - mu * mu)
                ratio_k = (t * inv_K) / n
                lt_any_moss = log(ratio_k) if ratio_k > 1.6487212707 else 0.5
                ratio_lin = t / float(n)
                lt_lin = log(ratio_lin) if ratio_lin > 1.6487212707 else 0.5
                eb_idx = mu + sqrt(two_cvar * ev * lt_any_moss / n) + c_lin * lt_lin / n
                if use_kl_cap and n >= 16 and eb_idx > 1.0:
                    eb_idx = 1.0
                if eb_idx <= best_v:
                    continue
                if use_kl_cap and ev > 0.10 and n >= 8:
                    kl_idx = _kl_ucb_upper(mu, log_t_kl / n)
                    idx = eb_idx if eb_idx < kl_idx else kl_idx
                else:
                    idx = eb_idx
                if idx > best_v:
                    best_v = idx
                    best_a = a
            arm = best_a

        y, reg, _ = pull(arm, t)
        total_regret += reg
        rec = recent[arm]
        rec.append(y)
        if len(rec) > max_w:
            rec.pop(0)
        n_a = counts[arm] + 1
        counts[arm] = n_a
        sums[arm] += y
        sq_sums[arm] += y * y

        if n_a >= scales[0] + 4:
            len_rec = len(rec)
            pen_iter = 2.0 * log(max(log(n_a), 1.0))
            log_terms = []
            for w, pi_w in zip(scales, scale_priors):
                if n_a >= w + 4 and len_rec >= w:
                    r_sum = sum(rec[len_rec - w :])
                    old_n = n_a - w
                    old_mean = (sums[arm] - r_sum) / old_n
                    rec_mean = r_sum / w
                    if rec_mean - old_mean > 0.15:
                        pool_mean = sums[arm] / n_a
                        glr = old_n * _kl_bern(old_mean, pool_mean) + w * _kl_bern(rec_mean, pool_mean)
                        log_terms.append(math.log(pi_w) + glr - pen_iter)
            if log_terms:
                m_max = max(log_terms)
                log_mix_e = m_max + log(sum(exp(v - m_max) for v in log_terms))
                if log_mix_e > base_alpha_log:
                    counts[arm] = 0
                    sums[arm] = 0.0
                    sq_sums[arm] = 0.0
                    recent[arm].clear()
                    resets += 1

    return {"regret": total_regret, "resets": resets}


# ---------------------------------------------------------------------------
# v5.1 Core Algorithm: O(1) Mixture Quadratic-Exponential Betting-Martingale MOSS
# ---------------------------------------------------------------------------

# Precompute Fan-Grama-Liu supermartingale multipliers on (m - X_s):
# For lam in (0, 1), psi_E(lam) = -log(1 - lam) - lam satisfies
#   log(1 + lam * (m - X)) >= lam * (m - X) - psi_E(lam) * (m - X)^2
# for all m, X in [0, 1], giving an exact O(1) supermartingale in (n, S1, S2).
_BET_LAMS = (0.08, 0.20, 0.40, 0.65, 0.85, 0.95)
_BET_PSIS = tuple(-math.log(1.0 - lam) - lam for lam in _BET_LAMS)
_BET_LOG_PI = math.log(1.0 / len(_BET_LAMS))


def _betting_ucb_o1(n, s1, s2, thresh_log, tol=2.5e-4, max_iter=12):
    """
    O(1) per-evaluation bisection for the mixture quadratic-exponential
    supermartingale UCB:
      sup { m in [mu_hat, 1] : log E_n(m) < thresh_log }.
    """
    mu = s1 / n
    if mu >= 1.0 - 1e-12:
        return 1.0
    lo = mu
    hi = 1.0
    exp = math.exp
    log = math.log

    # Check if m = 1.0 is already not rejected
    def log_wealth(m):
        lin_sum = n * m - s1
        quad_sum = n * m * m - 2.0 * m * s1 + s2
        if quad_sum < 0.0:
            quad_sum = 0.0
        vals = []
        mx = -1e18
        for lam, psi in zip(_BET_LAMS, _BET_PSIS):
            v = lam * lin_sum - psi * quad_sum
            vals.append(v)
            if v > mx:
                mx = v
        acc = 0.0
        for v in vals:
            acc += exp(v - mx)
        return _BET_LOG_PI + mx + log(acc)

    if log_wealth(hi) < thresh_log:
        return 1.0
    for _ in range(max_iter):
        mid = 0.5 * (lo + hi)
        if log_wealth(mid) < thresh_log:
            lo = mid
        else:
            hi = mid
        if hi - lo <= tol:
            break
    return hi


def run_bm_moss_v51(
    env,
    K,
    T,
    c_var=0.75,
    c_lin=3.80,
    scales=(6, 12, 24, 48),
    scale_priors=(0.20, 0.25, 0.30, 0.25),
    probe_len=3,
    use_betting=True,
    use_verify_reset=True,
):
    """
    BM-MOSS-v5.1:
      - O(1) mixture quadratic-exponential betting-martingale upper bound
        combined with smooth anytime deterministic-support EB-MOSS & KL-UCB cap.
      - Verify-Before-Discard Hard Reset: upon e-GLRT trigger, enters a
        3-step isolated probe phase; if upward shift is confirmed, resets
        directly onto the 3 fresh probe samples (eliminating blind cold-start
        regret); if false alarm, discards probe buffer without polluting old
        history (eliminating downward selection bias).
      - Lazy per-arm UCB cache when log(t / (K * n)) changes by < 1%.
    """
    max_w = max(scales)
    counts = [0] * K
    sums = [0.0] * K
    sq_sums = [0.0] * K
    recent = [[] for _ in range(K)]

    # Verify-Before-Discard state
    probe_mode = [False] * K
    probe_buf = [[] for _ in range(K)]
    probe_old_mean = [0.0] * K

    # Lazy UCB cache
    cached_idx = [1.0] * K
    cached_lt = [-1.0] * K

    resets = 0
    false_alarms = 0
    total_regret = 0.0
    init_pulls = 2
    pull = env.pull
    log = math.log
    exp = math.exp
    sqrt = math.sqrt
    two_cvar = 2.0 * c_var
    base_alpha_log = log(max(T * K, 16))
    inv_K = 1.0 / float(K)

    for t in range(1, T + 1):
        # Priority 1: Finish active isolated probe (Verify-Before-Discard)
        arm = -1
        for a in range(K):
            if probe_mode[a]:
                arm = a
                break

        # Priority 2: Initial or post-reset 2-step warm-up
        if arm == -1:
            for a in range(K):
                if counts[a] < init_pulls:
                    arm = a
                    break

        # Priority 3: Anytime index selection with lazy caching
        if arm == -1:
            best_a = 0
            best_v = -1e18
            log_t = log(t)
            log_t_kl = log_t + 3.0 * log(max(log_t, 1.0))
            for a in range(K):
                n = counts[a]
                ratio_k = (t * inv_K) / n
                lt_any_moss = log(ratio_k) if ratio_k > 1.6487212707 else 0.5
                # Lazy refresh if threshold shifted >= 1% or uninitialized
                if cached_lt[a] < 0.0 or abs(lt_any_moss - cached_lt[a]) > 0.01 * max(cached_lt[a], 0.5):
                    mu = sums[a] / n
                    ev = max(0.0, sq_sums[a] / n - mu * mu)
                    ratio_lin = t / float(n)
                    lt_lin = log(ratio_lin) if ratio_lin > 1.6487212707 else 0.5
                    eb_idx = mu + sqrt(two_cvar * ev * lt_any_moss / n) + c_lin * lt_lin / n
                    if n >= 16 and eb_idx > 1.0:
                        eb_idx = 1.0
                    idx = eb_idx
                    if use_betting and n >= 40:
                        # Anytime stitched threshold for betting martingale
                        bet_thresh = lt_any_moss + 2.0 * log(max(log(n + 2.0), 1.0)) + 1.5
                        bet_idx = _betting_ucb_o1(n, sums[a], sq_sums[a], bet_thresh)
                        if bet_idx < idx:
                            idx = bet_idx
                    if ev > 0.10 and n >= 8:
                        kl_idx = _kl_ucb_upper(mu, log_t_kl / n)
                        if kl_idx < idx:
                            idx = kl_idx
                    cached_idx[a] = idx
                    cached_lt[a] = lt_any_moss
                else:
                    idx = cached_idx[a]
                if idx > best_v:
                    best_v = idx
                    best_a = a
            arm = best_a

        y, reg, _ = pull(arm, t)
        total_regret += reg

        # Handle isolated probe step
        if probe_mode[arm]:
            pbuf = probe_buf[arm]
            pbuf.append(y)
            if len(pbuf) >= probe_len:
                p_mean = sum(pbuf) / len(pbuf)
                if p_mean - probe_old_mean[arm] > 0.12:
                    # Confirmed upward shift -> Hard Reset directly onto fresh probe samples
                    counts[arm] = len(pbuf)
                    sums[arm] = sum(pbuf)
                    sq_sums[arm] = sum(v * v for v in pbuf)
                    recent[arm] = list(pbuf)
                    resets += 1
                else:
                    # False alarm -> discard probe samples cleanly (zero selection bias)
                    false_alarms += 1
                pbuf.clear()
                probe_mode[arm] = False
                cached_lt[arm] = -1.0
            continue

        # Standard state update
        rec = recent[arm]
        rec.append(y)
        if len(rec) > max_w:
            rec.pop(0)
        n_a = counts[arm] + 1
        counts[arm] = n_a
        sums[arm] += y
        sq_sums[arm] += y * y
        cached_lt[arm] = -1.0  # invalidate pulled arm cache

        # Prior-weighted multi-scale mixture e-GLRT guard
        if n_a >= scales[0] + 4:
            len_rec = len(rec)
            pen_iter = 2.0 * log(max(log(n_a), 1.0))
            log_terms = []
            for w, pi_w in zip(scales, scale_priors):
                if n_a >= w + 4 and len_rec >= w:
                    r_sum = sum(rec[len_rec - w :])
                    old_n = n_a - w
                    old_mean = (sums[arm] - r_sum) / old_n
                    rec_mean = r_sum / w
                    if rec_mean - old_mean > 0.15:
                        pool_mean = sums[arm] / n_a
                        glr = old_n * _kl_bern(old_mean, pool_mean) + w * _kl_bern(rec_mean, pool_mean)
                        log_terms.append(math.log(pi_w) + glr - pen_iter)
            if log_terms:
                m_max = max(log_terms)
                log_mix_e = m_max + log(sum(exp(v - m_max) for v in log_terms))
                if log_mix_e > base_alpha_log:
                    if use_verify_reset:
                        probe_mode[arm] = True
                        probe_buf[arm].clear()
                        probe_old_mean[arm] = sums[arm] / n_a
                    else:
                        counts[arm] = 0
                        sums[arm] = 0.0
                        sq_sums[arm] = 0.0
                        recent[arm].clear()
                        cached_lt[arm] = -1.0
                        resets += 1

    return {"regret": total_regret, "resets": resets, "false_alarms": false_alarms}
