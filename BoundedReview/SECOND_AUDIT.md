# Audit of the second term and transfer to predictable laws

[Claim checked](SECOND.md) under the [fixed convex class assumptions](transfer/challenge.md). I find no counterexample or missing asymptotic factor. The result is pointwise as \(T\to\infty\). Constants in the deterministic expansion can depend on the fixed mean and, for the lower bound, on the policy's uniform guarantee. The constructed policy's uniform regret constant depends only on the class and arm count. No computational or useful finite-horizon constant follows from the proposed gate.

## Hard-cap extension

The same result holds when the current vector has a law given public history, fixed conditional coordinate means \(\nu\), and is conditionally independent of the current fresh action draw. Require
\[
 \sum_t\max_i\operatorname{Var}(Y_{ti}\mid\mathcal F_{t-1})\le Q
 \quad\text{almost surely}
\]
for a deterministic bound unknown to the policy. Randomize each epoch sequentially without replacement using fresh draws. The lower alternatives are already independent. For the upper bound, the discrepancy charge still follows by conditioning on the past and the present arm. At restart use a fallback valid for this conditional model, for instance the [weighted bound (1)](WEIGHTED.md) with \(\alpha=1/2\), true loss means as centers, and the trivial bound for a suffix shorter than \(K\). Conditional on restart history the suffix retains fixed means and a hard cap at most \(Q\) almost surely. The exogenous black box alone would not imply this extension.

For survival through any block of complete epochs whose counts are fixed at its start, let \(A_j\) mean no discrepancy through round \(j\) of the block. Then
\[
 \mathbf 1_{A_j}\exp\left(\sum_{l\le j}d(a_{I_l},\nu_{I_l})\right)
\]
is a supermartingale when stopped on failure, since every conditional match probability is at most \(e^{-d}\). Thus the usual exponential count bound applies given arrival at the block. This includes the displaced-leader bound.

**A sharper batch lemma.** In a full epoch of length \(n\) with \(m\) copies of arm \(i\), let \(h=|a_i-\nu_i|>0\). Conditional on arrival, the probability of surviving the entire epoch is at most
\[
 \left(\frac{Q}{Q+nh^2}\right)^m .
\]
The exponent \(m\) is unnecessary here but gives the same bound as the exogenous sampling argument.

At a reached history with remaining variance allowance \(q\), let \(v\le q\) be the predictable variance of this arm. The allowance for the future is at most \(q-v\) on every positive-probability branch, almost surely. Cauchy–Schwarz on the mismatch event bounds the current match probability for arm \(i\) by \(G(v)=v/(v+h^2)\). Induct on remaining length, using bound 1 for \(m=0\), and \(G(q)\) for \(m=n=1\). Write \(x=G((q-v)/(n-1))\) and \(y=G(v)\). Given \(1\le m\le n\) and \(n>1\), the two possible arm types and the induction hypothesis give the bound
\[
 (1-m/n)x^m+(m/n)yx^{m-1}
 \le \big((1-1/n)x+y/n\big)^m
 \le G(q/n)^m .
\]
The first inequality is the tangent bound for the convex function \(z^m\) at \(x\), with \(x^0=1\). The second uses concavity of \(G\). If \(m=n\), omit the impossible branch. This works at \(q=0\) and permits all future variances to depend on past actions and rewards. No conditioning on future survival or independence of blocks is needed.

Apply the lemma in any one predetermined full epoch with a positive count of the contributing arm among the last \(H\) completed epochs. Conditional on reaching its start its bound holds uniformly. The tower property combines it with survival through the earlier block, discarding intervening and later match requirements. This replaces the product by independence in the original proof. A cap in expectation would not justify this step.

## Quantitative checks

