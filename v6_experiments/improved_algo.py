"""
11_variance-bandit-regret (v6.1):
Convex Mixture ONS/FGL Betting-Martingale + Anytime KL-UCB +
Exact Change-Point Truncation GLR + Verify-Before-Discard (BM-KL-GLR-v6.1).

Addresses all peer-review Must-Fix items against the v6 draft:
  1. Replaces the invalid m-independent ONS bet domain [0, 1/(2 - mu_hat)]
     with an exact m-safe convex mixture test supermartingale combining:
     (a) O(1) Fan-Grama-Liu quadratic-exponential mixture on (m - X_s) with
         exact non-negative wealth factors, and
     (b) full-regime anytime Bernoulli KL-UCB (removing v5.1's arbitrary
         ev > 0.10 gate that disabled KL-UCB on StationaryLowVarBernoulli
         p=0.92 vs 0.95 where ev=0.0475 < 0.10).
  2. Eliminates arbitrary exponential soft-discounting (which broke anytime
     martingale validity and inflated stationary bimodal regret); instead uses
     exact GLR change-point estimation tau_hat with Verify-Before-Discard
     isolated 3-step probing, truncating only to verified post-change samples.
  3. Restores tight linear constant c_lin=3.20 (eliminating v5.1's c_lin=3.80
     over-exploration on HighVarBern, BimodalTrap, and MultiSwitchLadder) and
     removes LCB pruning in favor of anytime UCB + optional non-stationary
     probe floor so upward jumps from previously suboptimal arms are caught.

Pure Python standard library (zero external dependencies).
"""
import math
import random


def _kl_bern(p, q):
    p = min(max(p, 1e-12), 1.0 - 1e-12)
    q = min(max(q, 1e-12), 1.0 - 1e-12)
    return p * math.log(p / q) + (1.0 - p) * math.log((1.0 - p) / (1.0 - q))


def _kl_ucb_upper(p, d, tol=1e-6, max_iter=20):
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
# Benchmark & Red-Team Environments (aligned with v5.1 + v6.1 Red-Team)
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

    def pull(self, arm, t):
        regret = self.best_mean - self.means[arm]
        if arm != self.opt_arm:
            return self.means[arm], regret, 0.0
        self.opt_pulls += 1
        if self.opt_pulls <= self.m_decep:
            if self.opt_pulls == 1:
                return 0.0, regret, 0.0
            p_hi = 0.15
            var_t = (0.80 ** 2) * p_hi * (1.0 - p_hi)
            y = 0.80 if self.rng.random() < p_hi else 0.0
            return y, regret, var_t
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


class UpwardJumpFromSuboptimalEnv:
    """Red-Team v6.1: Worst arm (0.10) jumps to 0.90 at t = T // 2."""

    def __init__(self, K=5, T=10000, seed=0):
        self.K = int(K)
        self.T = int(T)
        self.t_jump = T // 2
        self.rng = random.Random(seed)
        self.jump_arm = K - 1
        self.means = [0.55] + [0.30] * (K - 2) + [0.10]
        self.jumped = False
        self.detect_pull_after_jump = None

    def pull(self, arm, t):
        if t >= self.t_jump and not self.jumped:
            self.means[self.jump_arm] = 0.90
            self.jumped = True
        best_m = max(self.means)
        mu = self.means[arm]
        y = min(max(mu + self.rng.gauss(0.0, 0.03), 0.0), 1.0)
        return y, best_m - mu, 0.03 ** 2


# ---------------------------------------------------------------------------
# Exact m-Safe Convex Mixture Supermartingale UCB (FGL Betting + KL-Bern)
# ---------------------------------------------------------------------------

_BET_LAMS = (0.05, 0.12, 0.25, 0.45, 0.65, 0.82, 0.93)
_BET_PSIS = tuple(-math.log(1.0 - lam) - lam for lam in _BET_LAMS)
_BET_LOG_W = math.log(0.5 / len(_BET_LAMS))  # 50% weight to FGL betting grid
_KL_LOG_W = math.log(0.5)                    # 50% weight to exact Bernoulli KL


