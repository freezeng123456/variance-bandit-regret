# Independent check of the unrestricted leading constant

I found no counterexample to [the extension](GROWING.md) for independent time vectors, \(d\to\infty\), \(q=o(d^2)\), and arbitrary \(K\ge2\). The following details matter.

* **Conditioning.** Fix the diagnostic groups by label before seeing records. Otherwise the bound for the maximizer's group would need justification. Use independent diagnostic and fine randomization. Condition only on diagnostic probe assignments and observations, excluding filler actions as well as filler rewards. Fine batches occupy deterministic disjoint times. Given this conditioning, any current fine priorities leave both the old scores and fresh calibration laws unchanged. The winner bound averages over priorities. Only the individual error bounds must hold conditional on them.
* **Activation.** Write \(|D_i^{\rm f}-\mu_i|\le\tau_n+eR_i\). Subtracting \(\tau_n\) eliminates positive inflation of \(h_i\) except for \(R_i\), at a cost of two tolerances in the lower bound. The \(P\)-norm of \(R_i\) is at most \(C_b d^b n^{1-\beta-b(1/2-\beta)}\le n^{-1}\) for sufficiently large \(C_1\). Choose \(\beta,b\) and the fine median count depending only on \(c\), before choosing \(u,C_1\) and the initial median count. This keeps the coefficient of \(uKd\) independent of u. The direct small-gap re-entry charge after Jensen, divided by M, sums terms bounded by
\[
 C_u\left[\sqrt{s+1}\,e^{-(c/2-1+\beta)z_j}
       +d^3 e^{-(3/(2\gamma)-1+\beta)z_j}\right].
\]
Both exponents are strictly positive. This accounts even for perfectly correlated re-entries of all copies.
* **Memory.** Clip raw estimates and keep a physical winner's identity for filler even after deactivation. A virtual winner pays at most its old gap \(f_*\). No reset of the fine tournament is needed. The exact recurrence \(H_{2n}=H_n/2+(n/a)\mathbf 1_{\rm bad(n)}\) gives \(E_{n/2}\le C+3H_n\) by induction. The fine stage costs of affected epochs and the error terms they pass to regular successors cost at most \(CMa\sum_n H_n\) in conditional expectation, apart from separately charged activations. Filler in the next epoch obeys the same bound using the previous normalized winner gap. This has expectation \(o(M)\). The separate bad-epoch cost also has expectation \(o(M)\). Missing the maximizer cannot leave an unpaid persistent bias.

## Stronger lower bound under full variance disclosure

The same equivalent holds when every marginal variance is given in advance and the budget must be spent exactly. Combine the prefix argument of [CONSTANT](CONSTANT.md) with the shared-law construction of [LOWER](../BanditLab/bounded/LOWER.md). For fixed \(0<\epsilon<1/8\), take
\[
 b_t=\frac{(\epsilon^2/16)\min(1,q)}
 {(1+t/K)(1+\log(1+t/K))^2},\qquad
 w_t=b_t+\frac{Q-\sum_{s\le T}b_s}{T}.
\]
Integral comparison gives \(\sum b_t\le Q\), and \(Q/T=q/H=o(1)\) gives \(\max_t w_t\le\epsilon^2/8\) eventually. All coordinates and times are independent. Under the null, arm one pays \(1-2\epsilon\pm\sqrt{w_t}\) and the other arms have law \(D_t=\epsilon\pm\sqrt{w_t}\), with fair signs. Put \(v=1-2\epsilon\). In alternative i change only arm \(i>1\) to the mixture
\[
  p_t D_t+(1-p_t)\delta_{1-\epsilon+v p_t/(1-p_t)},\qquad
  w_t=v^2 p_t/(1-p_t)^2,\quad 0<p_t<1.
\]
The new mean is \(1-\epsilon\), and variance is \(p_tw_t+v^2p_t/(1-p_t)=w_t\). Its point mass stays below one since \(v p_t/(1-p_t)\le w_t/v<\epsilon\). Also \(p_t\le w_t/v^2<1/2\), so \(p_t\ge w_t/4\).

Couple by first generating the entire null path and policy seed, then drawing independent mixture indicators for alternative i. The conditional probability of matching the null transcript through t is \(\prod_{s\le t:I_s=i}p_s\). Thus the same prefix inequality holds. The bound \(p_t\ge b_t/4\) preserves the information-growth upper bound per pull. The null gap is now \(1-3\epsilon\), which tends to one. Every instance has the identical announced variance array and spends exactly Q. The unrestricted upper bound can ignore the announcements.
