# Do separate histories help kernel search?

**Neither submission passed the frozen test.** Both substantially improved on MOSS in each synthetic panel. Neither showed reliable gains over the same algorithm using the most recent reading at each site. This leaves no practical case from this experiment for the more complex memory.

[Question](challenge.md) · [Rules](records/lock.md) · [Generator](records/design.md) · [Assessment before testing](assessment.md) · [Verification](results/validate.log) · [Replay](results/replay.log)

## Outcome

Each panel has 48 synthetic objectives on irregular circular candidate sets. Four paired paths per objective use identical streams of action and noise uniforms. The mean and 90th percentile below are over objective averages of cumulative mean gap divided by horizon. Lower is better. Fixed laws are chosen in advance. Responsive laws depend on previous actions or readings. They can yield different observations under the same uniforms.

| Method | Fixed mean | Fixed p90 | Responsive mean | Responsive p90 | CPU µs/step, fixed / responsive |
|---|---:|---:|---:|---:|---:|
| MOSS | .06739 | .11138 | .06567 | .11330 | .28 / .34 |
| Greedy | .02841 | .08708 | .02865 | .06493 | .13 / .16 |
| Kernel confidence rule | .01749 | .05941 | .02473 | .07399 | .29 / .34 |
| Bucket | .07298 | .16465 | .08724 | .13533 | 4.31 / 6.15 |
| Bucket pooled | .07169 | .17391 | .08499 | .13293 | 4.23 / 6.09 |
| Cedar | .02354 | .06894 | .02053 | .03616 | 2.72 / 3.83 |
| Cedar pooled | .02244 | .05552 | .01813 | .03369 | 2.62 / 3.85 |
| Iris | .01891 | .07228 | .01867 | .03081 | 2.62 / 3.88 |
| Iris pooled | .02078 | .04583 | .01797 | .03069 | 2.66 / 3.84 |

The primary criterion requires all four upper endpoints for a submission to be negative. Entries are method minus control, with two-sided 95% intervals from 20,000 paired resamples within families. These describe this generator mix, without multiple-comparison adjustments.

| Method | Panel | Versus MOSS | Versus own pooled version | Actions changed by pooling |
|---|---|---|---|---:|
| Cedar | Fixed | −.04384 [−.05321, −.03549] | +.00110 [−.00158, +.00388] | 13.2% |
| Cedar | Responsive | −.04514 [−.05328, −.03727] | +.00239 [−.00011, +.00594] | 14.9% |
| Iris | Fixed | −.04848 [−.05861, −.03922] | −.00187 [−.00883, +.00360] | 14.2% |
| Iris | Responsive | −.04700 [−.05559, −.03855] | +.00070 [−.00062, +.00229] | 17.9% |

The kernel confidence rule had the lowest fixed mean at roughly one ninth the per-step cost of either submitted rule. Iris pooled had the lowest responsive mean. The responsive interval for Iris versus the kernel control includes zero. In the family that triggered noise after a site change, both separate-memory methods lost ground against their pooled counterparts. This family pattern is descriptive. The [full comparisons](results/contrasts.csv) retain wins, ties, losses, all controls and action differences. See also [means and costs](results/summary.csv), [families](results/families.csv) and [interventions](results/intervention.csv).

For the selected label, Cedar used an older cell with a different value from the latest record on 8,193 fixed and 2,962 responsive steps. Iris did so on 5,498 and 2,966 steps. Each denominator is 221,184 steps. A previously empty cell can also change the rule. The [post-run count](results/selected.csv) was reconstructed by [selected.py](selected.py) from stored actions, probabilities and observations. No chosen probability was close enough to a relevant power of two to make normalization ambiguous. The primary analysis counts queries over all sites. Differences in later actions include propagation through the fitted model.

## Two research designs

The [locked assignment](records/roles.json) gave [Cedar](cedar.md) an independent critic who revised the draft, and [Iris](iris.md) self-review. Both used the same question and inputs, one design stage and one revision. Each stage allowed six tool calls. The initial and final limits were 900 words and 100 nonblank implementation lines. The review allowance was 450 inserted or replaced words and 40 lines. The [cost check](records/cost.txt) uses a sequence comparison. Both final pairs were eligible. A fresh assessor saw anonymous outputs before any test data were drawn.

| Submission | Correctness /4 | Consequence /3 | Initial + review words | Initial + review lines | Final words / lines |
|---|---:|---:|---:|---:|---:|
| [Cedar code](cedar.hpp) | 4 | 2 | 672 + 259 | 72 + 7 | 869 / 74 |
| [Iris code](iris.hpp) | 4 | 2 | 637 + 212 | 72 + 5 | 818 / 75 |

Both authors used kernel regression with a predictable noise weight. Cedar proved a small-budget regret guarantee also valid with pooling. Iris bounded a one-step log-precision discrepancy along the realized history. Neither guarantee implies a gain from separate memory. Iris had lower sample means than Cedar on both panels, but this single pair cannot identify the effect of independent review. The same warning applies across the [first](../README.md) and [second](../transfer/README.md) questions with different outcomes and tasks.

The observed clock windows from common pre-dispatch checks to the last draft file were about 9m32s for Cedar and 9m04s for Iris. Corresponding revision windows were 2m41s and 1m30s. These include queuing and clock jumps. Equal visible budgets leave hidden inference compute and tool costs unmeasured. Measured process time in the table includes simulation and instrumentation. It is machine dependent.

## Scope and reproduction

The unscaled positive-budget [reference](../BUCKET.md) lost to MOSS on average, particularly under responsive noise. Pooling improved the reference on both panels even though its proof relies on preserving probability ranges. This is consistent with a worst-case theorem and the earlier [MOSS reversal](../../BanditLab/bounded/stress.md). These finite Matérn-based fields have no supplied common norm bound. They do not test an asymptotic coefficient or establish a best policy on actual manifolds.

The assessment and code were hashed before a single 128-bit seed was drawn. No adjustment or new panels followed. All 3,981,312 observations across 3,456 paths passed checks, including independent action reconstruction for MOSS, Greedy and Kernel. Replaying all nine methods reproduced every action, observation, probability and counter exactly. For local verification use Python 3.12 with NumPy 2.3.5 and clang++ with C++17 in this directory. The replay regenerates the inputs and checks the stored arrays in memory.

 ```sh
for manifest in records/*.sha256; do shasum -a 256 -c "$manifest" || exit 1; done
python run.py --replay
python validate.py --kernel
python selected.py
```

[Data generation and runner](run.py) · [C++ driver](engine.cpp) · [Analysis](analyze.py) · [Validator](validate.py) · Input arrays (archived path `results/data.npz`) · Trajectories (archived path `results/paths.npz`)
