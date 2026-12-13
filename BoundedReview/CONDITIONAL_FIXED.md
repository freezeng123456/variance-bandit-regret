# Fixed-arm ordinary play under conditional laws

**Working brief.** Can ordinary play withstand an opponent that places variance after observing past actions and rewards? Assume fixed conditional means, fresh action randomization and an almost sure budget for the sum of conditional variances maximized over arms each round. A uniform sample with a fixed quota still costs at most its sampling fraction times the budget in expected selected variance. The key is a martingale of remaining sampling fractions. Epoch variance budgets can now be random and correlated with the estimates. The decisive check is to discard epoch summability entirely and sum the errors separately along each fixed arm's doubling gap. Both checks pass.

## Statement

Fix \(K\) and a supplied finite \(Q\ge0\). At round \(t\), let \(\mathcal F_{t-1}\) be the public pre-action history. Conditional on this history the reward vector has a law independent of the fresh action randomization, with fixed means \(\mu_i\in[0,1]\). Write
\[
 v_t=\max_i\operatorname{Var}(X_{ti}\mid\mathcal F_{t-1}),
 \qquad \sum_{t\le N}v_t\le Q\quad\text{almost surely}.
\]
There is no restriction on the range of the real observations. For \(\Delta_i=\max_j\mu_j-\mu_i\), the policy below needs no horizon and satisfies
\[
 \mathbb E\sum_{t\le N}\Delta_{I_t}
 \le C_K\bigl(1+\log\log(e+N)+\sqrt Q\bigr).
\]
The same bound holds conditionally on a public starting history with the stated remaining cap. It suffices to analyze complete epochs, extending the final epoch after the horizon by deterministic vectors of the true means. Nonnegative gaps bound every prefix by the completed cost. This transfers the [ordinary-play lemma](STRUCTURED_AUDIT.md) for fixed \(K\).

## Uniform probes retain their variance guarantee

Reindex one group of \(n\) slots locally. At its start fix a target \(i\), a filler \(f\) and a quota \(1\le m\le n\), all measurable with respect to the starting history \(\mathcal F_0\). When \(i\ne f\), use a fresh coin to play \(i\) with probability
\[
 p_t=\frac{m-\sum_{s<t}B_s}{n-t+1},
 \qquad B_t=\mathbf1_{\{I_t=i\}},
\]
and play \(f\) otherwise. This gives exactly \(m\) probes. For \(t<n\),
\[
 p_{t+1}=\frac{(n-t+1)p_t-B_t}{n-t},
 \qquad \mathbb E[p_{t+1}\mid\mathcal F_{t-1}]=p_t .
\]
In particular \(p_t=\mathbb E[p_n\mid\mathcal F_{t-1}]\), even though the opponent can respond to earlier outcomes. Write \(\mathbb E_0\) for conditional expectation given the group start. Since \(v_t\) is predictable,
\[
 \mathbb E_0\sum_{t=1}^n B_tv_t
 =\mathbb E_0\sum_{t=1}^n p_tv_t
 =\mathbb E_0\left[p_n\sum_{t=1}^n v_t\right]
 \le Q\,\mathbb E_0 p_n=Qm/n .
\]
Only the last inequality uses the pathwise cap. The terminal fraction may correlate arbitrarily with the group's total variance. This argument needs neither padding nor an estimate of the largest conditional sampling probability.

The increments \(B_t(X_{ti}-\mu_i)\) have conditional mean zero and conditional second moment at most \(p_tv_t\). Orthogonality gives the probe average \(G\) the bound
\[
 \mathbb E_0[(G-\mu_i)^2]\le Q/(nm).
\]
If \(i=f\), play \(i\) throughout and use all \(n\) observations. The bound improves to \(Q/n^2\), and the policy needs no private record of which plays counted as probes. For gap accounting charge \(m\) plays as probes and the rest as filler.

Use nine successive disjoint groups of this form, with common \(n,m,i\). At the start of each group, conditional Chebyshev bounds the chance of absolute error exceeding \(u>0\) by \(\min(1,Q/(nmu^2))\). Iterating conditional expectations at any five specified group starts and taking a union gives the median \(Y\) the bound
\[
 \Pr(|Y-\mu_i|>u\mid\text{batch start})
 \le \min\{1,\tbinom95(Q/(nmu^2))^5\}.
\]
Here the target and group size are known at batch start. Tail integration gives conditional eighth norm at most \(C\sqrt{Q/(nm)}\). No independence across groups is required.

## Policy

Use epochs indexed by \(n=1,2,4,\ldots\). Set \(a=\max(1,\sqrt Q)\) and \(e_n=a/n\). A batch reserves nine successive groups of length \(n\) for each arm. Use the preceding winner as filler throughout the epoch, initialized to any fixed arm. An arm skipped in a batch uses only filler plays and gives no estimate in that batch.

* At \(n=1\) and at distinct values \(n=2^{\lceil(4/3)^j\rceil}\) for integers \(j\ge0\), first take a calibration batch with \(m=1\) for each arm. Store each median \(D_i\) until the next calibration.
* Every epoch has one regular batch. From the previous estimates \(Y_i^-\), initialized to zero, compute \(h_i=(\max_lY_l^--Y_i^-)/e_n\). For \(h_i>H=n^{7/8}\), skip the arm and set \(Y_i=D_i\). Otherwise use the fresh median with \(m_i=\lceil n/(1+h_i)^{3/2}\rceil\). The new winner maximizes \(Y_i\), breaking ties deterministically.

