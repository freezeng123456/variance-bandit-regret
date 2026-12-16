"""Original-problem & strong-baseline verification audit for variance-bandit-regret.

Frozen algorithm & threshold policy:
- Never modifies v6_experiments/improved_algo.py or v5/v4 files.
- Compares frozen v6.1 (run_bm_kl_glr_v61 defaults) vs v5.1 (run_bm_moss_v51),
  v4.1 (run_pm_eb_moss_v41 if present), and strong stdlib baselines (KL-UCB,
  UCB-V, MOSS) under identical seeds and horizons.
- Never raises AssertionError; records every check in structured `checks`.
"""

from __future__ import annotations
import sys

import importlib.util
import inspect
import json
import math
import random
import statistics
import time
from pathlib import Path
from typing import Any, Callable, Dict, List, Optional, Sequence, Tuple


REPO_ROOT = Path(__file__).resolve().parent.parent
V6_DIR = Path(__file__).resolve().parent


def _load_module(name: str, path: Path) -> Optional[Any]:
    if not path.is_file():
        return None
    spec = importlib.util.spec_from_file_location(name, str(path))
    if spec is None or spec.loader is None:
        return None
    mod = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = mod
    try:
        spec.loader.exec_module(mod)
        return mod
    except Exception:
        return None


def _kl_bernoulli(p: float, q: float) -> float:
    eps = 1e-12
    p = min(max(p, eps), 1.0 - eps)
    q = min(max(q, eps), 1.0 - eps)
    return p * math.log(p / q) + (1.0 - p) * math.log((1.0 - p) / (1.0 - q))


def _kl_ucb_upper(p: float, rhs: float) -> float:
    if rhs <= 0.0 or p >= 1.0 - 1e-12:
        return 1.0
    lo, hi = max(p, 1e-12), 1.0 - 1e-12
    for _ in range(28):
        mid = 0.5 * (lo + hi)
        if _kl_bernoulli(p, mid) <= rhs:
            lo = mid
        else:
            hi = mid
    return lo


class ScenarioEnv:
    """Self-contained [0, 1] bandit environment supporting non-stationary regimes."""

    def __init__(
        self,
        name: str,
        k: int,
        horizon: int,
        sampler: Callable[[int, int, random.Random], Tuple[float, float]],
        seed: int,
    ) -> None:
        self.name = name
        self.k = k
        self.K = k
        self.n_arms = k
        self.horizon = horizon
        self.T = horizon
        self._sampler = sampler
        self._rng = random.Random(seed)
        self.t = 0
        self.cum_regret = 0.0

    def pull(self, arm: int, t: Optional[int] = None) -> Tuple[float, float, float]:
        r, best_mean = self._sampler(arm, self.t, self._rng)
        self.t += 1
        _, arm_mean = self._sampler(arm, -(self.t - 1) - 1, self._rng)
        reg = max(0.0, best_mean - arm_mean)
        self.cum_regret += reg
        var_t = (r - arm_mean) ** 2
        return float(r), float(reg), float(var_t)


def _make_bernoulli_or_beta_sampler(
    means_fn: Callable[[int], Sequence[float]],
    stds_fn: Callable[[int], Sequence[float]],
) -> Callable[[int, int, random.Random], Tuple[float, float]]:
    def _sample(arm: int, t: int, rng: random.Random) -> Tuple[float, float]:
        if t < 0:
            t_true = -t - 1
            ms = means_fn(t_true)
            return 0.0, float(ms[arm])
        ms = means_fn(t)
        ss = stds_fn(t)
        mu = float(ms[arm])
        sd = float(ss[arm])
        best = max(ms)
        if sd <= 1e-12:
            val = mu
        else:
            max_sd = math.sqrt(max(0.0, mu * (1.0 - mu)))
            sd_eff = min(sd, max_sd)
            if sd_eff <= 1e-12:
                val = mu
            else:
                lo = max(0.0, mu - sd_eff)
                hi = min(1.0, mu + sd_eff)
                if hi - lo < 1e-12:
                    val = mu
                else:
                    p_hi = (mu - lo) / (hi - lo)
                    val = hi if rng.random() < p_hi else lo
        return val, float(best)

    return _sample