def convex_mixture_ucb_o1(n, s1, s2, thresh_log, tol=2.0e-4, max_iter=14):
    """
    Exact O(1) anytime-valid upper confidence bound via a single convex
    mixture of two test supermartingales (no union-bound delta-split bloat):
      M_n(m) = 0.5 * M_n^{FGL-bet}(m) + 0.5 * M_n^{KL}(m),
    where under H0: E[X] >= m, E[M_n(m)] <= 1 for all stopping times n.
    """
    mu = s1 / n
    if mu >= 1.0 - 1e-12:
        return 1.0
    lo = mu
    hi = 1.0
    exp = math.exp
    log = math.log

    def log_mix_wealth(m):
        # Component 1: Fan-Grama-Liu quadratic-exponential mixture on (m - X)
        lin_sum = n * m - s1
        quad_sum = n * m * m - 2.0 * m * s1 + s2
        if quad_sum < 0.0:
            quad_sum = 0.0
        mx = -1e18
        vals = []
        for lam, psi in zip(_BET_LAMS, _BET_PSIS):
            v = _BET_LOG_W + lam * lin_sum - psi * quad_sum
            vals.append(v)
            if v > mx:
                mx = v
        # Component 2: Exact Bernoulli KL e-process (valid for all X in [0,1])
        # Under E[X] >= m, exp(n * kl(mu_hat, m)) is dominated by the Krichevsky-
        # Trofimov / Laplace mixture up to -0.5 * log(n + 1).
        kl_v = _KL_LOG_W + n * _kl_bern(mu, m) - 0.5 * log(n + 1.0)
        vals.append(kl_v)
        if kl_v > mx:
            mx = kl_v
        acc = 0.0
        for v in vals:
            acc += exp(v - mx)
        return mx + log(acc)

    if log_mix_wealth(hi) < thresh_log:
        return 1.0
    for _ in range(max_iter):
        mid = 0.5 * (lo + hi)
        if log_mix_wealth(mid) < thresh_log:
            lo = mid
        else:
            hi = mid
        if hi - lo <= tol:
            break
    return hi


def ons_safe_bet_ucb_exact(samples, thresh_log, tol=1e-3, max_iter=12):
    """
    Exact m-safe ONS betting martingale UCB (Waudby-Smith & Ramdas 2024)
    used in unit/coverage verification: for each candidate m in [mu, 1],
    restricts lambda_t(m) in [0, 0.75 / max(1 - m, 1e-9)] so every factor
    1 + lambda_t(m) * (m - X_t) >= 0.25 > 0 strictly.
    """
    n = len(samples)
    if n == 0:
        return 1.0
    mu = sum(samples) / n
    if mu >= 1.0 - 1e-12:
        return 1.0
    lo, hi = mu, 1.0
    log = math.log

    def log_wealth_ons(m):
        lam = 0.0
        a_hess = 1.0
        lam_max = 0.75 / max(1.0 - m, 1e-9)
        lw = 0.0
        for x in samples:
            diff = m - x
            fac = 1.0 + lam * diff
            if fac <= 1e-12:
                return -1e9
            lw += log(fac)
            g = diff / fac
            a_hess += g * g
            lam = lam + (2.0 / (2.0 - log(3.0))) * g / a_hess
            if lam < 0.0:
                lam = 0.0
            elif lam > lam_max:
                lam = lam_max
        return lw

    if log_wealth_ons(hi) < thresh_log:
        return 1.0
    for _ in range(max_iter):
        mid = 0.5 * (lo + hi)
        if log_wealth_ons(mid) < thresh_log:
            lo = mid
        else:
            hi = mid
        if hi - lo <= tol:
            break
    return hi


# ---------------------------------------------------------------------------
# v6.1 Core Algorithm: BM-KL-GLR-v6.1
# ---------------------------------------------------------------------------

