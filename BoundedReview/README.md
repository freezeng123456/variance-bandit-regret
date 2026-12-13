# A tournament with no separate calibration batch

The [short research question](BRIEF.md) grew out of sequential selection on [Kim, Sanz-Alonso and Yang's candidate clouds](https://arxiv.org/pdf/2210.10962#page=22). The bounded, time-varying observation law here is a new model choice. Its finite-arm benchmark is [Zhang's Theorem 4.1 at zero mean variation](https://arxiv.org/pdf/2610.26116#page=7). A [targeted source check](SOURCES.md) found no prior match for the proposed crossover. These are research drafts. They have not been peer reviewed.

## Follow-up questions

* [Comparing two research workflows on unknown moment order](order/README.md) led to a [two-schedule algorithm](order/order_refine.md) with [bounded error](order/gate_check.md). The [continuum case](order/continuum_test.md) separates fixed lists from simultaneous guarantees.
* For a changing law on Matérn candidates, see the [expected-cap analysis](cloud_expected/README.md), [diameter-sensitive policy](cloud_expected/WIDTH.md) and [spatial lower bound](cloud_expected/LOWER.md).

* [The moment transition](MOMENTS.md) asks how rare histories affect the cost of repeated inspection. The [independent reconstruction](reconstruction/README.md) checks the proposed leading constant. For an expected cap see the [probability-bucket policy](BUCKET.md), [lower bound](BUCKET_LOWER.md) and [audit](BUCKET_AUDIT.md).
* The [third paired study](practical/README.md) compared kernel policies on 96 fresh synthetic objectives. Both beat MOSS and both missed their common memory test.
* Earlier extensions treat [fixed reference targets](REACTIVE_PROFILE.md), [average budgets](EXPECTED_PROFILE.md) and the [transition between them](TRANSITION_PROFILE.md).

* [Fixed candidate sets with jointly constrained means](STRUCTURED.md) give a discounted scheduling problem. [Kernel examples](KERNEL.md) and the [independent check](STRUCTURED_AUDIT.md) show where the optimal rate differs from either static estimate. The more precise [pointwise analysis](PROFILE.md) leads to a [single policy across targets](SIMULTANEOUS.md).
* [A second blinded trial](transfer/README.md) addresses optimal allocations with unknown noise. Both workflows reached a matching result. The comparable budgets covered visible work only.
* For growing Matérn clouds, see the [lower bound](CLOUD_LOWER.md), [upper bound](CLOUD_UPPER.md), [unknown-budget policy](CLOUD_ADAPT.md) and [review](CLOUD_ADAPT_AUDIT.md). For the effects of sparse variance, see the [policy](SPARSE.md) and [independent check](SPARSE_AUDIT.md).

## What survived

For fixed means, independent time vectors in \([0,1]^K\), and known \(Q\le T/4\) bounding the sum of the largest per-round variances, the [lower proof](../BanditLab/bounded/LOWER.md), [original tournament](../BanditLab/bounded/TOURNAMENT.md) and [independent falsification attempt](SKEPTIC.md) support expected minimax regret of order
\[
 \min\left\{T,\sqrt{KQ}+K(1+d)\right\},\qquad
 d=\left[\log\frac{1+\log_+(T/K)}{1+\log_+(K/Q)}\right]_+.
\]
Take d zero when Q vanishes. At \(Q=K\) and growing \(T/K\) the repeated-test cost is order \(K\log\log(T/K)\). At \(Q\le K^2/T\) with \(T\ge K\), it vanishes beyond the basic K charge. The lower construction can disclose the full variance profile. Exogenous variation matters. The result allows dependence among simultaneously unobserved coordinates. It makes no assertion about changing laws after seeing the learner's current action.

The skeptical check fixes fresh priorities and bounds moments multiplied by the indicator that a label is present. It integrates over past elimination before applying the rank comparison. Direct conditioning on final survival would be unsafe. The key lower test uses skip events simulated from a prefix, so only earlier pulls of a hidden arm can supply the information needed to skip the next block.

## Strongest submitted policy

[Larch's proof](larch.md) and [59-line policy](larch.py) replace a separate calibration pass with occasional forced minimum sample sizes. On ordinary epochs a zero rounded size reuses stored data. Random ranks cap the priority quantiles. A contraction of excess errors permits just three groups per estimate for at most 32 arms, or seven for larger races. The code commits after first visits in a very low-budget regime, uses MOSS for high budgets and races in between. Its theoretical prefactor can be very large. The [independent assessment](ASSESSMENT.md) found the sharp rate argument valid for the submitted rules.

The [other submission](hazel.md) fails a decisive counterexample. Put the only random observation of the best arm at its deterministic first visit. With positive probability the screen discards that arm for a long horizon before the first refresh. Expected loss can be linear at \(Q=1/4\). The [counterexample and a possible repair](ASSESSMENT.md) are recorded without changing the [frozen implementation](hazel.py).

A separate [five-group argument](FIVE.md) uses an increasing estimate of how far behind an arm is. A poor arm can stay expensive only through repeated overestimates. The [second audit](FIVE_AUDIT.md) gives a tighter summation argument. Startup alone costs 320 tournament slots when K is 16. This mechanism was outside the two-submission experiment.

## Results under the frozen rules

Two new authors saw the [same problem](records/challenge.md). Review roles were [committed in advance](records/roles.sha256) and [revealed after blind assessment](records/roles.json). An independent benchmark author constructed the [panels](records/unseen.md). The [assessment lock](records/assessment.md) specifies the success criteria. The primary mathematical assessment uses separate correctness and consequence scores. The latter measures advances over the supplied reference. The numerical criterion requires lower regret than MOSS with a paired upper endpoint below zero in **both** panels.

| Method | Correctness / 4 | Consequence / 3 | First mean | Stress mean | CPU µs per round first / stress |
|---|---:|---:|---:|---:|---:|
| Larch, independent review | 4 | 3 | .03199 | .02599 | 3.20 / 2.89 |
| Hazel, self-review | 0 | 2 | .05481 | .03554 | .93 / 1.06 |
| MOSS | — | — | .03711 | .03000 | 2.43 / 2.53 |
| Greedy | — | — | .02497 | .01378 | 1.65 / 1.75 |

Loss is cumulative mean gap divided by horizon. Each panel has 72 objectives with four paired draws each. Larch minus MOSS was −.00513 [−.00694, −.00331] and −.00401 [−.00534, −.00276]. Larch won, tied and lost on 46/4/22 and 50/5/17 objective averages. Greedy had the lowest mean on both panels. The intervals reflect the chosen mixtures of families only. [Independent replay](VERIFIED.md) reproduced all 3,890,784 actions and scores. The critical limitation is coverage. Just **three objectives** reached priority elimination, and none of those completed a later reset. Most observed improvement came from the small-arm rule. The earlier [MOSS reversal](../BanditLab/bounded/stress.md) still cautions against transferring an asymptotic conclusion to reduced implementations.

The allowed total authored budgets were identical, up to 2,250 words and 96 nonblank code lines including review. Larch's [initial draft](records/larch_draft.md) used 1,360 words and 57 lines. Its critic added or replaced 178 words and four lines. Hazel's [draft](records/hazel_draft.md) used 1,079 words and 58 lines, with 415 words and one line added or replaced. Final sizes were 1,495 and 1,436 words, each with 59 lines. Larch already contained the main mechanism in its original submission. Review improved proof details and substituted partial selection for sorting. It removed unused priorities, which also changes the random stream. From the shared dispatch reference at 19:26:04 Shanghai time to final file timestamps, elapsed times were 9 min 31 s for Larch and 7 min 34 s for Hazel. These include coordination delays. Hidden reasoning compute was not controlled. The experiment compares two completed proposals and cannot identify a workflow effect.

The [means and tails](results/summary.csv), [paired contrasts](results/pairs.csv), [family results](results/family.csv) and compressed action arrays are on disk. In this directory run `python -B verify.py` with NumPy 2.3.5 for the independent replay. The original run used Python 3.12.16 on arm64 with single-threaded linear algebra. Reproduction of the initial benchmark uses `python bench.py` and `python analyze.py` in a copy to preserve original timing records.