* On the box, \(|x-y|\le d(x,y)\le D|x-y|\le D\). The upper bound follows by the mean-value theorem on the active log branch. The active derivative has absolute value at least 1. Both branches are convex in \(y\). Thus \(u_i=1/g_i\) is feasible, and \(W\le |S|\le K-1\). Choose each coordinate of a minimizer's approximation rational, at or above the original and less than \(1/(KL)\) higher. This preserves feasibility and adds at most \(1/L\) to the cost. Positive margins \(1/n\) for the positive gaps, strict challenger and strict constraint violation reduce the existence test to a countable union of compact projections. The projection-ball gate is closed for fixed \(J\).
* A tie for a crossable \(k\) is a limit of strict alternatives by convex mixing. Conversely, scaling a strict alternative back to its \(k\)-tie can only decrease its information, by convexity and zero information at \(a\). A merely touchable arm adds no such constraint. If there is a crossable arm, put \(m_* = \min_k m_k>0\) over these arms. For uniform constant \(C\), \(P_a(A)\ge 1-2CL/(sT)\) and \(\sum_{S}E_aN_i\le CL/s\). Since \(L\le(2/\sqrt e)\sqrt T\) and \(Q\le T/4\), \(P_v(A)\le C_0 L/\sqrt T\) with \(C_0=2C(2/\sqrt e+1/2)/m_*\). The coupling bounds the information at the tie below by
\[
 P_a(A)\log\!\frac{P_a(A)\sqrt T}{C_0 L}-DC/s .
\]
This equals \(B(T)+O_a(1)\) for fixed policy and class, uniformly over these ties. Indeed \((1-P_a(A))\log T=o(1)\) and \(\log L-\log\log T=o(1)\). The lower bound has no uniform additive claim as \(s\downarrow0\) or \(m_*\downarrow0\).
* For \(\log t\ge10\), \(B(t)\ge(\log t)/4\) and its derivative in \(\log t\) lies in \([1/4,1/2]\). The gate gives \(t_0\ge12K\). The initial nonleader count is at most \((K/r)(\tfrac12\log t_0+\log(1/r))\), later increments at most \((K/r)\log(2)/2+K\). Both fit in half an epoch. Each leader has at least \(\lfloor t_e/(2K)\rfloor\ge t_e/(3K)\) slots. The last started length is at most \(T+t_0\), even with truncation. The apparent cost after initialization is bounded by \(K(\tfrac12\log(2T)+\tfrac14\log L)\). On a fixed eligible deterministic mean the sharper bound in the claim differs from \(W B(T)\) above by at most a constant since \(B(2T)-B(T)\le(\log 2)/2\), \(W\le K-1\), and \(s\) is fixed.
* When \(w\ge r^3\delta>0\), the underestimation cost is at most \(t_0+12K\delta/w\le t_0+12K L^{3/4}\), by integrating the exponential over each half-interval \([t_e/2,t_e]\). Otherwise for \(\delta>0\), \(w<\delta\), so a true best arm is outside \(J\). Projection correction moves the leaders in the auxiliary completion by at most \(r/2\), and the final point by at most \(2r^2\delta\) from \(\nu\). The excess information is at least \((1-2r^2)\delta/g_k-2DKr^2\delta/s\ge\delta/2\). This proves the required slack even if the true winning gap is arbitrarily small.
* Take \(H=1+\lfloor4KD/\log 2\rfloor\). Some arm has \(u_i\ge 1/(KD)\) and \(h\ge s/(DK^2)\). Its planned real count gain in the \(H\) epochs exceeds 1, so flooring leaves at least one pull. The first \(H+1\) epochs contribute underestimation cost at most \((2^{H+1}-1)t_0\). For subsequent epochs the earlier survival bound holds with \(C_1=e^{KD}2^{5(H+1)/8}\), since \(t'=t/2^{H+1}\), \(\delta\le1\), and floors lose at most \(KD\). The remaining batch contributes at most \((1+c ts^2/Q)^{-1}\) with \(c=2^{-H}/(D^2K^4)\), interpreted as zero when \(Q=0\). As \(\delta\log t\exp(-\delta\log t/8)\le8/e\), all later underestimation costs sum to at most
\[
 \frac{8C_1}{e}\,\frac{2}{1-2^{-1/2}}\sqrt{Q/c}.
\]
Here split the dyadic lengths at \(cts^2/Q=1\). Below it bound each summand by \(s\sqrt t\), above it by \(Q/(cs\sqrt t)\). The bound stays uniform as \(s\) decreases.
* With all arms tied the deterministic regret is zero, even if the gate fails. On noisy frozen all-ties histories positive \(\delta\) forces \(w\ge\delta\). With some tied leaders and positive gaps elsewhere, the nonleader minimum excludes zero gaps and the leader count argument covers every tied leader. Arbitrarily small apparent positive gaps below \(r\) trigger fallback. The finitely many horizons failing any global gate use fallback throughout. At boundary points failing projection interior no pointwise upper expansion is inferred.