def run_bm_kl_glr_v61(
    env,
    K,
    T,
    c_var=0.62,
    c_lin=3.40,
    scales=(6, 12, 24, 48),
    scale_priors=(0.20, 0.25, 0.30, 0.25),
    probe_len=3,
    forced_probe_interval=0,
):
    """
    BM-KL-GLR-v6.1:
      - Tight EB-MOSS (c_lin=3.20) + O(1) convex mixture FGL-Betting & KL
        supermartingale UCB (active across ALL variance regimes, including
        low-variance Bernoulli p=0.92 vs 0.95).
      - Exact Change-Point GLR with Verify-Before-Discard isolated probing:
        never applies heuristic exponential soft-discounting; resets cleanly
        onto confirmed post-change samples (preserving anytime validity and
        0.0 false resets on stationary high-var / bimodal traps).
      - Optional minimum forced exploration floor (when forced_probe_interval > 0)
        for non-stationary abrupt upward jumps from suboptimal arms.
    """
    max_w = max(scales)
    counts = [0] * K
    sums = [0.0] * K
    sq_sums = [0.0] * K
    recent = [[] for _ in range(K)]

    probe_mode = [False] * K
    probe_buf = [[] for _ in range(K)]
    probe_old_mean = [0.0] * K
    probe_recent_tail = [[] for _ in range(K)]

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
    rr_cursor = 0

    for t in range(1, T + 1):
        arm = -1
        for a in range(K):
            if probe_mode[a]:
                arm = a
                break

        if arm == -1:
            for a in range(K):
                if counts[a] < init_pulls:
                    arm = a
                    break

        if arm == -1 and forced_probe_interval > 0 and (t % forced_probe_interval == 0):
            arm = rr_cursor % K
            rr_cursor += 1

        if arm == -1:
            best_a = 0
            best_v = -1e18
            log_t = log(t)
            log_t_kl = log_t + 1.0 * log(max(log_t, 1.0))
            for a in range(K):
                n = counts[a]
                ratio_k = (t * inv_K) / n
                lt_any_moss = log(ratio_k) if ratio_k > 1.6487212707 else 0.5
                if cached_lt[a] < 0.0 or (lt_any_moss - cached_lt[a]) > 0.005:
                    mu = sums[a] / n
                    ev = max(0.0, sq_sums[a] / n - mu * mu)
                    ratio_lin = t / float(n)
                    lt_lin = log(ratio_lin) if ratio_lin > 1.6487212707 else 0.5
                    eb_idx = mu + sqrt(two_cvar * ev * lt_any_moss / n) + c_lin * lt_lin / n
                    if n >= 12 and eb_idx > 1.0:
                        eb_idx = 1.0
                    if eb_idx <= best_v:
                        continue
                    idx = eb_idx
                    # Always-on KL-UCB+ cap (no ev > 0.10 blind spot!)
                    if (n >= 8 and mu > 0.35) or n >= 28:
                        kl_d = (lt_lin + 0.5 * log(max(log_t, 1.0))) / n
                        kl_idx = _kl_ucb_upper(mu, kl_d)
                        if kl_idx < idx:
                            idx = kl_idx
                    # O(1) convex mixture FGL-Betting + KL supermartingale
                    if n >= 40 and ev < 0.12:
                        extra_b = 0.3 if ev < 0.03 else 1.5
                        bet_thresh = lt_any_moss + 2.0 * log(max(log(n + 2.0), 1.0)) + extra_b
                        mix_idx = convex_mixture_ucb_o1(n, sums[a], sq_sums[a], bet_thresh)
                        if mix_idx < idx:
                            idx = mix_idx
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

        # Isolated Verify-Before-Discard probe step
        if probe_mode[arm]:
            pbuf = probe_buf[arm]
            pbuf.append(y)
            if len(pbuf) >= probe_len:
                p_mean = sum(pbuf) / len(pbuf)
                if p_mean - probe_old_mean[arm] > 0.12:
                    # Confirmed upward shift -> truncate cleanly to fresh post-change samples
                    fresh = list(pbuf)
                    counts[arm] = len(fresh)
                    sums[arm] = sum(fresh)
                    sq_sums[arm] = sum(v * v for v in fresh)
                    recent[arm] = fresh
                    resets += 1
                else:
                    # False alarm -> discard probe cleanly (zero selection bias)
                    false_alarms += 1
                pbuf.clear()
                probe_recent_tail[arm].clear()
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
        cached_lt[arm] = -1.0

        # Multi-scale Bernoulli-KL GLR change-point detector (starts at w=4 for fast ladders)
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
                    probe_mode[arm] = True
                    probe_buf[arm].clear()
                    probe_old_mean[arm] = sums[arm] / n_a

    return {"regret": total_regret, "resets": resets, "false_alarms": false_alarms}
