# Independent check of the structured constant

**Verdict.** The minimax equality in [STRUCTURED](STRUCTURED.md) survives my checks under its fixed \(K,Q>0\) assumptions. The relative-interior extension below also works. The standalone fixed-\(K\) lemma at the end removes any dependence of this conclusion on tournament survival estimates. The general pointwise upper coefficient need not be tight, even at an interior mean. At a boundary mean I obtain a full continuum of exact pointwise coefficients between the strict and weak witness prices.

## Audit

* **Zero costs and finite programs.** Both inequalities \(LR-W\le A_L\le (L+1)R\) in [SCHEDULE](SCHEDULE.md) use nonnegativity alone. The displayed enumeration bound involving \(\min_i w_i\) there uses strict positivity. For arbitrary nonnegative prices cap each initial load at \(e^L\) and keep just the first \(\lceil e^L\rceil\) events of each label. Any potentially affected constraint after a deletion already has unscaled mass at least \(e^L\) from that label. This makes the programs compact, with a common bound on event counts over all weights. At the seam of repeated intervals the preceding copy covers the left limit and the new rounded loads cover the right. Free labels can be refreshed on a grid of spacing at most \(\log 2\) dividing any prescribed positive period. This includes entirely free families and an empty family. The complete-family proof also checks out. In its sorting step the appended mass has rank at least \(m\) (up to ties), so every swap uses a nonincreasing pair of weights, including \(m=1,K\).
* **Relative interior.** Let \(c\mathbf1\in\operatorname{ri}\mathcal M\). If \(c=0\) or \(1\), this extreme point of the cube forces a singleton class. Otherwise every point of the relative interior has all coordinates in \((0,1)\). Indeed a defining cube equality at a relative-interior point would hold on the entire affine hull. Mix the null and its witnesses with \(c\mathbf1\) as in the proof, producing \(\theta,\widetilde\nu\) in the relative interior. Replace the single-coordinate perturbation by
  \[
    \xi=\widetilde\nu+\delta(\widetilde\nu-\theta).
  \]
  For sufficiently small \(\delta>0\) this stays in the relative interior, fixes \(Z\), and preserves the difference support. The qualifying coordinate increases by at least \(\delta(1-\epsilon)\Delta_j>0\). Thus even an affine equality coupling all coordinates causes no problem. At a fixed relative-interior null with a strict witness on the boundary, first mix just the witness slightly toward that null. This keeps the gap strict, preserves support and moves the witness off every cube face.
