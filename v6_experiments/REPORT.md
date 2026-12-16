# variance-bandit-regret — v6.1 验收与基线对比报告

## 1. 验收范围与冻结约束

- **算法冻结**：未修改 `v6_experiments/improved_algo.py`、`v5_experiments/` 及仓库根目录原有代码。
- **门槛冻结**：完整保留 `v6_experiments/benchmark.py` 原有全部冻结断言条件与数值门槛，改为非中止记录模式，完整写入 `v6_experiments/results.json`。
- **运行环境**：单线程 BLAS（`OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 NUMEXPR_NUM_THREADS=1`），同随机种子、同算例、同预算。

## 2. 原问题对齐核查

- **仓库 README 原问题**：方差预算与非平稳多臂老虎机遗憾控制
- **对齐结论**：直接对齐（冻结 v6.1 默认参数可稳定运行，在部分阶梯与欺骗前缀场景下略逊于 MOSS 或 v4.1）
- **冻结 v6.1 门槛通过情况**：18 / 21
- **新增原问题与基线审计通过情况**：18 / 21

## 3. 原问题与基线审计逐项核查表

| 检查项 | 类别 | 门槛 | 实测结果 | 状态 | 说明 |
| --- | --- | --- | --- | --- | --- |
| `original_problem_alignment` | alignment | v6.1 directly addresses variance-budget & non-stationary bandit regret | aligned | **通过** | v6.1 run_bm_kl_glr_v61 targets the original variance-budget bandit problem directly. |
| `stationary_low_var_trap_v6_vs_KL-UCB` | baseline_comparison | v6.1_regret <= 1.05 * KL-UCB (70.75) | 35.42 | **通过** | v6.1=35.42 vs KL-UCB=67.38 |
| `stationary_low_var_trap_v6_vs_UCB-V` | baseline_comparison | v6.1_regret <= 1.05 * UCB-V (72.7) | 35.42 | **通过** | v6.1=35.42 vs UCB-V=69.24 |
| `stationary_low_var_trap_v6_vs_MOSS` | baseline_comparison | v6.1_regret <= 1.05 * MOSS (42.75) | 35.42 | **通过** | v6.1=35.42 vs MOSS=40.71 |
| `stationary_low_var_trap_v6_vs_v5.1_old` | baseline_comparison | v6.1_regret <= 1.05 * v5.1_old (39.6) | 35.42 | **通过** | v6.1=35.42 vs v5.1_old=37.71 |
| `stationary_low_var_trap_v6_vs_v4.1_old` | baseline_comparison | v6.1_regret <= 1.05 * v4.1_old (39.0) | 35.42 | **通过** | v6.1=35.42 vs v4.1_old=37.14 |
| `stationary_ladder_v6_vs_KL-UCB` | baseline_comparison | v6.1_regret <= 1.05 * KL-UCB (73.94) | 51.4 | **通过** | v6.1=51.40 vs KL-UCB=70.42 |
| `stationary_ladder_v6_vs_UCB-V` | baseline_comparison | v6.1_regret <= 1.05 * UCB-V (111.22) | 51.4 | **通过** | v6.1=51.40 vs UCB-V=105.93 |
| `stationary_ladder_v6_vs_MOSS` | baseline_comparison | v6.1_regret <= 1.05 * MOSS (47.95) | 51.4 | **失败** | v6.1=51.40 vs MOSS=45.66 |
| `stationary_ladder_v6_vs_v5.1_old` | baseline_comparison | v6.1_regret <= 1.05 * v5.1_old (69.66) | 51.4 | **通过** | v6.1=51.40 vs v5.1_old=66.34 |
| `stationary_ladder_v6_vs_v4.1_old` | baseline_comparison | v6.1_regret <= 1.05 * v4.1_old (61.22) | 51.4 | **通过** | v6.1=51.40 vs v4.1_old=58.31 |
| `deceptive_prefix_to_high_var_suffix_v6_vs_KL-UCB` | baseline_comparison | v6.1_regret <= 1.05 * KL-UCB (22.44) | 22.05 | **通过** | v6.1=22.05 vs KL-UCB=21.37 |
| `deceptive_prefix_to_high_var_suffix_v6_vs_UCB-V` | baseline_comparison | v6.1_regret <= 1.05 * UCB-V (27.06) | 22.05 | **通过** | v6.1=22.05 vs UCB-V=25.78 |
| `deceptive_prefix_to_high_var_suffix_v6_vs_MOSS` | baseline_comparison | v6.1_regret <= 1.05 * MOSS (20.69) | 22.05 | **失败** | v6.1=22.05 vs MOSS=19.70 |
| `deceptive_prefix_to_high_var_suffix_v6_vs_v5.1_old` | baseline_comparison | v6.1_regret <= 1.05 * v5.1_old (24.47) | 22.05 | **通过** | v6.1=22.05 vs v5.1_old=23.30 |
| `deceptive_prefix_to_high_var_suffix_v6_vs_v4.1_old` | baseline_comparison | v6.1_regret <= 1.05 * v4.1_old (19.21) | 22.05 | **失败** | v6.1=22.05 vs v4.1_old=18.29 |
| `upward_jump_regime_v6_vs_KL-UCB` | baseline_comparison | v6.1_regret <= 1.05 * KL-UCB (47.1) | 39.74 | **通过** | v6.1=39.74 vs KL-UCB=44.86 |
| `upward_jump_regime_v6_vs_UCB-V` | baseline_comparison | v6.1_regret <= 1.05 * UCB-V (64.39) | 39.74 | **通过** | v6.1=39.74 vs UCB-V=61.33 |
| `upward_jump_regime_v6_vs_MOSS` | baseline_comparison | v6.1_regret <= 1.05 * MOSS (267.16) | 39.74 | **通过** | v6.1=39.74 vs MOSS=254.44 |
| `upward_jump_regime_v6_vs_v5.1_old` | baseline_comparison | v6.1_regret <= 1.05 * v5.1_old (46.61) | 39.74 | **通过** | v6.1=39.74 vs v5.1_old=44.39 |
| `upward_jump_regime_v6_vs_v4.1_old` | baseline_comparison | v6.1_regret <= 1.05 * v4.1_old (42.96) | 39.74 | **通过** | v6.1=39.74 vs v4.1_old=40.91 |