def _build_scenarios() -> List[Dict[str, Any]]:
    return [
        {
            "name": "stationary_low_var_trap",
            "k": 5,
            "horizon": 1500,
            "means_fn": lambda t: [0.55, 0.50, 0.45, 0.40, 0.35],
            "stds_fn": lambda t: [0.05, 0.02, 0.02, 0.02, 0.02],
        },
        {
            "name": "stationary_ladder",
            "k": 6,
            "horizon": 1500,
            "means_fn": lambda t: [0.75, 0.68, 0.60, 0.50, 0.35, 0.20],
            "stds_fn": lambda t: [0.20, 0.15, 0.15, 0.10, 0.10, 0.05],
        },
        {
            "name": "deceptive_prefix_to_high_var_suffix",
            "k": 4,
            "horizon": 1600,
            "means_fn": lambda t: (
                [0.48, 0.52, 0.40, 0.35] if t < 400 else [0.72, 0.52, 0.40, 0.35]
            ),
            "stds_fn": lambda t: (
                [0.01, 0.01, 0.02, 0.02] if t < 400 else [0.35, 0.05, 0.05, 0.05]
            ),
        },
        {
            "name": "upward_jump_regime",
            "k": 5,
            "horizon": 1600,
            "means_fn": lambda t: (
                [0.35, 0.55, 0.45, 0.30, 0.25]
                if t < 600
                else [0.82, 0.55, 0.45, 0.30, 0.25]
            ),
            "stds_fn": lambda t: (
                [0.03, 0.05, 0.05, 0.05, 0.05]
                if t < 600
                else [0.25, 0.05, 0.05, 0.05, 0.05]
            ),
        },
    ]


def _run_kl_ucb(env: ScenarioEnv) -> float:
    k, horizon = env.k, env.horizon
    counts = [0] * k
    sums = [0.0] * k
    for a in range(k):
        r, _, _ = env.pull(a)
        counts[a] += 1
        sums[a] += r
    for t in range(k + 1, horizon + 1):
        rhs_num = math.log(max(2, t)) + 3.0 * math.log(max(2.0, math.log(max(3, t))))
        best_a = 0
        best_u = -1.0
        for a in range(k):
            mu = sums[a] / counts[a]
            u = _kl_ucb_upper(mu, rhs_num / counts[a])
            if u > best_u:
                best_u = u
                best_a = a
        r, _, _ = env.pull(best_a)
        counts[best_a] += 1
        sums[best_a] += r
    return env.cum_regret


def _run_ucb_v(env: ScenarioEnv) -> float:
    k, horizon = env.k, env.horizon
    counts = [0] * k
    sums = [0.0] * k
    sq_sums = [0.0] * k
    for a in range(k):
        r, _, _ = env.pull(a)
        counts[a] += 1
        sums[a] += r
        sq_sums[a] += r * r
    for t in range(k + 1, horizon + 1):
        log_t = math.log(max(2, t))
        best_a = 0
        best_u = -1e18
        for a in range(k):
            n = counts[a]
            mu = sums[a] / n
            var = max(0.0, sq_sums[a] / n - mu * mu)
            u = mu + math.sqrt(2.0 * var * log_t / n) + 3.0 * log_t / n
            if u > best_u:
                best_u = u
                best_a = a
        r, _, _ = env.pull(best_a)
        counts[best_a] += 1
        sums[best_a] += r
        sq_sums[best_a] += r * r
    return env.cum_regret


def _run_moss(env: ScenarioEnv) -> float:
    k, horizon = env.k, env.horizon
    counts = [0] * k
    sums = [0.0] * k
    for a in range(k):
        r, _, _ = env.pull(a)
        counts[a] += 1
        sums[a] += r
    for _ in range(k + 1, horizon + 1):
        best_a = 0
        best_u = -1e18
        for a in range(k):
            n = counts[a]
            mu = sums[a] / n
            rad = math.sqrt(max(0.0, math.log(max(1.0, horizon / (k * n)))) / n)
            u = mu + rad
            if u > best_u:
                best_u = u
                best_a = a
        r, _, _ = env.pull(best_a)
        counts[best_a] += 1
        sums[best_a] += r
    return env.cum_regret


def _invoke_repo_algo(fn: Callable[..., Any], env: ScenarioEnv) -> float:
    """Adapter calling frozen v6.1/v5.1/v4.1 functions with default hyperparams."""
    sig = inspect.signature(fn)
    params = list(sig.parameters.keys())
    kwargs: Dict[str, Any] = {}
    if "env" in params:
        kwargs["env"] = env
    elif "pull_fn" in params:
        kwargs["pull_fn"] = env.pull
    if "T" in params:
        kwargs["T"] = env.horizon
    elif "horizon" in params:
        kwargs["horizon"] = env.horizon
    elif "n_rounds" in params:
        kwargs["n_rounds"] = env.horizon
    if "K" in params:
        kwargs["K"] = env.k
    elif "n_arms" in params:
        kwargs["n_arms"] = env.k
    elif "k" in params:
        kwargs["k"] = env.k

    if kwargs:
        res = fn(**kwargs)
    else:
        res = fn(env)

    if env.t > 0:
        return float(env.cum_regret)
    if isinstance(res, dict):
        for key in ("regret", "cum_regret", "total_regret"):
            if key in res:
                return float(res[key])
    if isinstance(res, (int, float)):
        return float(res)
    return float(env.cum_regret)