* **Simultaneous lower bound.** At a changed coordinate the variance of the two-atom law is \(p_u(\xi_i-\theta_i)^2/(1-p_u)\). A finite number of interior witnesses admits one \(b>0\) meeting both cube margins and the cap. Conditional on the private tape the prefix comparison needs just one atom per observed changed coordinate. A vanishing minimum advantage is harmless here because the means and mixing weight are fixed before \(T\to\infty\). The union bound costs \(O_h(d^2t_0^{-h})\) plus the single \(O(1/d)\) Markov exception. At clock time \(\sqrt d+4\log d\) the early-information ratio is \(O(d^{-2})\). The \(d^2\) earlier events at clock distance at least \(4\log d\) likewise contribute at most \(d^{-2}\). The last hit really does have pre-jump load at least \(1-\beta\), including for left-limit evaluations. Every summand at evaluation is bounded by \(S/(2-\beta)\) because the last hit is the largest summand. The compression inequality follows by multiplying each \(r\) by \(r^{a-1}\ge[S/(2-\beta)]^{a-1}\). For \(\beta<0.1\) the log of its final lower bound is at least \(-\beta/(1-\beta)+3\beta\log(1.9)>0\).
* **Pilot families.** Along a convergent subsequence, the limiting top contains \(U\). If \(D\) avoids the limiting top, its maximizing witness label \(j\notin U\) must lie in \(D\), since otherwise \(2\tau<\alpha\) contradicts maximality. Its limiting witness therefore changes at least \(j\) and fixes the limiting top. A single nearly optimal periodic list augmented by limiting-top refreshes has finite event count independent of the subsequence index. This proves the upper semicontinuity used in (5), including local bounds along *any* sequence of truths converging to a fixed mean. The extra event per label gives slack for every nonempty constraint. Left limits at positive mesh points survive rounding earlier, including at the discarded right endpoint.
* **Independence.** Generate the diagnostic decision tree using fresh randomness, with each chosen slot exposing only its own independent time vector. Conditional on a cycle's pilot, the possible checks along the no-conflict branch are fixed except for independent uniform slot choices in disjoint subintervals. The no-conflict probability can be bounded by their product even if later checks would be skipped after a trigger. For the ordinary-play analysis condition only on the diagnostic choices and actually exposed measurements. Conditioning on the values of unused hypothetical checks could bias ordinary slots. The transcript of actual diagnostics ignores all ordinary observations, so the remaining vectors have their original independent laws. Reserve independent randomization for ordinary play.
* **Rare records.** At a mesh position \(x\), a retained unsafe pilot through the checks requires independent false passes on a whole discrepancy set. For \(y=x+\omega\), multiplying (7) by \(4t_y\) gives at most \(C_L(1+Q/\tau^2)^{M_L}\exp(-\rho_L e^y)\). A failed confirmation costs at most \(C_L(1+Q/\tau^2)^r\exp(-(r-e^L)e^x)\) in expectation. Both sums vanish, including \(O_L(d)\) possible windows. The old decision covers the entire next three-block window. A new decision is never charged before its last block ends. The extension past \(T\) is for these bounds only. The expected confirmation count is \(O_L(dQ/(\tau^2 t_{x_0}))\) by the good-pilot union bound. Inaccurate pilots affect the check price by at most \(M_L\) on their exceptional event.
* **Normalization and limits.** A safe active set contains a maximizer and has means in \([v_*-\alpha-\tau,v_*+\tau]\). Affine scaling by \(4\alpha\) places all means in the unit interval and gives a cap \(Q/(4\alpha)^2\), potentially larger than the run length. The lemma below handles arbitrary response ranges and cap sizes. It gives \(O_K(\alpha(1+d)+\sqrt Q)\) per run and \(O_{K,Q}(1+\sqrt d)\) up to the first switch. For fixed \(L\), all menu sizes and positive slacks are fixed before sending \(T\to\infty\). An explicit diagonal argument can keep the actual pilot price \(R(\widehat\Delta,\mathcal D(v))\) inside the bound. Choose \(T_L\) increasing so that for every \(T\ge T_L\) calendar separation holds and all uniform errors after division by \(d\), excluding the pilot price and \(O_{K,Q}(1/L)\), are at most \(1/L\). Use the largest admissible integer \(L\). For \(\mu_T\to\mu\), every good pilot has \(\|v-\mu_T\|_\infty\le\tau/4\), so the supremum of those prices has upper limit at most the local weak-witness price at \(\mu\). This needs no uniform rate of continuity in \(\mu\). The lower limit fixes the mean, mixing weight and clock tolerance before \(T\to\infty\), then takes these tolerances down and the supremum last.

## Pointwise scope

Write \(d=\log\log T\). A pointwise risk here takes the worst admissible laws at the specified mean. Lower bounds apply to policy sequences with worst risk \(O(d)\) over the class. Upper constructions below can retain the sharp minimax coefficient over the class.

**Interior counterexample to pointwise equality with the weak family.** Take \(\mathcal M=[0,1]\times[0,1/2]\) and \(\mu=(1/2,1/4)\). The sole weak edge \(\{2\}\) costs \(1/(4\log 2)\), and there is no strict witness. Play arm 1 until its cumulative shortfall \(\sum(1/2-Y_{s1})\) first exceeds \(B=\sqrt d\), then run the structured minimax policy independently on the remaining slots. If arm 2 is better, the expected initial cost is at most
\[
  (1/2-\nu_1)\mathbb E N=\mathbb E S_N\le B+1/2
\]
by bounded stopping, where \(N\) is the initial length and \(S_N\) the shortfall. At the stated null the trigger probability is at most \(Q/B^2\) by Kolmogorov's maximal inequality. The fallback costs \(O(d)\) conditionally, giving a pointwise coefficient of zero. Throughout this note a fallback can simply use the original horizon \(T\) and cap \(Q\) and execute a prefix. Pad the rest by deterministic vectors of the current mean. The prefix cost is no larger because gaps are nonnegative.

### A continuum of exact coefficients at a curved boundary

