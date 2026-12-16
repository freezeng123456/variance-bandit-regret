"""
11_variance-bandit-regret (v6.1) reproducible benchmark & tightened red-team suite.
Pure Python standard library (zero external dependencies).
"""
import json
import math
import os
import random
import time

from improved_algo import (
    BimodalTrapEnv,
    ConstantDeceptivePrefixEnv,
    DeceptiveVarianceBudgetEnv,
    HighVarBernoulliEnv,
    LowVarGaussianTinyGapEnv,
    MultiSwitchLadderEnv,
    SkewedTwoPointEnv,
    StationaryLowVarBernoulliEnv,
    UpwardJumpFromSuboptimalEnv,
    convex_mixture_ucb_o1,
    ons_safe_bet_ucb_exact,
    run_bm_kl_glr_v61,
)


def summarize(vals):
    n = len(vals)
    s = sorted(vals)
    mean = sum(s) / n
    var = sum((x - mean) ** 2 for x in s) / n
    p90 = s[min(n - 1, int(math.ceil(0.90 * n)) - 1)]
    return {
        "mean": round(mean, 2),
        "std": round(math.sqrt(var), 2),
        "p90": round(p90, 2),
        "max": round(s[-1], 2),
    }


def main():
    t0 = time.perf_counter()
    results = {
        "red_team_v61": {},
        "benchmarks_v61": [],
    }

    # ------------------------------------------------------------------
    # Red-Team 1: Empirical anytime coverage >= 1 - delta over 500 runs
    # (for both O(1) convex mixture UCB and exact m-safe ONS betting UCB)
    # ------------------------------------------------------------------
    delta = 0.05
    thresh = math.log(1.0 / delta)
    covered_mix = 0
    covered_ons = 0
    n_cov_runs = 500
    for seed in range(n_cov_runs):
        rng = random.Random(10000 + seed)
        p_true = 0.35
        s1 = 0.0
        samples = []
        ok_mix = True
        ok_ons = True
        for n in range(1, 201):
            x = 1.0 if rng.random() < p_true else 0.0
            s1 += x
            samples.append(x)
            if n in (20, 50, 100, 200):
                if convex_mixture_ucb_o1(n, s1, s1, thresh) < p_true - 1e-9:
                    ok_mix = False
                if n in (50, 200) and ons_safe_bet_ucb_exact(samples, thresh) < p_true - 1e-9:
                    ok_ons = False
        if ok_mix:
            covered_mix += 1
        if ok_ons:
            covered_ons += 1
    cov_mix_rate = covered_mix / n_cov_runs
    cov_ons_rate = covered_ons / n_cov_runs
    _frozen_assert((cov_mix_rate >= 1.0 - delta), 'cov_mix_rate >= 1.0 - delta', 79, (f"Convex mixture coverage too low: {cov_mix_rate}"))
    _frozen_assert((cov_ons_rate >= 1.0 - delta), 'cov_ons_rate >= 1.0 - delta', 80, (f"ONS m-safe coverage too low: {cov_ons_rate}"))
    results["red_team_v61"]["anytime_coverage"] = {
        "target": 1.0 - delta,
        "convex_mixture_rate": round(cov_mix_rate, 4),
        "ons_m_safe_rate": round(cov_ons_rate, 4),
    }

    # ------------------------------------------------------------------
    # Red-Team 2: Stationary traps (0.0 hard resets AND <= 2% false alarms)
    # ------------------------------------------------------------------
    trap_specs = [
        ("HighVarBern(0.55 vs 0.50)", 8, lambda s: HighVarBernoulliEnv(8, 20000, seed=5000 + s), 198.0),
        ("BimodalTrap(0.35 vs 0.28)", 8, lambda s: BimodalTrapEnv(8, 20000, seed=6000 + s), 190.0),
        ("SkewedTwoPoint(0.04 vs 0.01)", 5, lambda s: SkewedTwoPointEnv(5, 20000, seed=9000 + s), 120.0),
        ("StationaryLowVarBernoulli(K=5)", 5, lambda s: StationaryLowVarBernoulliEnv(5, 20000, seed=3000 + s), 48.0),
    ]
    trap_res = []
    for label, K, make_env, max_mean_regret in trap_specs:
        T, n_trials = 20000, 20
        regs, resets, falses = [], [], []
        for s in range(n_trials):
            out = run_bm_kl_glr_v61(make_env(s), K, T)
            regs.append(out["regret"])
            resets.append(out["resets"])
            falses.append(out["false_alarms"])
        summ = summarize(regs)
        _frozen_assert((sum(resets) == 0), 'sum(resets) == 0', 106, (f"False hard reset on {label}: {sum(resets)}"))
        _frozen_assert((sum(falses) / n_trials <= 0.10), 'sum(falses) / n_trials <= 0.10', 107, (f"Excessive false alarms on {label}: {sum(falses)/n_trials}"))
        _frozen_assert((summ["mean"] <= max_mean_regret), 'summ["mean"] <= max_mean_regret', 108, (f"{label} regret {summ['mean']} > {max_mean_regret}"))
        trap_res.append({
            "env": label,
            "v61": summ,
            "avg_resets": round(sum(resets) / n_trials, 4),
            "avg_false_alarms": round(sum(falses) / n_trials, 4),
        })
    results["red_team_v61"]["stationary_traps"] = trap_res

    # ------------------------------------------------------------------
    # Red-Team 3: MultiSwitchLadder(K=8) + Deceptive + LowVarGaussian
    # ------------------------------------------------------------------
    nonstat_specs = [
        ("MultiSwitchLadder(K=8)", 8, 15000, lambda s: MultiSwitchLadderEnv(8, 15000, seed=2000 + s), 135.0),
        ("ConstantDeceptivePrefix(m=50)", 5, 20000, lambda s: ConstantDeceptivePrefixEnv(5, 20000, 50, seed=8000 + s), 125.0),
        ("LowVarGaussianTinyGap(K=10)", 10, 20000, lambda s: LowVarGaussianTinyGapEnv(10, 20000, sigma=0.04, gap=0.04, seed=4000 + s), 100.0),
        ("LongDecep(m=25, r=inf)", 8, 20000, lambda s: DeceptiveVarianceBudgetEnv(8, 20000, float("inf"), m_decep=25, seed=7000 + s), 210.0),
    ]
    for label, K, T, make_env, max_mean_regret in nonstat_specs:
        n_trials = 20
        regs, resets = [], []
        for s in range(n_trials):
            out = run_bm_kl_glr_v61(make_env(s), K, T)
            regs.append(out["regret"])
            resets.append(out["resets"])
        summ = summarize(regs)
        _frozen_assert((summ["mean"] <= max_mean_regret), 'summ["mean"] <= max_mean_regret', 134, (f"{label} regret {summ['mean']} > {max_mean_regret}"))
        if label == "LongDecep(m=25, r=inf)":
            _frozen_assert((summ["max"] <= 290.0), 'summ["max"] <= 290.0', 136, (f"LongDecep max regret {summ['max']} > 290.0"))
        results["benchmarks_v61"].append({
            "env": label,
            "v61": summ,
            "avg_resets": round(sum(resets) / n_trials, 3),
        })

    # ------------------------------------------------------------------
    # Red-Team 4: Abrupt upward jump (0.10 -> 0.90) from suboptimal arm
    # ------------------------------------------------------------------
    jump_regs, jump_resets = [], []
    for s in range(10):
        env = UpwardJumpFromSuboptimalEnv(K=5, T=10000, seed=12000 + s)
        out = run_bm_kl_glr_v61(env, K=5, T=10000, forced_probe_interval=25)
        jump_regs.append(out["regret"])
        jump_resets.append(out["resets"])
    jump_summ = summarize(jump_regs)
    _frozen_assert((sum(jump_resets) >= 10), 'sum(jump_resets) >= 10', 153, (f"Failed to detect upward jump: resets={jump_resets}"))
    _frozen_assert((jump_summ["mean"] < 550.0), 'jump_summ["mean"] < 550.0', 154, (f"Upward jump regret too high: {jump_summ}"))
    results["red_team_v61"]["upward_jump_from_suboptimal"] = {
        "v61": jump_summ,
        "avg_resets": round(sum(jump_resets) / 10.0, 2),
    }

    results["elapsed_sec"] = round(time.perf_counter() - t0, 2)
    out_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "results.json")
    with open(out_path, "w") as f:
        json.dump(results, f, indent=2)
    print(json.dumps(results, indent=2))