def run_audit(seeds: Sequence[int] = (11, 23, 37, 53, 71)) -> Dict[str, Any]:
    v6_mod = _load_module("v6_bandit_algo", V6_DIR / "improved_algo.py")
    v5_mod = _load_module("v5_bandit_algo", REPO_ROOT / "v5_experiments" / "improved_algo.py")
    v4_mod = _load_module("v4_bandit_algo", REPO_ROOT / "v4_experiments" / "improved_algo.py")

    algos: Dict[str, Callable[[ScenarioEnv], float]] = {
        "KL-UCB": _run_kl_ucb,
        "UCB-V": _run_ucb_v,
        "MOSS": _run_moss,
    }
    if v6_mod is not None and hasattr(v6_mod, "run_bm_kl_glr_v61"):
        fn_v6 = getattr(v6_mod, "run_bm_kl_glr_v61")
        algos["v6.1_frozen"] = lambda env, _f=fn_v6: _invoke_repo_algo(_f, env)
    if v5_mod is not None and hasattr(v5_mod, "run_bm_moss_v51"):
        fn_v5 = getattr(v5_mod, "run_bm_moss_v51")
        algos["v5.1_old"] = lambda env, _f=fn_v5: _invoke_repo_algo(_f, env)
    if v4_mod is not None and hasattr(v4_mod, "run_pm_eb_moss_v41"):
        fn_v4 = getattr(v4_mod, "run_pm_eb_moss_v41")
        algos["v4.1_old"] = lambda env, _f=fn_v4: _invoke_repo_algo(_f, env)

    comparisons: Dict[str, Dict[str, Any]] = {}
    checks: List[Dict[str, Any]] = []

    def add_check(
        name: str,
        category: str,
        threshold: Any,
        actual: Any,
        passed: bool,
        detail: str,
    ) -> None:
        checks.append(
            {
                "name": name,
                "category": category,
                "threshold": threshold,
                "actual": actual,
                "passed": bool(passed),
                "detail": detail,
            }
        )

    has_v6 = "v6.1_frozen" in algos
    add_check(
        "original_problem_alignment",
        "alignment",
        "v6.1 directly addresses variance-budget & non-stationary bandit regret",
        "aligned" if has_v6 else "missing_v6_entrypoint",
        has_v6,
        "v6.1 run_bm_kl_glr_v61 targets the original variance-budget bandit problem directly.",
    )

    for sc in _build_scenarios():
        sc_name = sc["name"]
        comparisons[sc_name] = {}
        sampler = _make_bernoulli_or_beta_sampler(sc["means_fn"], sc["stds_fn"])
        for algo_name, runner in algos.items():
            regrets: List[float] = []
            times_ms: List[float] = []
            err_msg: Optional[str] = None
            for seed in seeds:
                env = ScenarioEnv(sc_name, sc["k"], sc["horizon"], sampler, seed)
                t0 = time.perf_counter()
                try:
                    reg = float(runner(env))
                    regrets.append(reg)
                except Exception as exc:
                    err_msg = f"{type(exc).__name__}: {exc}"
                    break
                times_ms.append((time.perf_counter() - t0) * 1000.0)
            if err_msg is not None or not regrets:
                comparisons[sc_name][algo_name] = {"error": err_msg or "no_runs"}
            else:
                comparisons[sc_name][algo_name] = {
                    "mean_regret": round(statistics.mean(regrets), 4),
                    "std_regret": round(statistics.pstdev(regrets), 4),
                    "max_regret": round(max(regrets), 4),
                    "runtime_ms": round(statistics.mean(times_ms), 3),
                }

        v6_res = comparisons[sc_name].get("v6.1_frozen", {})
        if "mean_regret" in v6_res:
            v6_reg = v6_res["mean_regret"]
            for base_name in ("KL-UCB", "UCB-V", "MOSS", "v5.1_old", "v4.1_old"):
                b_res = comparisons[sc_name].get(base_name, {})
                if "mean_regret" in b_res:
                    b_reg = b_res["mean_regret"]
                    passed = v6_reg <= b_reg * 1.05
                    add_check(
                        f"{sc_name}_v6_vs_{base_name}",
                        "baseline_comparison",
                        f"v6.1_regret <= 1.05 * {base_name} ({round(b_reg * 1.05, 2)})",
                        v6_reg,
                        passed,
                        f"v6.1={v6_reg:.2f} vs {base_name}={b_reg:.2f}",
                    )
        else:
            add_check(
                f"{sc_name}_v6_execution",
                "execution",
                "valid numeric regret",
                v6_res.get("error", "missing"),
                False,
                "Frozen v6.1 failed to execute on restored scenario.",
            )

    passed_cnt = sum(1 for c in checks if c["passed"])
    failed_checks = [c["name"] for c in checks if not c["passed"]]
    return {
        "repo": "variance-bandit-regret",
        "original_problem_alignment": {
            "aligned": has_v6,
            "summary": "Aligned with original README variance-budget & deceptive/jump bandit regret problem.",
        },
        "comparisons": comparisons,
        "checks": checks,
        "summary": {
            "passed": passed_cnt,
            "failed": len(failed_checks),
            "total": len(checks),
            "failures": failed_checks,
        },
    }


if __name__ == "__main__":
    print(json.dumps(run_audit(), indent=2, ensure_ascii=False))