Fix \(0<\beta<1\) and take
\[
 \mathcal M_\beta=\{v\in[0,1]^2:v_1\le1/2,\quad
 v_2\le1/2+(1/2-v_1)^\beta\},\qquad \mu=(1/2,1/4).
\]
This compact convex class contains an interior constant. At \(\mu\) the strict family is empty and the weak family again costs \(1/(4\log 2)\). The exact pointwise coefficient is
\[
 \boxed{\frac{1}{4\log\gamma_*}},\qquad
 \gamma_*=1+\frac1{1-\beta}.
\]
The endpoints \(0\) and \(1/(4\log 2)\) are approached as \(\beta\uparrow1\) and \(\beta\downarrow0\). The minimax coefficient on this class is \(1/(2\log 2)\). Indeed any nonempty edge must be the lower arm alone and the fixed top cannot exceed \(1/2\) if it can be matched. The value is attained at \((1/2,0)\).

**Lower bound.** On a deterministic null let \(L(t)\) sum \(\log(1/p_s)\) over arm-2 pulls through \(t\), with the summable \(p_s\) from STRUCTURED. For each checkpoint \(t\) separately use a witness with \(\delta=c/t\) and mean
\[
 (1/2-\delta,\ 1/2+\delta^\beta/2).
\]
Until \(t\), arm 1 pays \(1/2\) with probability \(1-2\delta\) and zero otherwise. Arm 2 pays \(1/4\) with probability \(p_s\) and the mean-preserving second atom otherwise. Later use deterministic true means. Choose \(c\) small enough for \(\delta^\beta\le1/2\) and a variance cost \(t\delta/2\le Q/2\) on arm 1. Small fixed \(b>0\) suffices for the second atom and remaining cap. The arm-1 matching factor is at least \((1-2c/t)^t\ge1-2c>0\). The gap is at least \(c^\beta t^{-\beta}/2\), hence
\[
 O(d)\ \ge\ c' t^{-\beta}\mathbb E_0[N_1(t)e^{-L(t)}].
\]
Take checkpoints \(t_j=\lfloor\exp(\exp(\sqrt d+jh))\rfloor\) up to \(T\), with \(0<h<1-\beta\). On null paths of probability \(1-o(1)\), \(N_2(T)\le d^2\) and \(L(t_j)\ge(1-\beta-h)\log t_j\) simultaneously, by Markov and the union bound \(O_h(d^2t_0^{-h})\). Different alternatives at different checkpoints all constrain the same null paths. Through \(t_0\), \(L(t_0)\le O(d^2e^{\sqrt d})\). Every subsequent arm-2 pull between two checkpoints through the last multiplies \(L\) by at most \(1+(e^h+o(1))/(1-\beta-h)\), since it adds at most \((1+o(1))\log t_{j+1}\). The log of the final required information is \(d-O_h(1)\). Taking expectations and then \(h\downarrow0\) gives the claimed coefficient.

**Upper bound.** Use \(B=\sqrt d,\ Z=\log B,\ \gamma=\gamma_*-1/\sqrt{\log d}\), all for sufficiently large \(T\). Put \(z_j=Z\gamma^j,\ u_j=e^{z_j},\ t_j=\lceil u_j\rceil\) for \(j\ge0\). Independently choose one arm-2 test time uniformly in each disjoint window \([t_j,2t_j-1]\). Otherwise play arm 1. Switch permanently to the independent structured fallback after the first of these alarms.

1. The sum of \(1/2-Y_{s1}\) over arm-1 pulls exceeds \(B\).
2. An arm-2 check differs from \(1/4\) by more than \(d^{-1/16}\).

There are at most \(1+(d-\log Z)/\log\gamma\) windows starting by \(T\). At \(\mu\) the alarm probability is at most
\[
 Q/B^2+Qd^{1/8}\sum_j 1/t_j=o(1)
\]
by conditioning on potential check times for the top alarm, and averaging Chebyshev for the checks. This proves the pointwise upper bound.

