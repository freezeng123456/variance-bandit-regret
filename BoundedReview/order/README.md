# What if the learner is never told the variance promise?

**The cost is additive.** Fix \(K\ge2,\ Q>0,\ s>0\). Put \(H=\log T,\ B=\log H\). At each sufficiently large horizon a single policy must have worst expected cumulative gap at most \(\exp(H/(sB))\) whenever the sum V of maximum predictive variances has expectation at most Q. Its optimal worst regret on the smaller class \(V\le Q\) almost surely satisfies
\[
 \inf_{\pi:\ R_1(\pi)\le \exp(H/(sB))}R_\infty(\pi)
 =(K-1)\left[\frac{B-\log B-\log\log B}{\log2}+sB\right]
   +O_{K,Q,s}(1).
\]
The guarantee is asymptotic. A cap on the expectation can let a public-history law spend heavily on a rare history. Early observations needed for the almost-sure class limit how quickly a learner can become confident. Their information under the average promise is too small to remove the need for another \(sB\) observations per challenger to first order. At \(s=1/\log2\), the two separate leading requirements coincide, yet the joint leading cost is twice either one.

[Brief](BRIEF.md) · [Exact question](problem.md) · [Source theorem and model](../reconstruction/THEOREM.md) · [General result with several promises](FRONTIER.md) · [Two fixed orders](order_finite.md)

The bounded error comes from a [follow-up using two schedules](order_refine.md) after the scored trial. An [independent check](gate_check.md) also gives the pure almost-sure value \((K-1)(B-\log\log B)/\log 2+O_{K,Q}(1)\), including for independent time-varying reward laws. If both classes are restricted to laws fixed in advance with independent draws, V is deterministic and the extra adaptation cost disappears.

## When every moment order matters

For each finite r require worst regret at most \(\exp(\max\{B,H^{1/r}\})\), and minimize the worst regret under the almost-sure promise. [This family](continuum_test.md) forces leading cost \((K-1)B\log B\). Any fixed number of those requirements costs order B, even if the orders move with T. The [retained-level policy](TRANSFER.md) gives a higher precision estimate. The [independent challenge](profile_skeptic.md) proposes a further refinement, checked in the [continuum audit](continuum_audit.md).

The [finite list](FRONTIER.md) and [its lower audit](menu_lower.md) supply a general rule for selecting inspection times. The [extension to arbitrary families](ALL_ORDERS.md) distinguishes a finite subset useful for lower bounds from a stricter list that guarantees feasibility. The [compression audit](unbounded_review.md) shows that any number of constraints growing faster than \(\log B\) suffices for some actual subset to preserve the leading value. The example above shows that slower growth cannot do this uniformly. The [upper audit](menu_upper.md) examines tighter limits and states a remaining uncertainty interval for feasibility.

## Fourth matched study

The [frozen protocol](records/lock.md), [withheld checks](records/tests.md) and [anonymous assessment](assessment.md) are separate records. Each initial author saw only the question and reference. A secret [assignment](records/key.json) selected independent or self-review. The independent critic alone revised Aster. The author alone revised Birch. A fresh assessor saw the final versions, common material, rubric and checks. Neither author's result was disclosed to the other before freezing.

| Answer | Review | Correctness /4 | Consequence /3 | Checks /4 | Draft + review words | Final words | Tool calls |
|---|---|---:|---:|---:|---:|---:|---:|
| [Aster](aster.md) | Independent | 4 | 3 | 4 | 668 + 526 | 1,037 | 3 + 5 |
| [Birch](birch.md) | Self | 4 | 3 | 4 | 660 + 437 | 942 | 3 + 5 |

Both proofs identify the leading coefficient and the next term. Aster keeps the level after a switch, limits returns by restarting after a set number of switches, and sums shrinking score thresholds. Its remaining error is \(O(\log\log B)\). Birch uses asymmetric score thresholds and a concentration bound on false switches. Its remaining error is \(O(\log B/\log\log B)\). The tighter proved error here favors Aster for the mathematical result. The scores are tied. One matched question cannot identify a general review advantage.

The shared caps were 1,650 words initially, 550 words added or replaced on review, 1,800 words total and five tool calls per stage. [Counts](records/cost.txt) come from a [word comparison](records/cost.py). Observed upper windows from pre-dispatch checks to final file writes were 64 and 71 seconds for the initial Aster and Birch drafts, then 187 and 130 seconds for review. These windows include queue time and clock jumps. Hidden inference compute is unmeasured. The held-out tests are mathematical cases, not stochastic performance estimates. For the separate finite-horizon study see [the locked kernel trial](../practical/README.md).

## Interpretation and scope

The [general proof](FRONTIER.md) gives a rule for choosing when to compare a challenger again, with all possible promises supplied but the realized one unknown. It allows moment orders to vary with T. The strongest order is the target. Auxiliary allowances in that result must be at least \(\log T\). The fourth paired question lies inside this regime. Its two proof submissions supply greater precision for that special case.

The search problem is motivated by [Kim, Sanz-Alonso and Yang](https://arxiv.org/abs/2210.10962). Geometry and continuous optimization error are outside this finite-site model. [Zhang](https://arxiv.org/pdf/2610.26116#page=3) fixes reward laws before play. The separation here needs responsive laws. [Genalti et al.](https://proceedings.mlr.press/v247/genalti24a.html) study adaptation to unknown moments of heavy-tailed rewards. Here the readings are bounded and the unknown order applies to total predictive variance. [Zhu and Nowak](https://proceedings.mlr.press/v151/zhu22g.html) study the cost of adapting to linear dimension, while [Lattimore](https://arxiv.org/abs/1511.00048) trades guarantees across comparator actions. These are precedents for studying simultaneous guarantees. The search found no direct match and does not establish novelty.