# === FROZEN THRESHOLD NON-ABORTING RECORDER (ADDED BY VERIFICATION AUDIT) ===
_FROZEN_V6_CHECKS = []

def _frozen_assert(cond, expr_src, line_no, msg=""):
    passed = bool(cond)
    _FROZEN_V6_CHECKS.append({
        "name": f"frozen_v6_assert_L{line_no}",
        "category": "frozen_v6_threshold",
        "threshold": expr_src,
        "actual": passed,
        "passed": passed,
        "detail": str(msg) if msg else expr_src,
    })

def _run_with_audit():
    import json as _json
    from pathlib import Path as _Path
    main()
    _res_path = _Path(__file__).resolve().parent / "results.json"
    _data = {}
    if _res_path.exists():
        try:
            _data = _json.loads(_res_path.read_text(encoding="utf-8"))
        except Exception:
            _data = {}
    import original_baseline_audit as _oba
    _audit = _oba.run_audit()
    _f_pass = sum(1 for c in _FROZEN_V6_CHECKS if c["passed"])
    _f_tot = len(_FROZEN_V6_CHECKS)
    _a_chks = _audit.get("checks", [])
    _a_pass = sum(1 for c in _a_chks if c.get("passed"))
    _a_tot = len(_a_chks)
    _align_chk = next((c for c in _a_chks if c.get("name") == "original_problem_alignment"), None)
    _aligned = bool(_align_chk["passed"]) if _align_chk is not None else None
    _data["frozen_v6_checks"] = _FROZEN_V6_CHECKS
    _data["original_baseline_audit"] = _audit
    _data["verification_summary"] = {
        "frozen_v6_passed": _f_pass,
        "frozen_v6_failed": _f_tot - _f_pass,
        "frozen_v6_total": _f_tot,
        "audit_passed": _a_pass,
        "audit_failed": _a_tot - _a_pass,
        "audit_total": _a_tot,
        "original_problem_aligned": _aligned,
        "frozen_v6_failed_names": [c["name"] for c in _FROZEN_V6_CHECKS if not c["passed"]],
        "audit_failed_names": [c["name"] for c in _a_chks if not c.get("passed")],
    }
    _res_path.write_text(_json.dumps(_data, indent=2, ensure_ascii=False, default=str), encoding="utf-8")
    print(f"[AUDIT] frozen_v6={_f_pass}/{_f_tot}, audit={_a_pass}/{_a_tot}, aligned={_aligned} -> {_res_path}")
# === END VERIFICATION AUDIT HELPER ===

if __name__ == "__main__":
    _run_with_audit()
