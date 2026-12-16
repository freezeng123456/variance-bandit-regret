"""
11_variance-bandit-regret (v4.1) reproducible benchmark & red-team suite.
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
    StationaryLowVarBernoulliEnv,
    run_aeb_moss_v3,
    run_flawed_v4_draft_bhat,
    run_moss,
    run_pm_eb_moss_v41,
    run_ucbv,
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
        "red_team_const_decep": {},
        "red_team_v3_suite": [],
        "deceptive": [],
        "lowvar_tiny_gap": [],
        "multi_switch": [],
        "stationary_bernoulli": [],
    }

    # ------------------------------------------------------------------
    # Red-Team 1: Constant deceptive prefix (m=25) -> exposes b_hat bug
    # ------------------------------------------------------------------
    K, T, n_trials = 5, 20000, 20
    reg_cd = {k: [] for k in ["flawed_v4_bhat", "moss", "ucbv", "aeb_moss_v3", "pm_eb_moss_v41"]}
    resets_v41_cd = []
    for s in range(n_trials):
        for name, fn in [
            ("flawed_v4_bhat", lambda e: run_flawed_v4_draft_bhat(e, K, T)),
            ("moss", lambda e: run_moss(e, K, T)),
            ("ucbv", lambda e: run_ucbv(e, K, T)),
            ("aeb_moss_v3", lambda e: run_aeb_moss_v3(e, K, T)),
            ("pm_eb_moss_v41", lambda e: run_pm_eb_moss_v41(e, K, T)),
        ]:
            out = fn(ConstantDeceptivePrefixEnv(K=K, T=T, m_decep=25, seed=8000 + s))
            reg_cd[name].append(out["regret"])
            if name == "pm_eb_moss_v41":
                resets_v41_cd.append(out["resets"])

    assert sum(reg_cd["flawed_v4_bhat"]) / n_trials > 4000.0, "Flawed b_hat should lock in"
    assert sum(reg_cd["pm_eb_moss_v41"]) / n_trials < 300.0, "v4.1 must escape constant deception"
    results["red_team_const_decep"] = {
        "env": "ConstantDeceptivePrefix(m=25, 0.40->0.80 vs 0.50+-0.02)",
        "K": K,
        "T": T,
        "flawed_v4_bhat": summarize(reg_cd["flawed_v4_bhat"]),
        "moss": summarize(reg_cd["moss"]),
        "ucbv": summarize(reg_cd["ucbv"]),
        "aeb_moss_v3": summarize(reg_cd["aeb_moss_v3"]),
        "pm_eb_moss_v41": summarize(reg_cd["pm_eb_moss_v41"]),
        "v41_avg_resets": round(sum(resets_v41_cd) / n_trials, 3),
    }

    # ------------------------------------------------------------------
    # Red-Team 2 & 3: HighVarBern, BimodalTrap, LongDecep(m=25, r=inf)
    # ------------------------------------------------------------------
    red_specs = [
        ("HighVarBern(0.55 vs 0.50)", lambda s: HighVarBernoulliEnv(8, 20000, seed=5000 + s)),
        ("BimodalTrap(0.35 vs 0.28)", lambda s: BimodalTrapEnv(8, 20000, seed=6000 + s)),
        ("LongDecep(m=25, r=inf)", lambda s: DeceptiveVarianceBudgetEnv(8, 20000, float("inf"), m_decep=25, seed=7000 + s)),
    ]
    for label, make_env in red_specs:
        K, T, n_trials = 8, 20000, 20
        reg = {k: [] for k in ["moss", "ucbv", "aeb_moss_v3", "pm_eb_moss_v41"]}
        resets_v3, resets_v41 = [], []
        for s in range(n_trials):
            for name, fn in [
                ("moss", lambda e: run_moss(e, K, T)),
                ("ucbv", lambda e: run_ucbv(e, K, T)),
                ("aeb_moss_v3", lambda e: run_aeb_moss_v3(e, K, T)),
                ("pm_eb_moss_v41", lambda e: run_pm_eb_moss_v41(e, K, T)),
            ]:
                out = fn(make_env(s))
                reg[name].append(out["regret"])
                if name == "aeb_moss_v3":
                    resets_v3.append(out["resets"])
                elif name == "pm_eb_moss_v41":
                    resets_v41.append(out["resets"])
        if "LongDecep" in label:
            assert sum(reg["pm_eb_moss_v41"]) / n_trials < 300.0, f"LongDecep failed: {summarize(reg['pm_eb_moss_v41'])}"
        else:
            assert sum(resets_v41) == 0, f"False reset on {label}: {sum(resets_v41)}"
        results["red_team_v3_suite"].append({
            "env": label,
            "moss": summarize(reg["moss"]),
            "ucbv": summarize(reg["ucbv"]),
            "aeb_moss_v3": summarize(reg["aeb_moss_v3"]),
            "pm_eb_moss_v41": summarize(reg["pm_eb_moss_v41"]),
            "v3_avg_resets": round(sum(resets_v3) / n_trials, 3),
            "v41_avg_resets": round(sum(resets_v41) / n_trials, 3),
        })

    # ------------------------------------------------------------------
    # DeceptiveVarianceBudgetEnv (K=5, T=20000, n_trials=20)
    # ------------------------------------------------------------------
    for m_decep, r in [(3, 1.0), (6, float("inf")), (10, float("inf"))]:
        K, T, n_trials = 5, 20000, 20
        reg = {k: [] for k in ["moss", "ucbv", "aeb_moss_v3", "pm_eb_moss_v41"]}
        for s in range(n_trials):
            for name, fn in [
                ("moss", lambda e: run_moss(e, K, T)),
                ("ucbv", lambda e: run_ucbv(e, K, T)),
                ("aeb_moss_v3", lambda e: run_aeb_moss_v3(e, K, T)),
                ("pm_eb_moss_v41", lambda e: run_pm_eb_moss_v41(e, K, T)),
            ]:
                out = fn(DeceptiveVarianceBudgetEnv(K, T, r, m_decep=m_decep, Q=2.0, seed=1000 + s))
                reg[name].append(out["regret"])
        assert sum(reg["pm_eb_moss_v41"]) < sum(reg["aeb_moss_v3"]), "v4.1 should beat v3 on deceptive"
        results["deceptive"].append({
            "m_decep": m_decep,
            "r": "inf" if math.isinf(r) else r,
            "moss": summarize(reg["moss"]),
            "ucbv": summarize(reg["ucbv"]),
            "aeb_moss_v3": summarize(reg["aeb_moss_v3"]),
            "pm_eb_moss_v41": summarize(reg["pm_eb_moss_v41"]),
        })

    # ------------------------------------------------------------------
    # LowVarGaussianTinyGapEnv (sigma=0.04, gap=0.04, K in {5, 10})
    # ------------------------------------------------------------------
    for K in [5, 10]:
        T, n_trials = 20000, 20
        reg = {k: [] for k in ["moss", "ucbv", "aeb_moss_v3", "pm_eb_moss_v41"]}
        for s in range(n_trials):
            for name, fn in [
                ("moss", lambda e: run_moss(e, K, T)),
                ("ucbv", lambda e: run_ucbv(e, K, T)),
                ("aeb_moss_v3", lambda e: run_aeb_moss_v3(e, K, T)),
                ("pm_eb_moss_v41", lambda e: run_pm_eb_moss_v41(e, K, T)),
            ]:
                out = fn(LowVarGaussianTinyGapEnv(K, T, sigma=0.04, gap=0.04, seed=4000 + s))
                reg[name].append(out["regret"])
        assert sum(reg["pm_eb_moss_v41"]) < sum(reg["aeb_moss_v3"]), "v4.1 should beat v3 on TinyGap"
        results["lowvar_tiny_gap"].append({
            "K": K,
            "moss": summarize(reg["moss"]),
            "ucbv": summarize(reg["ucbv"]),
            "aeb_moss_v3": summarize(reg["aeb_moss_v3"]),
            "pm_eb_moss_v41": summarize(reg["pm_eb_moss_v41"]),
        })

    # ------------------------------------------------------------------
    # MultiSwitchLadderEnv (K in {4, 8}, T=15000) & StationaryLowVarBern
    # ------------------------------------------------------------------
    for K in [4, 8]:
        T, n_trials = 15000, 20
        reg = {k: [] for k in ["moss", "ucbv", "aeb_moss_v3", "pm_eb_moss_v41"]}
        for s in range(n_trials):
            for name, fn in [
                ("moss", lambda e: run_moss(e, K, T)),
                ("ucbv", lambda e: run_ucbv(e, K, T)),
                ("aeb_moss_v3", lambda e: run_aeb_moss_v3(e, K, T)),
                ("pm_eb_moss_v41", lambda e: run_pm_eb_moss_v41(e, K, T)),
            ]:
                out = fn(MultiSwitchLadderEnv(K, T, seed=2000 + s))
                reg[name].append(out["regret"])
        results["multi_switch"].append({
            "K": K,
            "moss": summarize(reg["moss"]),
            "ucbv": summarize(reg["ucbv"]),
            "aeb_moss_v3": summarize(reg["aeb_moss_v3"]),
            "pm_eb_moss_v41": summarize(reg["pm_eb_moss_v41"]),
        })

    K, T, n_trials = 5, 20000, 20
    reg = {k: [] for k in ["moss", "ucbv", "aeb_moss_v3", "pm_eb_moss_v41"]}
    for s in range(n_trials):
        for name, fn in [
            ("moss", lambda e: run_moss(e, K, T)),
            ("ucbv", lambda e: run_ucbv(e, K, T)),
            ("aeb_moss_v3", lambda e: run_aeb_moss_v3(e, K, T)),
            ("pm_eb_moss_v41", lambda e: run_pm_eb_moss_v41(e, K, T)),
        ]:
            out = fn(StationaryLowVarBernoulliEnv(K, T, seed=3000 + s))
            reg[name].append(out["regret"])
    results["stationary_bernoulli"].append({
        "K": K,
        "moss": summarize(reg["moss"]),
        "ucbv": summarize(reg["ucbv"]),
        "aeb_moss_v3": summarize(reg["aeb_moss_v3"]),
        "pm_eb_moss_v41": summarize(reg["pm_eb_moss_v41"]),
    })

    results["elapsed_sec"] = round(time.perf_counter() - t0, 2)
    with open("results.json", "w") as f:
        json.dump(results, f, indent=2)
    print(json.dumps(results, indent=2))


if __name__ == "__main__":
    main()