To bound the initial cost when arm 2 is better write \(\delta=1/2-v_1>0\). Its gap over arm 1 is at most \(2\delta^\beta\). For \(\delta\ge1/8\), bounded stopping gives at most \((B+1/2)/\delta=O(B)\) expected arm-1 pulls. For smaller \(\delta\), \(v_2>3/8\). Passing all potential tests through window \(j\) has probability at most
\[
 P_j=\prod_{i=0}^j(C_Q/u_i),
\]
by independent windows and averaging Chebyshev, since a pass requires an error of at least \(1/16\) eventually. The first \(2t_0\) slots cost \(O(B)\). In \([2t_j,2t_{j+1})\), the expected number of pre-alarm arm-1 pulls is at most
\[
 P_j\min\{2t_{j+1},(B+1/2)/\delta\}.
\]
Indeed, conditional on all potential test times, the hypothetical arm-1 process stopped solely by its own alarm is independent of the arm-2 results, and its expected stopped count has the same uniform bound. The real count in this interval is zero unless all earlier arm-2 checks passed. Truncate at \(T\). Using \(\min(a,b)\le a^{1-\beta}b^\beta\), the corresponding cost is at most \(C B^\beta P_j u_{j+1}^{1-\beta}\). Starting at \(u_0^{1-\beta}\), successive terms \(P_j u_{j+1}^{1-\beta}\) have ratio
\[
 C_Q\exp\bigl(-[1-(1-\beta)(\gamma-1)]z_j\bigr)
 \le C_Q e^{-(1-\beta)\sqrt{\log d}/2}=o(1).
\]
The sum of initial costs when arm 2 is better is therefore \(O(B)=o(d)\), uniformly.

Finally consider any converging sequence of truths. If the limit differs from \(\mu\), the pre-alarm cost is \(o(d)\). For a limiting first coordinate below \(1/2\), expected arm-1 pulls are \(O(B)\) by stopping, and separated tests number at most those pulls plus one. If the second coordinate differs from \(1/4\), the first window ends by \(O(B)\) and its test passes with probability \(o(1)\). In the case arm 1 is better, only \(O(d)\) tests can cost anything thereafter. For truths tending to \(\mu\), initial cost divided by \(d\) has upper limit \(1/(4\log\gamma_*)\). The fallback has upper limit \(1/(4\log 2)\) along those sequences by the local diagonal argument above, uniformly in its start time. Their sum is at most \(1/(2\log 2)\). Compactness gives the same minimax upper bound for arbitrary sequences. This establishes the pointwise result even within sharply minimax procedures.

## A standalone ordinary-play lemma for fixed \(K\)

For independent exogenous time vectors with stationary means in \([0,1]^K\), real observations and a supplied cap \(V\ge0\) on the sum of maximum variances, the following policy has expected cumulative gap through any \(N\) at most
\[
 C_K\bigl(1+\log\log(e+N)+\sqrt V\bigr).
\]
It needs neither \(N\) nor a cap on individual observations. The constants may depend on \(K\). This simplifies the [tournament](../BanditLab/bounded/TOURNAMENT.md) for use only in the fixed-\(K\) setting.

**Policy.** Use epochs \(n=1,2,4,\ldots\). Put \(a=\max(1,\sqrt V)\) and \(e_n=a/n\). A batch consists of nine disjoint length-\(n\) subintervals per arm. For an estimate with group size \(m\le n\), take an independent uniform \(m\)-subset of each of that arm's nine subintervals, then take the median of the nine group averages. Every unused slot plays the previous epoch's winner, initialized arbitrarily. Ignore these filler observations.

* At \(n=1\) and at the distinct dyadic values \(n=2^{\lceil(4/3)^j\rceil}\), \(j\ge0\), use an extra calibration batch with \(m=1\) for all arms. Keep these estimates \(D_i\) until recalibration.
* In every epoch use one regular batch. With previous estimates \(Y_i^-\), initialized to zero, put
\[
 h_i=\frac{\max_l Y_l^- -Y_i^-}{e_n}.
\]
  If \(h_i>n^{7/8}\), set \(Y_i=D_i\) with zero regular probes for that label. Otherwise take a regular estimate \(Y_i\) with \(m_i=\lceil n/(1+h_i)^{3/2}\rceil\). The winner maximizes \(Y_i\).

Truncate at any requested prefix. For the proof extend the final epoch with deterministic vectors of the true means. Epoch lengths are deterministic.

**Error bound.** Let \(q_n\) be the sum of maximum variances in epoch \(n\) divided by \(a^2\), so \(\sum q_n\le1\). Conditional on the history before a fresh batch, one group average has variance at most \(a^2q_n/(nm)\) by averaging its slot variances. Distinct groups are independent. By Chebyshev, a union over five bad groups and tail integration, the median error has conditional eighth norm at most \(C a\sqrt{q_n/(nm)}\). This uses stationarity of the means for the variance of the random subset average.

