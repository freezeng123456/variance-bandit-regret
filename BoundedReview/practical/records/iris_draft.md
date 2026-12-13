# Weighting observations by noise at similar play probabilities

For positive Q, initialize a kernel regression fit at mean 0.5 with covariance
\(C_0=.25\mathbf1\mathbf1^\top+.032G+.008I\).
The common offset lets one sample inform the baseline. The diagonal term permits some local departures from smoothness. Neither the scale nor the amount of smoothing is a model assumption.

With zero-based time t, use the clipped fitted mean \(a_i\) minus
\(\sqrt{.9 C_{ii}\log(1+(T-t)/(K(1+n_i)))}\)
as the score. This rewards uncertainty while the remaining horizon could justify more sampling. Apply the reference projection once to these scores. Its square-root coefficient is proportional to estimated noise standard deviation divided by \(\sqrt{1+t}\), with a small decaying barrier. The resulting probabilities directly determine dyadic cells. There is no second projection or cutoff.

Estimate a baseline noise variance by pooling within-site sums of squared deviations with eight prior degrees of freedom at \(r=\max(10^{-6},Q/T)\). Shrink each site's sample variance toward this baseline with four degrees of freedom. Clamp both estimates to \([.15r,.25]\). These are heuristic scales. A budget in expectation gives no local guarantee.

For a site with scale v and most recent matching loss h, set the **next observation's** variance parameter to
\[
w=v\bigl(.75+.4\min\{6,(h-a_i)^2/v\}\bigr).
\]
Use \(w=v\) if empty. Decide w before observing the current loss. Update the fit by the rank-one Gaussian conditioning formula at the selected site using w. Equivalently the center minimizes the squared distance to its initial value in the inverse initial covariance metric plus the sum of squared observation errors divided by their respective w. This follows from the rank-one inverse identity for each precision increment \(e_i e_i^\top/w\). Hence observations that agree with history in a particular regime can earn subsequent observations there more weight. The fit takes quadratic time and space per round or less, including initialization.

## Why matching can matter

Suppose noise often increases after repeated exploitation. An unusually high loss there can demote a good site. If its next rare observation is precise, carrying the surprise across regimes can downweight exactly the evidence needed for recovery. Conversely, the pooled rule is sensible if noise persists across changes in sampling probability. Neither persistence pattern is required.

A distribution-free fact in real arithmetic controls one source of excessive downweighting. Fix i and write H for a populated cell. Then
\[
\mathbb E\sum_t 1_H(h-\mu_i)^2\le 2Q.
\]
Indeed the initial covariance diagonal bounds every later diagonal by .29. Score spread is below 2.54. The projection multiplier after subtracting the minimum is at most \(.09\sqrt{128}+.00002(128)<1.03\). Thus each probability exceeds \((.00002/16384)/(2.54+1.03)>2^{-32}\) by the barrier term alone. No populated bin is truncated. Insert the played indicator divided by current probability inside the expectation, then pair each repeat with its unique preceding same-cell play. The previous probability is at most twice the current one. Dropping the future-repeat condition leaves twice the expected sum of played noise squares for i divided by their play probabilities, at most \(2Q\). Consequently
\[
\mathbb E\sum_t(w-v)_+\le 1.6Q+.8\mathbb E\sum_t 1_H(a_i-\mu_i)^2
\]
for that site by the squared triangle inequality. This leaves prediction error uncontrolled.

In contrast, for a general sampling schedule, play i surely once under a fair binary loss and subsequently with probability \(1/T\) under constant loss .5. Keep all other losses deterministic. With \(Q=.25\), the pooled squared exposure is at least \((T-1)(1-1/T)^{T-2}/4\) in expectation, counting only times before the next play. This example concerns exposure, without comparing policy regret.

## Scope

This replaces cumulative optimistic FTRL, residual clipping, importance weighting, and the reference tuning with regression, a count-based bonus, and predictable precision weights. Raw losses enter the fit directly. No pilot, restart, or rescaling is used. For zero Q the reference visit-once rule gives regret at most \(K-1\) almost surely. For positive Q I claim only the trivial horizon regret bound. The covariance has no warranted confidence interpretation. Sharp isolated minima, large early shocks and rapidly reversing noise regimes can mislead this policy.
