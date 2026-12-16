"""
11_variance-bandit-regret (v5.1) reproducible benchmark, ablation & red-team suite.
Pure Python standard library (zero external dependencies).
"""
import json
import math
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
    _betting_ucb_o1,
    run_bm_moss_v51,
    run_pm_eb_moss_v41,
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
        "red_team_v5": {},
        "benchmarks": [],
        "ablation_long_decep": {},
    }

    # ------------------------------------------------------------------
    # Red-Team A: Unit test O(1) betting-martingale direction & coverage
    # ------------------------------------------------------------------
    # Under H0: X ~ Bernoulli(0.30), UCB at delta = 1e-4 should stay >= 0.30
    import random
    rng = random.Random(42)
    s1 = sum(1.0 if rng.random() < 0.30 else 0.0 for _ in range(200))
    ucb_val = _betting_ucb_o1(200, s1, s1, math.log(10000.0))
    assert 0.30 <= ucb_val <= 0.60, f"Betting UCB direction/tightness failed: {ucb_val}"
    results["red_team_v5"]["unit_betting_ucb"] = round(ucb_val, 4)

    # ------------------------------------------------------------------
    # Red-Team B: ConstantDeceptivePrefix (m=25 and extended m=50)
    # ------------------------------------------------------------------
    const_res = []
    for m_dec in [25, 50]:
        K, T, n_trials = 5, 20000, 20
        r41, r51 = [], []
        for s in range(n_trials):
            r41.append(run_pm_eb_moss_v41(ConstantDeceptivePrefixEnv(K, T, m_dec, seed=8000 + s), K, T)["regret"])
            r51.append(run_bm_moss_v51(ConstantDeceptivePrefixEnv(K, T, m_dec, seed=8000 + s), K, T)["regret"])
        assert sum(r51) / n_trials < 300.0, f"v5.1 locked in on ConstantDecep(m={m_dec})"
        const_res.append({
            "m_decep": m_dec,
            "v41": summarize(r41),
            "v51": summarize(r51),
        })
    results["red_team_v5"]["constant_deceptive"] = const_res

    # ------------------------------------------------------------------
    # Red-Team C: HighVarBern, BimodalTrap, SkewedTwoPoint, LongDecep(m=25)
    # ------------------------------------------------------------------
    red_specs = [
        ("HighVarBern(0.55 vs 0.50)", 8, lambda s: HighVarBernoulliEnv(8, 20000, seed=5000 + s), False),
        ("BimodalTrap(0.35 vs 0.28)", 8, lambda s: BimodalTrapEnv(8, 20000, seed=6000 + s), False),
        ("SkewedTwoPoint(0.04 vs 0.01)", 5, lambda s: SkewedTwoPointEnv(5, 20000, seed=9000 + s), False),
        ("LongDecep(m=25, r=inf)", 8, lambda s: DeceptiveVarianceBudgetEnv(8, 20000, float("inf"), m_decep=25, seed=7000 + s), True),
    ]
    suite_res = []
    for label, K, make_env, allow_reset in red_specs:
        T, n_trials = 20000, 20
        r41, r51, res41, res51 = [], [], [], []
        for s in range(n_trials):
            o41 = run_pm_eb_moss_v41(make_env(s), K, T)
            o51 = run_bm_moss_v51(make_env(s), K, T)
            r41.append(o41["regret"])
            r51.append(o51["regret"])
            res41.append(o41["resets"])
            res51.append(o51["resets"])
        if not allow_reset:
            assert sum(res51) == 0, f"False reset on {label}: {sum(res51)}"
        else:
            assert sum(r51) / n_trials < 210.0, f"LongDecep too high: {summarize(r51)}"
        suite_res.append({
            "env": label,
            "v41": summarize(r41),
            "v51": summarize(r51),
            "v41_avg_resets": round(sum(res41) / n_trials, 3),
            "v51_avg_resets": round(sum(res51) / n_trials, 3),
        })
    results["red_team_v5"]["suite"] = suite_res

    # ------------------------------------------------------------------
    # Standard Benchmark Comparison vs v4.1
    # ------------------------------------------------------------------
    bench_specs = [
        ("Deceptive(m=3, r=1)", 5, 20000, lambda s: DeceptiveVarianceBudgetEnv(5, 20000, 1.0, m_decep=3, seed=1000 + s)),
        ("Deceptive(m=10, r=inf)", 5, 20000, lambda s: DeceptiveVarianceBudgetEnv(5, 20000, float("inf"), m_decep=10, seed=1000 + s)),
        ("LowVarGaussianTinyGap(K=5)", 5, 20000, lambda s: LowVarGaussianTinyGapEnv(5, 20000, sigma=0.04, gap=0.04, seed=4000 + s)),
        ("LowVarGaussianTinyGap(K=10)", 10, 20000, lambda s: LowVarGaussianTinyGapEnv(10, 20000, sigma=0.04, gap=0.04, seed=4000 + s)),
        ("MultiSwitchLadder(K=4)", 4, 15000, lambda s: MultiSwitchLadderEnv(4, 15000, seed=2000 + s)),
        ("MultiSwitchLadder(K=8)", 8, 15000, lambda s: MultiSwitchLadderEnv(8, 15000, seed=2000 + s)),
        ("StationaryLowVarBernoulli(K=5)", 5, 20000, lambda s: StationaryLowVarBernoulliEnv(5, 20000, seed=3000 + s)),
    ]
    for label, K, T, make_env in bench_specs:
        n_trials = 20
        r41, r51 = [], []
        for s in range(n_trials):
            r41.append(run_pm_eb_moss_v41(make_env(s), K, T)["regret"])
            r51.append(run_bm_moss_v51(make_env(s), K, T)["regret"])
        results["benchmarks"].append({
            "env": label,
            "v41": summarize(r41),
            "v51": summarize(r51),
        })

    # ------------------------------------------------------------------
    # Ablation on LongDecep(m=25): betting & verify-reset contributions
    # ------------------------------------------------------------------
    K, T, n_trials = 8, 20000, 20
    ab_configs = [
        ("v51_full", True, True),
        ("v51_no_verify", True, False),
        ("v51_no_betting", False, True),
    ]
    for name, ub, uv in ab_configs:
        vals = [
            run_bm_moss_v51(
                DeceptiveVarianceBudgetEnv(K, T, float("inf"), m_decep=25, seed=7000 + s),
                K,
                T,
                use_betting=ub,
                use_verify_reset=uv,
            )["regret"]
            for s in range(n_trials)
        ]
        results["ablation_long_decep"][name] = summarize(vals)

    results["elapsed_sec"] = round(time.perf_counter() - t0, 2)
    with open("results.json", "w") as f:
        json.dump(results, f, indent=2)
    print(json.dumps(results, indent=2))


if __name__ == "__main__":
    main()