Write \(x_i=\Delta_i/e_n\) for the current normalized gaps. Take \(\eta=1/100\) and set
\[
 S_n=\max_i\bigl(|Y_i-\mu_i|/e_n-\eta x_i\bigr)_+,\qquad
 A_n=\|S_n\|_2 .
\]
Use \(S_{1/2}=0\). For \(n>1\), previous errors imply
\[
 (1-\eta)x_i-4S_{n/2}\le h_i\le(1+\eta)x_i+4S_{n/2}.
\]
Indeed the previous maximum differs from the true maximum by at most \(2e_n S_{n/2}\), using a true maximizer for the lower estimate. At \(n=1\), \(h_i=0\) and \(x_i\le1\).

For a fresh arm the absolute error in epoch units is bounded by \(C\sqrt{q_n}(1+h_i)^{3/4}Z_i\) with conditional eighth norm of \(Z_i\) at most one. Using \(u x^{3/4}\le\eta x+C_\eta u^4\) on the gap part and conditioning on old estimates, its excess has second norm at most \(C\sqrt{q_n}(1+A_{n/2})^{3/4}\). The fourth-power remainder costs \(O(q_n^2)\), which is included in this bound.

The latest calibration epoch \(n'\) satisfies \(n'\ge n^{3/4}/2\) by the chosen powers. Hence \(W_i=|D_i-\mu_i|/e_n\) has eighth norm at most \(Cn/\sqrt{n'}\le Cn^{5/8}\). Write \(H=n^{7/8}\). When \(x_i\ge H/2\), the cached excess is bounded by \(C W_i^4/H^3\), of second norm \(O(n^{-1/8})\). When \(x_i<H/2\), reuse forces \(S_{n/2}\ge cH\), so use \(C W_i(S_{n/2}/H)^{3/4}\). Hölder with exponents \(8\) and \(8/3\) for a product in \(L^2\) bounds its second norm by \(Cn^{-1/32}A_{n/2}^{3/4}\). No independence of cached and previous errors is used.

Taking the maximum over fixed \(K\) thus gives
\[
 A_n\le C_K(\sqrt{q_n}+n^{-1/32})(1+A_{n/2})^{3/4}.
\]
The sublinear exponent yields uniform boundedness by induction, then \(\sum_n A_n^2\le C_K\) by dyadic summation.

**Costs.** A winner has normalized gap \(x_{\rm win}\le 2S_n/(1-\eta)\). On \(S_n\le1\), sum the deterministic bounds \(\sum_i x_i{\bf1}_{x_i\le3}\) over dyadic epochs, getting at most \(6K\) since each positive \(x_i\) doubles. On \(S_n>1\) the sum of expectations is controlled by \(\sum A_n^2\). There are at most \(18Kn\) filler slots per epoch and \(e_{n/2}=2a/n\), so the previous winners cost \(O_K(a)\) in total, including initialization.

Every fresh arm has \(h_i\le n^{7/8}\), thus \(x_i\le C(n^{7/8}+S_{n/2})\) including initialization. Rounding group sizes up therefore costs at most \(C_K a\sum_n(n^{-1/8}+A_{n/2}/n)=O_K(a)\). The remaining probes cost at most \(9a\sum_i x_i/(1+h_i)^{3/2}\) in an epoch. For each arm
\[
 \frac{x_i}{(1+h_i)^{3/2}}
 \le C\left(\frac{x_i}{(1+x_i)^{3/2}}+S_{n/2}^2\right).
\]
For bounded \(x_i\) the first term suffices, as also when \(h_i\ge x_i/4\). Otherwise the lower estimate on \(h_i\) forces \(S_{n/2}\ge c x_i\). The first term sums dyadically by geometric tails at zero and infinity, and the second sums in expectation. This costs \(O_K(a)\). Finally the number of calibration epochs started by \(N\) is \(O(1+\log\log(e+N))\), with at most \(9K\) paid probes each. This proves the lemma.

At normalized input \(V=Q/(4\alpha)^2\), multiply by \(4\alpha\) to obtain exactly the required safe-run order. Applying the same policy without rescaling up to the first diagnostic switch gives the initial order. Neither expense depends on the planning period \(L\).
