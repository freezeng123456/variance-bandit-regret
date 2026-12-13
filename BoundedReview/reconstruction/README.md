# How much variance control helps repeated search

**The proposed sharp equivalent survived reconstruction.** Two fresh researchers given only the problem recovered both the rate and the leading constant. The simplest resulting algorithm needs the order of the variance guarantee, the horizon and the number of sites. It needs no numerical variance cap. It compares a challenger with the incumbent using two consecutive observations and retains the evidence when the incumbent changes.

[Brief](BRIEF.md) · [Disagreements before synthesis](disagreement.md) · [Complete proof and policy](THEOREM.md) · [Audit of the combined argument](finalrate.md)

## Scope of the result

For fixed \(K\ge2\) and fixed \(Q>0\), only the chosen bounded reward is observed. Its law can respond to past actions and readings. All conditional means stay fixed. Each action uses fresh private randomization independent of the current reward vector given the public past. Let V sum the largest conditional coordinate variance at each time. The promise is \(\|V\|_r\le Q\). It holds under the actual policy for the upper bound. Every lower example satisfies it for all policies.

Let \(S=\log T/\log\log T\) and \(\lambda=1-1/r\). The worst expected cumulative gap of an optimal policy is asymptotic to
\[
 (K-1)\frac{\log(1+\lambda S)}{\log(1+\lambda)}.
\]
The continuous value at \(\lambda=0\) is \((K-1)S\). All logarithms are natural. The relative error tends to zero uniformly over supplied orders, including orders varying with T.

| Variance control | Leading regret divided by \(K-1\) |
|---|---|
| Expectation, \(r=1\) | \(S\) |
| \((r-1)S\to z<\infty\) | \(S\log(1+z)/z\), extended at zero |
| \(r\downarrow1,\ \lambda S\to\infty\) | \(\log(\lambda S)/\lambda\) |
| Fixed \(1<r<\infty\) | \(\log\log T/\log(2-1/r)\) |
| Almost surely, \(r=\infty\) | \(\log\log T/\log 2\) |

This is a leading equivalent. The explicit remainders in the [proof](THEOREM.md) are upper and lower error estimates. The next term is open. At the average endpoint the simple upper schedule incurs a relative spacing correction of order \(\log\log\log T/\log\log T\). Dropping that term would overstate its precision.

## What the independent proofs changed

| Question | Locked argument | Model-only reconstruction |
|---|---|---|
| Can one alternative test the entire horizon? | [Original lower](../MOMENT_LOWER.md) uses a separate law for each checkpoint and integrates over checkpoints. | Both authors used one law per arm. The sum of survival-weighted waiting times controls the logarithmic penalty. |
| How are nearly tied arms handled? | [Original upper](../MOMENTS.md) separates a pilot, diagnostics and ordinary play. | [First proof](first.md) keeps cumulative paired scores. [Second](second.md) recursively splits and checks groups of arms. |
| Can a wrong decision persist? | A rare incident is charged its conditional variance spend. | Both derivations charge the entire event before applying Hölder. Neither assumes the original cap conditional on that event. |
| Where could the proof fail? | Conditioning on hidden inspection marks needs an independent public kernel. | [Skeptic](countermodel.md) identified the hidden-bit problem. The paired policy can work entirely in the public filtration. |

The [paired audit](duel_review.md) controls stale scores using an entry count by rank, even when a switch inherits scores from earlier incumbents. The [recursive audit](split_review.md) includes abandoned and truncated tests in the second-moment account. The [public-policy audit](public_review.md) and [final check](finalrate.md) cover simplification and uniformity. The second author's earlier tournament lost the leading constant. The later recursive proof closed that gap before any exchange.

The first genuine model boundary is fresh randomization. A reward that reveals the next private draw can spoil comparisons even when it is independent of the action taken at the same instant. A [two-arm construction](public_review.md) gives a pathwise-cap failure of this implementation under such anticipation. It violates the prescribed conditional action probabilities. Within the stated model no first-order gap was found. A simpler sufficient hypothesis for the paired upper is that, given the public past and the selected action, the selected reward still has its fixed mean and its variance is bounded by the same predictable pre-action envelope. The lower examples already obey the stronger vector formulation.

## Comparison to primary work

* [Kim, Sanz-Alonso and Yang](https://arxiv.org/abs/2210.10962) study sequential optimization using a graph Gaussian process on a sampled manifold. This is the finite-site decision problem inspired by that search. It assumes neither a spatial prior nor a smoothness radius. The theorem here is for cumulative gap on the sites. It does not estimate a manifold discretization error.
* [Zhang, §§2 and 4, Theorem 4.1](https://arxiv.org/pdf/2610.26116#page=7) fixes reward laws in advance with independence over time. At zero mean variation and fixed K and Q the stated general bounds leave a constant to logarithmic range. In that independent submodel V is deterministic, so all orders coincide. Taking \(r=\infty\) in the new single-alternative proof, one may continue the same time-dependent two-point draws even after revelation. Their probabilities no longer depend on the transcript and the sum of their variances is bounded pathwise. Prefix likelihoods until revelation are unchanged. This recovers the almost-sure coefficient even under Zhang's independence assumption. The separation between moment orders requires history dependence.
* [Ito, Theorem 3, Eq. 6](https://proceedings.mlr.press/v134/ito21a/ito21a.pdf#page=4) gives a general comparator bound. With fixed centers the expected squared residual over selected arms is at most Q, giving order \(K\log T+\sqrt{KQ\log T}\). It does not distinguish supplied orders of the budget.
* [Zhao et al., Theorem 2.3](https://proceedings.mlr.press/v195/zhao23a/zhao23a.pdf#page=9) control high-probability linear-bandit regret with logarithmic factors suppressed. [He and Gu, §3](https://arxiv.org/pdf/2503.12020#page=5) consider adaptive contextual variance sequences with each realized variance disclosed before the round. Here the learner receives no per-round variance. The expected minimax coefficient distinguishes scales hidden by logarithmic factors.

This targeted comparison found no identical result. It does not establish priority or replace peer review.

## Practical and workflow evidence

The separate [96-objective trial](../practical/README.md) was frozen before its single data draw. Both kernel submissions beat MOSS on both panels. Both missed the memory criterion. Neither implements the new paired policy. Its exponential-in-K switch bound and asymptotic spacing give no practical ranking. Independently reproducing a theorem with two methods is evidence about the argument. These derivations do not measure the relative performance of agent designs under equal compute.
