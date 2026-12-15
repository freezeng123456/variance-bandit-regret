"""
11_variance-bandit-regret (v3.1) reproducible single-thread benchmark.
Compares Greedy, MOSS, UCB-V, exact v2 EB-PK-VPC, and AEB-MOSS-v3 across:
  1. DeceptiveVarianceBudgetEnv (m_decep in {3, 6, 10}, r in {1.0, 2.0, inf})
  2. MultiSwitchLadderEnv (K in {4, 8, 16})
  3. StationaryLowVarBernoulliEnv (r in {1.0, 2.0, inf})
  4. LowVarGaussianTinyGapEnv (sigma=0.04, gap=0.04, K in {5, 10})
  5. Red-Team Regression Suites (HighVarBernoulli, BimodalTrap, LongDecep m=25)
"""
import json
import math
import time
import numpy as np

from improved_algo import (
    DeceptiveVarianceBudgetEnv,
    MultiSwitchLadderEnv,
    StationaryLowVarBernoulliEnv,
    LowVarGaussianTinyGapEnv,
    HighVarBernoulliEnv,
    BimodalTrapEnv,
    run_greedy,
    run_moss,
    run_ucbv,
    run_eb_pk_vpc_v2,
    run_aeb_moss_v3,
)


def summarize(vals):
    arr = np.asarray(vals, dtype=float)
    return {
        "mean": round(float(np.mean(arr)), 2),
        "std": round(float(np.std(arr)), 2),
        "p90": round(float(np.percentile(arr, 90)), 2),
        "max": round(float(np.max(arr)), 2),
    }


