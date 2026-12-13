# Weighting observations by noise at similar play probabilities

For positive Q, initialize a kernel regression fit at mean 0.5 with covariance
\(C_0=.25\mathbf1\mathbf1^\top+.032G+.008I\).
The common offset lets one sample inform the baseline. The diagonal term permits some local departures from smoothness. Neither the scale nor the amount of smoothing is a model assumption.

With zero-based time t, use the fitted mean clipped to [0,1], denoted by \(a_i\), minus
\(\sqrt{.9 C_{ii}\log(1+(T-t)/(K(1+n_i)))}\)
as the score. This rewards uncertainty while the remaining horizon could justify more sampling. Apply the reference projection once to these scores. Its square-root coefficient is proportional to estimated noise standard deviation divided by \(\sqrt{1+t}\), with a small decaying barrier. Specifically \(\beta=.18\sqrt{\mathrm{baseline}/(1+t)}\) and \(c=10^{-5}/(1+t)\). Assign cell \(\lfloor-\log_2 p_i\rfloor\) directly from the sampling probabilities. There is no second projection or cutoff.

Estimate a baseline noise variance by pooling within-site sums of squared deviations with eight prior degrees of freedom at \(r=\max(10^{-6},Q/T)\). Shrink each site's sample variance toward this baseline with four degrees of freedom. Clamp both estimates to \([.15r,.25]\). For a site's first observation also floor its variance parameter at \(.1\sqrt r\). This hedges against a single early shock when the horizon-average noise scale is small. It can waste samples on quiet sites. These are heuristic scales. A budget in expectation gives no local guarantee.

For a site with scale v and most recent matching loss h, set the **next observation's** variance parameter to
\[
w=v\bigl(.75+.4\min\{6,(h-a_i)^2/v\}\bigr).
\]
Use \(w=v\) if empty. Decide w before observing the current loss. Update the fit by the rank-one Gaussian conditioning formula at the selected site using w. Equivalently the center minimizes the squared distance to its initial value in the inverse initial covariance metric plus the sum of squared observation errors divided by their respective w. This follows from the rank-one inverse identity for each precision increment \(e_i e_i^\top/w\). Hence observations that agree with history in a particular regime can earn subsequent observations there more weight. The fit takes quadratic time and space per round or less, including initialization.

## Why matching can matter

Suppose noise often increases after repeated exploitation. An unusually high loss there can demote a good site. If its next rare observation is precise, carrying the surprise across regimes can downweight exactly the evidence needed for recovery. Conversely, the pooled rule is sensible if noise persists across changes in sampling probability. Neither persistence pattern is required.

A distribution-free fact in real arithmetic controls one source of excessive downweighting. For positive Q in the separated version, fix i and write H for a populated cell. Then
\[
\mathbb E\sum_t 1_H(h-\mu_i)^2\le 2Q.
\]
Indeed the initial covariance diagonal bounds every later diagonal by .29. Score spread is below 2.54. The projection multiplier after subtracting the minimum is at most \(.09\sqrt{128}+.00002(128)<1.03\). Thus each probability exceeds \((.00002/16384)/(2.54+1.03)>2^{-32}\) by the barrier term alone. No populated bin is truncated. The history is predictable and the action coin is fresh. Insert the played indicator divided by current probability inside the expectation, then pair each repeat with its unique preceding same-cell play. The previous probability is at most twice the current one. Dropping the future-repeat condition leaves twice the expected sum of played noise squares for i divided by their play probabilities, at most \(2Q\) by conditional independence and the expected variance budget.

This gives a bound directly on precision errors even with an inaccurate predictor. Define \(w^*\) by replacing h with \(\mu_i\) in this round's rule, holding the realized fit, v and sampling history fixed. Leave empty cells unchanged. Then
\[
\mathbb E\sum_t v\left(\log\frac{1/w}{1/w^*}\right)^2\le \frac{16}{15}Q.
\]
Indeed \(f(x)=\log(.75+.4\min(6,x^2))\) is continuous and piecewise differentiable. Its absolute slope is bounded by \(\sqrt{.4/.75}\) since \(.75+.4x^2\ge2\sqrt{.75\cdot.4}|x|\). Apply this Lipschitz bound to the two residuals divided by \(\sqrt v\) and use the exposure inequality. This isolates the effect of noise in the stored observation. It does not compare fitted trajectories or assert that \(w^*\) estimates the next variance correctly.

As a separate example of pooled exposure, play i surely once under a fair binary loss and subsequently with probability \(1/T\) under constant loss .5. Keep all other losses deterministic. With \(Q=.25\), the pooled squared exposure is at least \((T-1)(1-1/T)^{T-2}/4\) in expectation, counting only times before the next play. For illustration, with a fixed predictor .5 and fixed variance parameter \(v=.04\) before memory adjustment, the pooled log precision ratio has magnitude \(\log(4.2)\) throughout those waiting rounds. This example uses a prescribed schedule and scales, without comparing policy regret.

## Scope

This replaces cumulative optimistic FTRL, residual clipping, importance weighting, and the reference tuning with regression, a count-based bonus, and predictable precision weights. Raw losses enter the fit directly. No pilot, restart, or rescaling is used. For zero Q the reference visit-once rule gives regret at most \(K-1\) almost surely. For positive Q I claim only the trivial horizon regret bound. The covariance has no warranted confidence interpretation. Sharp isolated minima, large early shocks and rapidly reversing noise regimes can mislead this policy.