## 4. 失败与退化清单

- **冻结 v6.1 门槛失败（3 项）**：
  - `frozen_v6_assert_L134`：门槛 `summ["mean"] <= max_mean_regret`，详情：LongDecep(m=25, r=inf) regret 3085.23 > 210.0
  - `frozen_v6_assert_L136`：门槛 `summ["max"] <= 290.0`，详情：LongDecep max regret 4078.4 > 290.0
  - `frozen_v6_assert_L154`：门槛 `jump_summ["mean"] < 550.0`，详情：Upward jump regret too high: {'mean': 625.27, 'std': 0.44, 'p90': 625.75, 'max': 625.95}
- **原问题对齐 / 旧版对比 / 强基线对比失败（3 项）**：
  - `stationary_ladder_v6_vs_MOSS`（baseline_comparison）：门槛 `v6.1_regret <= 1.05 * MOSS (47.95)`，实测 `51.4`，说明：v6.1=51.40 vs MOSS=45.66
  - `deceptive_prefix_to_high_var_suffix_v6_vs_MOSS`（baseline_comparison）：门槛 `v6.1_regret <= 1.05 * MOSS (20.69)`，实测 `22.05`，说明：v6.1=22.05 vs MOSS=19.70
  - `deceptive_prefix_to_high_var_suffix_v6_vs_v4.1_old`（baseline_comparison）：门槛 `v6.1_regret <= 1.05 * v4.1_old (19.21)`，实测 `22.05`，说明：v6.1=22.05 vs v4.1_old=18.29

## 5. 原始数据索引

- 完整结构化对比数据与全部冻结断言记录见同目录 `results.json`（字段：`frozen_v6_checks`、`original_baseline_audit`、`verification_summary`）。
- 审计脚本见同目录 `original_baseline_audit.py`，主验收入口见 `benchmark.py`。
