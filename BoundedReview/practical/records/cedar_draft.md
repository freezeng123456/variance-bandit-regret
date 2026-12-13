# Predictable precision for kernel search

**Decision rule.** When Q is zero, sample every arm once and commit to a minimizer. Otherwise start a kernel least squares fit at 0.5 with covariance
\(C=0.09\mathbf 1\mathbf 1^\top+0.0225G+0.0036I\).
The three terms allow an unknown common level, spatial variation and individual departures. These are working scales. No distribution for the means is assumed in the claims below.

Estimate the overall noise level by pooling sums of within-arm squared deviations around empirical means, with six extra degrees of freedom at Q/T. Shrink each arm's sample variance toward this estimate with four extra degrees of freedom and cap at 1/4, giving \(b_i\). These estimates are heuristics under adaptive sampling. Write \(s_i=\max(C_{ii},10^{-12})\). Project the scores
\[
 f_i-0.7\sqrt{2s_i\log(1+ (T-t)s_i/[\sqrt K(s_i+b_i)])}.
\]
The fraction \(s_i/(s_i+b_i)\) approximates the relative uncertainty reduction from one pull. The remaining horizon encourages investigating uncertain sites early. The divisor discounts the opportunities available to each candidate. The power coefficient decays as 0.36 times the pooled standard deviation divided by \(\sqrt{t+K}\), retaining random exploration near ties. Use barrier coefficient \(10^{-11}\) and mix in uniform mass \(T^{-2}\).

**Memory changes the next fit.** Use the actual probabilities with cells \(j=\lfloor-\log_2 p_i\rfloor\). For an arm with at least two samples and an available cell loss h, forecast observation variance by
\[
 r_i=\tfrac12 b_i+\tfrac12\min\{1/4,n_i(h-\bar y_i)^2/(n_i-1)\}.
\]
Otherwise use \(b_i\). The finite sample correction comes from the expected squared residual of a fixed observation in an iid sample before capping. Set a floor of \(10^{-9}\). When i is drawn, apply
\[
 g=C_{:i}/(C_{ii}+r_i),\quad f\gets f+g(y-f_i),\quad C\gets C-gC_{i:}.
\]
An observation expected to be noisy therefore moves the entire surface less and leaves more uncertainty. Precision is fixed before seeing y. In particular, conditional on the past and action, the expected fit increment is exactly \(g(\mu_i-f_i)\). This does not imply unbiased predictions. The covariance remains positive definite in exact arithmetic by the positive variance floor and the rank-one inverse formula. One projection and quadratic time and space suffice, plus the supplied memory.

**A testable advantage.** A law can compute the predictable cell before the action and produce symmetric noise of magnitude \(a_j\) in that cell, with means and amplitudes chosen to respect the support and budget. If the running mean is within \(\epsilon\) of truth, the uncapped squared residual of the previous same-cell loss differs from the current variance by at most \(2a_j\epsilon+\epsilon^2\) before finite sample correction. After a transition the pooled residual instead targets the previous cell's variance. For example, with many observations, accurate centering and a baseline midway between two variances separated by D, the forecast error magnitude approaches D/4 with populated cells and 3D/4 with pooling on switches. This predicts a precision advantage where noise tracks propensity. It gives no general ordering of cumulative gaps. Fixed noise may favor pooling because of cell sparsity, and reactive laws can deliberately break this pattern.

**Scope of the proof.** Since \(p_i\ge1/(KT^2)\), indices lie in 0 through 35. For a fixed arm the expected sum over populated rounds of \((h-\mu_i)^2\) is at most \(2Q\). Multiply each predictable summand by the arm's draw indicator divided by its probability in expectation. Pair each resulting visit with its previous same-cell visit. This is injective, and the inverse probability is at most twice the earlier inverse probability. Dropping future restrictions then charging every earlier draw by its inverse probability gives the claim. This controls exposure to old noise, leaving centering and model errors uncontrolled.

Compared with the reference, the positive-budget branch replaces cumulative optimistic FTRL, importance weighting and one-sided clipping with direct kernel updates, empirical variance estimates and a horizon bonus. It uses a single differently tuned projection, uniform mixing, dyadic cells without a discard threshold and memory for precision in place of the loss hint. Its potential and regret proof do not transfer. Only the trivial horizon bound is claimed for positive budgets. At zero budget losses equal their means almost surely, giving regret at most K−1. A smooth kernel can mislead the fit on isolated optima, and a variance budget in expectation need not describe any particular path.