def main():
    t0 = time.perf_counter()
    results = {
        "deceptive": [],
        "multi_switch": [],
        "stationary_bernoulli": [],
        "lowvar_tiny_gap": [],
        "red_team": [],
    }

    # 1. DeceptiveVarianceBudgetEnv (K=5, T=20000, n_trials=40)
    decep_configs = [
        (3, 1.0), (3, 2.0), (3, float("inf")),
        (6, 1.0), (6, float("inf")),
        (10, 1.0), (10, float("inf")),
    ]
    for m_decep, r in decep_configs:
        K, T, n_trials = 5, 20000, 40
        reg = {k: [] for k in ["greedy", "moss", "ucbv", "eb_pk_vpc_v2", "aeb_moss_v3"]}
        resets_v3 = []
        max_vr = 0.0
        for s in range(n_trials):
            for name, fn in [
                ("greedy", lambda e, s=s: run_greedy(e, K, T)),
                ("moss", lambda e, s=s: run_moss(e, K, T)),
                ("ucbv", lambda e, s=s: run_ucbv(e, K, T)),
                ("eb_pk_vpc_v2", lambda e, s=s: run_eb_pk_vpc_v2(e, K, T, r, seed=9000 + s)),
                ("aeb_moss_v3", lambda e, s=s: run_aeb_moss_v3(e, K, T)),
            ]:
                env = DeceptiveVarianceBudgetEnv(K, T, r, m_decep=m_decep, Q=2.0, seed=1000 + s)
                out = fn(env)
                reg[name].append(out["regret"])
                max_vr = max(max_vr, env.realized_vr_norm())
                if name == "aeb_moss_v3":
                    resets_v3.append(out["resets"])
        assert max_vr <= 2.0 + 1e-9, f"Variance budget violated: {max_vr}"
        assert np.mean(reg["greedy"]) > 3000.0, "Greedy failed to suffer linear regret"
        assert np.mean(reg["aeb_moss_v3"]) < np.mean(reg["ucbv"]), "v3 should beat UCB-V"
        results["deceptive"].append({
            "m_decep": m_decep,
            "r": "inf" if math.isinf(r) else r,
            "max_realized_vr": round(max_vr, 4),
            "greedy": summarize(reg["greedy"]),
            "moss": summarize(reg["moss"]),
            "ucbv": summarize(reg["ucbv"]),
            "eb_pk_vpc_v2": summarize(reg["eb_pk_vpc_v2"]),
            "aeb_moss_v3": summarize(reg["aeb_moss_v3"]),
            "v3_avg_resets": round(float(np.mean(resets_v3)), 2),
        })

    # 2. MultiSwitchLadderEnv (K in {4, 8, 16}, T=15000, n_trials=30)
    for K in [4, 8, 16]:
        T, n_trials = 15000, 30
        reg = {k: [] for k in ["moss", "ucbv", "eb_pk_vpc_v2", "aeb_moss_v3"]}
        sw_v2, sw_v3 = [], []
        for s in range(n_trials):
            for name, fn in [
                ("moss", lambda e, s=s: run_moss(e, K, T)),
                ("ucbv", lambda e, s=s: run_ucbv(e, K, T)),
                ("eb_pk_vpc_v2", lambda e, s=s: run_eb_pk_vpc_v2(e, K, T, float("inf"), seed=9100 + s)),
                ("aeb_moss_v3", lambda e, s=s: run_aeb_moss_v3(e, K, T)),
            ]:
                env = MultiSwitchLadderEnv(K, T, seed=2000 + s)
                out = fn(env)
                reg[name].append(out["regret"])
                if name == "eb_pk_vpc_v2":
                    sw_v2.append(out["switches"])
                elif name == "aeb_moss_v3":
                    sw_v3.append(out["switches"])
        assert np.mean(reg["aeb_moss_v3"]) < np.mean(reg["ucbv"]), "v3 should beat UCB-V"
        results["multi_switch"].append({
            "K": K,
            "moss": summarize(reg["moss"]),
            "ucbv": summarize(reg["ucbv"]),
            "eb_pk_vpc_v2": summarize(reg["eb_pk_vpc_v2"]),
            "aeb_moss_v3": summarize(reg["aeb_moss_v3"]),
            "v2_avg_sw": round(float(np.mean(sw_v2)), 2),
            "v3_avg_sw": round(float(np.mean(sw_v3)), 2),
        })

    # 3. StationaryLowVarBernoulliEnv (K=5, T=20000, n_trials=30)
    for r in [1.0, 2.0, float("inf")]:
        K, T, n_trials = 5, 20000, 30
        reg = {k: [] for k in ["moss", "ucbv", "eb_pk_vpc_v2", "aeb_moss_v3"]}
        for s in range(n_trials):
            for name, fn in [
                ("moss", lambda e, s=s: run_moss(e, K, T)),
                ("ucbv", lambda e, s=s: run_ucbv(e, K, T)),
                ("eb_pk_vpc_v2", lambda e, s=s: run_eb_pk_vpc_v2(e, K, T, r, seed=9200 + s)),
                ("aeb_moss_v3", lambda e, s=s: run_aeb_moss_v3(e, K, T)),
            ]:
                env = StationaryLowVarBernoulliEnv(K, T, r=r, seed=3000 + s)
                out = fn(env)
                reg[name].append(out["regret"])
        assert np.mean(reg["aeb_moss_v3"]) < np.mean(reg["ucbv"]), "v3 should beat UCB-V"
        results["stationary_bernoulli"].append({
            "r": "inf" if math.isinf(r) else r,
            "moss": summarize(reg["moss"]),
            "ucbv": summarize(reg["ucbv"]),
            "eb_pk_vpc_v2": summarize(reg["eb_pk_vpc_v2"]),
            "aeb_moss_v3": summarize(reg["aeb_moss_v3"]),
        })

    # 4. LowVarGaussianTinyGapEnv (sigma=0.04, gap=0.04, K in {5, 10}, T=20000, n_trials=30)
    for K in [5, 10]:
        T, n_trials = 20000, 30
        reg = {k: [] for k in ["moss", "ucbv", "eb_pk_vpc_v2", "aeb_moss_v3"]}
        for s in range(n_trials):
            for name, fn in [
                ("moss", lambda e, s=s: run_moss(e, K, T)),
                ("ucbv", lambda e, s=s: run_ucbv(e, K, T)),
                ("eb_pk_vpc_v2", lambda e, s=s: run_eb_pk_vpc_v2(e, K, T, float("inf"), seed=9300 + s)),
                ("aeb_moss_v3", lambda e, s=s: run_aeb_moss_v3(e, K, T)),
            ]:
                env = LowVarGaussianTinyGapEnv(K, T, sigma=0.04, gap=0.04, seed=4000 + s)
                out = fn(env)
                reg[name].append(out["regret"])
        assert np.mean(reg["aeb_moss_v3"]) < np.mean(reg["moss"]), "v3 should beat MOSS on TinyGap"
        assert np.mean(reg["aeb_moss_v3"]) < np.mean(reg["ucbv"]), "v3 should beat UCB-V on TinyGap"
        results["lowvar_tiny_gap"].append({
            "K": K,
            "sigma": 0.04,
            "gap": 0.04,
            "moss": summarize(reg["moss"]),
            "ucbv": summarize(reg["ucbv"]),
            "eb_pk_vpc_v2": summarize(reg["eb_pk_vpc_v2"]),
            "aeb_moss_v3": summarize(reg["aeb_moss_v3"]),
        })

    # 5. Red-Team Regression Suites (K=8, T=20000, n_trials=20)
    red_specs = [
        ("HighVarBern(0.55 vs 0.50)", lambda s: HighVarBernoulliEnv(8, 20000, seed=5000 + s)),
        ("BimodalTrap(0.35 vs 0.28)", lambda s: BimodalTrapEnv(8, 20000, seed=6000 + s)),
        ("LongDecep(m=25, r=inf)", lambda s: DeceptiveVarianceBudgetEnv(8, 20000, float("inf"), m_decep=25, seed=7000 + s)),
    ]
    for label, make_env in red_specs:
        K, T, n_trials = 8, 20000, 20
        reg = {k: [] for k in ["moss", "ucbv", "eb_pk_vpc_v2", "aeb_moss_v3"]}
        resets_v3 = []
        for s in range(n_trials):
            for name, fn in [
                ("moss", lambda e, s=s: run_moss(e, K, T)),
                ("ucbv", lambda e, s=s: run_ucbv(e, K, T)),
                ("eb_pk_vpc_v2", lambda e, s=s: run_eb_pk_vpc_v2(e, K, T, float("inf"), seed=9400 + s)),
                ("aeb_moss_v3", lambda e, s=s: run_aeb_moss_v3(e, K, T)),
            ]:
                out = fn(make_env(s))
                reg[name].append(out["regret"])
                if name == "aeb_moss_v3":
                    resets_v3.append(out["resets"])
        if "LongDecep" in label:
            assert np.mean(reg["aeb_moss_v3"]) < 300.0, f"LongDecep regression: {np.mean(reg['aeb_moss_v3'])}"
            assert np.mean(reg["aeb_moss_v3"]) < np.mean(reg["ucbv"]), "v3 should beat UCB-V on LongDecep"
        else:
            assert np.mean(resets_v3) < 0.05, f"False reset regression on {label}: {np.mean(resets_v3)}"
            assert np.mean(reg["aeb_moss_v3"]) < 1.25 * np.mean(reg["moss"]), f"Stationary overhead too high on {label}"
        results["red_team"].append({
            "env": label,
            "moss": summarize(reg["moss"]),
            "ucbv": summarize(reg["ucbv"]),
            "eb_pk_vpc_v2": summarize(reg["eb_pk_vpc_v2"]),
            "aeb_moss_v3": summarize(reg["aeb_moss_v3"]),
            "v3_avg_resets": round(float(np.mean(resets_v3)), 3),
        })

    results["elapsed_sec"] = round(time.perf_counter() - t0, 2)
    with open("results.json", "w") as f:
        json.dump(results, f, indent=2)
    print(json.dumps(results, indent=2))


if __name__ == "__main__":
    main()