## Uniform control of estimation errors

All norms below can be taken conditional on the run's starting history. Set \(\eta=1/100\), \(x_i=\Delta_i/e_n\) at epoch \(n\), and
\[
 S_n=\max_i (|Y_i-\mu_i|/e_n-\eta x_i)_+,
 \quad A_n=\|S_n\|_2,\qquad S_{1/2}=A_{1/2}=0 .
\]
For \(n>1\), the previous maximum lies within \(2e_n S_{n/2}\) of the true maximum, by comparing to a true maximizer and using \(\eta<1\) for the upper bound. Thus
\[
 (1-\eta)x_i-4S_{n/2}\le h_i\le(1+\eta)x_i+4S_{n/2}.
 \tag{1}
\]
At \(n=1\), \(h_i=0\) and \(x_i\le1\).

For a fresh estimate put \(Z_i=(|Y_i-\mu_i|/e_n)/(1+h_i)^{3/4}\), set to zero when skipped. The median bound and \(m_i\ge n/(1+h_i)^{3/2}\) give bounded conditional eighth norm given the regular batch start. By (1) and \(Czx^{3/4}\le\eta x+C_\eta z^4\), the fresh excess is at most
\[
 C Z_i(1+S_{n/2})^{3/4}+C_\eta Z_i^4 .
\]
Conditioning on the batch start gives second norm at most \(C(1+A_{n/2})^{3/4}\).

The latest calibration index \(n'\) satisfies \(n'\ge n^{3/4}/2\) by the calendar. Hence \(W_i=|D_i-\mu_i|/e_n\) has eighth norm at most \(Cn/\sqrt{n'}\le Cn^{5/8}\). For \(x_i\ge H/2\) the cached excess is at most \(C W_i^4/H^3\), with second norm \(O(n^{-1/8})\). For \(x_i<H/2\), reuse requires \(S_{n/2}\ge cH\) by (1). Thus the cached contribution is at most \(C W_i(S_{n/2}/H)^{3/4}\). Hölder with exponents \(8\) and \(8/3\) for the product in \(L^2\) gives second norm at most \(C n^{-1/32}A_{n/2}^{3/4}\). This also handles dependence between the cached and previous estimates.

Combining over the fixed set of arms gives \(A_n\le C_K(1+A_{n/2})^{3/4}\). Induction yields \(\sup_n A_n\le C'_K\). We use no summability of the \(A_n^2\).

## Gap accounting

For each arm with positive gap, \(x_i=n\Delta_i/a\) doubles from epoch to epoch. Consequently
\[
 \sum_{n\ {\rm dyadic}}\min(x_i,x_i^{-1})\le C,\qquad
 \sum_{n\ {\rm dyadic}}\frac{x_i}{(1+x_i)^{3/2}}\le C .
\]
Both sums have geometric tails above and below one. Zero gaps cost nothing.

**Filler.** If the new winner is \(i\), then \((1-\eta)x_i\le2S_n\). Thus
\[
 \mathbb E[x_i\mathbf1_{\{i\ {\rm wins}\}}]\le C_K\min(x_i,x_i^{-1})
\]
by the uniform second moment. The following epoch has at most \(36Kn\) filler slots, each charged at \(e_n x_i\). Summing over arms and epochs costs \(O_K(a)\), including initialization.

**Regular probes.** Rounding up costs at most \(9e_n x_i\) per fresh arm. By (1), freshness forces \(x_i\le C(n^{7/8}+S_{n/2})\), also valid at initialization. The expected total rounding cost is bounded by \(C_K a\sum_n(n^{-1/8}+1/n)=O_K(a)\) on dyadic indices. The unrounded cost per arm is at most \(9a x_i/(1+h_i)^{3/2}\). For \(x_i\le1\) or \(h_i\ge x_i/4\), this is at most \(Ca x_i/(1+x_i)^{3/2}\). Otherwise (1) forces \(S_{n/2}\ge c x_i\), and the expected contribution from this event is at most \(C_K a/x_i\) for \(x_i>1\). The two geometric sums therefore bound all regular probe costs by \(O_K(a)\).

**Calibration.** There are \(O(1+\log\log(e+N))\) calibration epochs started through \(N\), each charging at most \(9K\) probes of gap at most one. Adding the costs proves the bound.

If the means lie in a known interval of width \(w>0\), affine rescaling gives \(O_K(w(1+\log\log(e+N))+\sqrt Q)\) under the same conditional model.

**Interleaving.** The proof also applies with pauses for other activities if each ordinary slot is designated before its own fresh randomization and the conditional mean and variance hypotheses hold in the enlarged pre-action histories. Index just the ordinary slots. The intervening information appears in the next pre-action history, and the identity for \(p_{t+1}\) still holds because it only uses \(p_t\) and \(B_t\). The variance sum on ordinary slots is bounded pathwise by the full sum. For an adaptively ended run with at most \(N\) slots, continue with deterministic means through \(N\) ordinary slots and charge the prefix. This argument never conditions on a future diagnostic transcript.
