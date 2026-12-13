# One cloud policy for all noise budgets

**Question.** Can the optimal deterministic cost of adaptation in [the cloud audit](CLOUD_AUDIT.md) hold simultaneously with the correct large-noise rate? **Yes.** The spatial search below charges estimation mistakes to actual batch lengths. A finite-arm phase must stop if its own penalty grows too large, since the finite-arm noise bound can exceed the spatial bound. The restart handles this transition without any variance input.

## Result

Use the known cloud, fixed Matérn geometry, norm bound \(B\), size \(2\le N\le T\), and \(p=m/\nu>0\) of [the cloud lower bound](CLOUD_LOWER.md). Take \(0<B\le 1\) for convenience. A larger fixed bound can be handled by scaling observations and means about \(1/2\) by a fixed constant. For bounded observations in \([0,1]\) assume fixed conditional coordinate means \(\mu_i\), with the learner's fresh action draw independent of the current vector given the history. Write
\[
 Q=\sum_t\mathbb E\max_i\operatorname{Var}_{t-1}(Y_{ti}),\quad
 e=B^{p/(p+2)}(Q/T^2)^{1/(p+2)},\quad
 F=\min(TB,\sqrt{NQ},Te).
\]
This includes the independent time vectors with changing laws of the question. Define
\[
 S=\min\{N,(BT)^{p/(p+1)}\},\quad b=B S^{-1/p},\quad L=Tb/S\ge1,\quad H(x)=1+\log_+x.
\]
One policy knowing \(B,T\) and the geometry, without knowing \(Q\), satisfies
\[
       \mathbb E R_T\lesssim \min\{TB,\ S H(L)+F\}.                    \tag{1}
\]
Constants depend only on the fixed geometry and smoothness. If \(BT<1\) any policy suffices by oscillation, so take \(S\ge1\). As \(BT\to\infty\), (1) at \(Q=0\) attains the order forced by the two-budget lower bound in [the audit](CLOUD_AUDIT.md) since (1) at \(Q_*=(c_0/8)Tb\) is \(O(S\sqrt L)\). For every cap \(0\le q\le T/4\) in this limit, the worst regret over clouds and instances of any policy meeting that noisy guarantee is at least of order \(S H(L)+F(q)\). Indeed deterministic instances belong to every cap, and [the packing lower bound](CLOUD_LOWER.md) independently forces the term \(F(q)\). Here the lower constant may depend on the fixed constant in the noisy guarantee. This argument does not imply the same lower bound with the actual variance constrained to equal a prescribed positive number.

## 1. Estimating a list at unknown cost

For the unconditional duration bound, take M and u deterministic at each possible stage index, as ensured by padding. An estimation stage starts with a list of \(M\) labels, possibly copies, a filler site and an accuracy \(0<u\le1\). All are fixed by the history at entry. The stage tries fresh sample sizes \(n=1,2,4,\ldots\). If \(k>0\) labels remain unresolved, write \(r=k/M\) and use
\[
 D=\lceil Mn r^{3/4}\rceil.
\]
If \(D\) exceeds the remaining horizon, play the filler until the end and terminate the entire procedure. Otherwise set \(z=1+\log(T/D)\) and give each unresolved label \(n\) fresh consecutive observations in fixed order, filling spare slots with the filler. For a label let \(\bar Y\) be its new sample average and \(W=\sum(Y-\bar Y)^2\) over those calls. Resolve that label with estimate \(\bar Y\) if
\[
                  nu\ge 16z,\qquad W\le (nu)^2/(64z).             \tag{2}
\]
Ignore its earlier observations. Repeat until every label resolves. All fillers are ignored. Call \(D_{\rm st}\) the sum of performed batch lengths, excluding the final unaffordable batch and its horizon fill. Use zero for absent stages, missing estimates and their errors. The same convention applies to completed-stage quantities on interruption.

**Accuracy.** For each fixed list position i with estimation error \(E_i=|\bar Y-\mu_i|\), conditional on the starting history,
\[
 \mathbb E[(E_i-u)_+^s\mid\text{start}]
 \le C_s u^s\,\mathbb E[D_{\rm st}/T\mid\text{start}],\qquad s=1,8.   \tag{3}
\]
Indeed, in a performed batch put \(A=\sum(Y-\mu_i)\). For \(0<\lambda\le1/2\) the inequality \(\exp(x-x^2)\le1+x\) for \(|x|\le1/2\) and conditional mean stationarity bound the expected exponential of
\(\pm\lambda A-\lambda^2\sum(Y-\mu_i)^2\) by one given batch entry. Since \(\sum(Y-\mu_i)^2=W+A^2/n\) and \(|A|\le n\), except with probability \(2\exp(-h)\),
\[
                         |A|\le2\lambda W+2h/\lambda.
\]
When \(nu\ge16z\), use \(\lambda=8z/(nu)\), \(h=vz\), \(v\ge1\). The chance of acceptance with \(E_i>vu\) is at most \(2\exp(-vz)\) by (2). Integrate this tail and sum over attempted batches for label i. Their lengths are predictable at batch entry and \(\exp(-z)=D/(T\exp(1))\). This proves (3), including with an indicator of stage completion, and gives \(\|E_i\|_8\lesssim u\). No conditioning on future completion is used.

**Duration and selected gaps.** Let \(r_n\) be the fraction unresolved when planning batch n, including a last unaffordable attempt. Set it to zero when that batch is never planned. For \(\lambda_0=21/32\) one has
\[
 \sum_{n\ \rm dyadic} Mn(\mathbb E r_n)^{\lambda_0}
 \lesssim \frac{M H(Tu/M)+\sqrt{MQ\,H(Tu/\sqrt{MQ})}}{u}
 =M n_*.                                                         \tag{4}
\]
Here and below a variance term vanishes when \(Q=0\). Use unconditional expectations even when the stage is reached at a random time. The expectation of the sum of W in batch n, counted as zero unless performed, is at most Q. In fact \(W\le\sum(Y-\mu_i)^2\), and the indicators of these probes are predictable, so the sum is bounded in expectation by the full variance budget. Let \(n=v n_*\), \(v\ge1\). If \(r_n\le v^{-2}\) or batch n is unaffordable, then \(r_{2n}\le v^{-2}\). Otherwise
\[
 z\le H(T/(Mn))+(3/2)\log v.
\]
The H term is bounded by \(H(Tu/M)\), and also by \(H(Tu/\sqrt{MQ})\) when \(Q>0\). For v above a numerical constant, \(nu\ge16z\). Each label still unresolved after this batch then has \(W>(nu)^2/(64z)\). Consequently
\[
 \mathbb E r_{2n}\le v^{-2}+
 C\frac{Q[H(Tu/\sqrt{MQ})+\log v]}{Mn^2u^2}
 \lesssim (1+\log v)v^{-2}.
\]
For smaller v use the trivial bound. The dyadic sum proves (4) since \(2\lambda_0>1\). The left side controls \(\mathbb E D_{\rm st}\) by concavity.

The following cost form allows the expensive labels to depend on earlier noisy observations. At entry give each label a nonnegative charge \(c_i\), with filler charge \(c_f\). Put \(V=(M^{-1}\sum_i c_i^8)^{1/8}\), and assume \(\|V\|_8+\|c_f\|_8\le C a\) unconditionally, counting zero when absent. Each planned batch, including the final horizon fill in case of interruption, costs at most
\[
             Mn r_n^{7/8}V+D c_f\le D(V+c_f).                     \tag{5}
\]
This is Hölder over the unresolved positions. Taking expectations in the first expression and using Hölder again gives at most \(C a Mn(\mathbb E r_n)^{21/32}\), since \(D\le 2Mn r_n^{3/4}\) whenever planned and \(\|r_n^{3/4}\|_{8/7}\le(\mathbb E r_n)^{3/4}\). Thus its entire stage costs \(O(a M n_*)\) in expectation. The last inequality of (5) will also control very fine spatial levels, even if Q is large.

## 2. A pass through spatial levels

A pass starts at any time, ignores all past observations, and has a chosen cutoff \(g\le B\). Use \(a_j=B2^{-\nu j}\), \(J=\max\{j:a_j\ge g\}\) and \(M_j\asymp(B/a_j)^p\) a power of two bounding the occupied ambient dyadic cell count. We use only the deterministic local interpolation estimate from [the known-budget construction, §1](CLOUD_UPPER.md). In any nonempty subset of one cell a bounded number of fixed polynomial pivots gives a fit with sup error at most
\[
                  A a_j+C\max_{\rm pivots}|\widehat\mu-\mu|.
\]
Constants are reproduced. Pivots are chosen on the current subset before its batch. All stages at level j use as filler the preceding level's reference, arbitrary at the root.

* Initially all sites are active. At level j fit each active cell on its active sites. Estimate all pivots together by §1 at tolerance \(a_j\), with the list padded to a fixed constant times \(M_j\) by copies of the filler. Let \(P(i)\) denote the fit.
* Take one fitted maximizer per active cell. Pad to \(M_j\) by copies of the filler, which is always active. At halving stage \(\ell=0,\ldots,\log_2 M_j\), estimate the \(k=M_j2^{-\ell}\) remaining labels afresh by §1 at tolerance \(u_\ell=a_j2^{-\ell/4}\). Keep the top half by these scores. At one label return its site y and fresh score F′.
* Keep y and every active i with \(P(i)\ge F'-K a_j\) for a sufficiently large fixed K. Pass these survivors to the next level, or return them together with y at J. Break ties deterministically.

All analysis below uses the global gaps \(\Delta_i=\mu_*-\mu_i\). The symbol e denotes the noise scale in (1).

### Shared losses from elimination

Let \(D_j\) be the total length of performed estimation batches at level j, excluding any final horizon fill, and take it zero if absent. There are increasing nonnegative analytical charges \(G_j\), starting with \(G_{-1}=0\), such that on level completion
\[
 \begin{split}
 \min_{i\ \rm surviving}\Delta_i&\le G_j,\\
 \Delta_y&\le G_j+C a_j,\\
 \Delta_i&\le G_j+C a_j+Z_U\quad(i\text{ surviving in cell }U),\\
 T\mathbb E(G_j-G_{j-1})&\le C a_j\mathbb E D_j,\\
 \|Z_U\|_8&\le C a_j\qquad(\text{each fixed cell }U).
 \end{split}                                                      \tag{6}
\]
Keep G unchanged on interruption. The last two estimates are unconditional.

For the proof let x be a true best active site at entry, with gap \(\delta\le G_{j-1}\). The fit error in cell U is at most \(A' a_j+Z_U\) for \(Z_U=C\sum_{\rm pivots\ in\ U}(E_i-a_j)_+\), zero if empty. The position of x's cell is fixed at entry, so (3) controls both \(\mathbb E Z_{U_x}\) by \(C a_j\mathbb E D_j/T\) and every fixed cell's eighth moment as in (6). The candidate in x's cell loses at most \(2A'a_j+2Z_{U_x}\) relative to x.

At each halving stage follow a true best current label h chosen for analysis before measurement. The true drop, if h is discarded, is at most \(E_h+2k^{-1}\sum_i E_i\), by comparing to a survivor with error no larger than the surviving average. Include the final label's score error in the same bound. Therefore the drop across the whole tournament plus \(|F'-\mu_y|\) is at most \(C a_j+U_j\), with
\[
 U_j=\sum_\ell[(E_h-u_\ell)_++2k^{-1}\sum_i(E_i-u_\ell)_+],\qquad
 \mathbb E U_j\le C a_j\mathbb E D_j/T.
\]
The latter follows from (3) given each stage's entering list. In particular
\[
 \Delta_y\le\delta+C a_j+2Z_{U_x}+U_j,\qquad
 F'\le\mu_x+a_j+U_j .
\]
If x fails the cut then \(Z_{U_x}+U_j\ge a_j\) for \(K>A'+2\). Taking \(G_j-G_{j-1}=C'(Z_{U_x}+U_j)\) on completion covers the entire drop in the best survivor in that case. The reverse inequality \(F'\ge\mu_y-a_j-U_j\) gives the remaining active-site bound in (6) after enlarging \(C'\). This construction charges no maximum of the fit errors over cells.

### Probe costs, including selection inside the tournament

At level j charge the adjusted gap \(c_i=(\Delta_i-G_{j-1})_+\). The omitted part across all levels is at most \(T G_J\). The filler charge is \(O(a_j)\) by (6), or by oscillation at the root. For a fixed cell, the maximum adjusted gap of its entrants has eighth norm \(O(a_j)\), since it has one fixed parent. Thus the initial pivot list and initial candidate list both have \(\|V\|_8\lesssim a_j\) in the notation of (5), with zeros for absent lists.

This estimate remains true even of the maximum of V over all halving stages in the level. On a completed halving step, pair each kept label i with one discarded label h. Score order gives \(c_i\le c_h+E_i+E_h\). Duplicate the kept list into the old list's positions and apply the normalized eighth norm. The next V is at most
\[
                 V+2(k^{-1}\sum_i E_i^8)^{1/8}.
\]
The increment bound has eighth norm \(O(u_\ell)\) by (3), and these tolerances are summable. This proves the asserted maximum estimate, including for interrupted runs.

Consequently the sum of expected adjusted costs and \(a_j\mathbb E D_j\) at level j is at most
\[
 C\min\left\{Ta_j,\ M_j H(Ta_j/M_j)
               +\sqrt{M_j Q\,H(Ta_j/\sqrt{M_jQ})}\right\}.         \tag{7}
\]
The first bound follows from (5) and the maximum estimate, using at most T actual slots in this level, including any final horizon fill charged directly at the filler rate. For the second apply (4)–(5) first to the fit, then with \(M=k\), \(u=u_\ell\) for each halving stage. Up to constants the two outside factors become \(M_j2^{-3\ell/4}\) and \(\sqrt{M_j Q}\,2^{-\ell/4}\), with the H arguments enlarged by factors \(2^{3\ell/4}\) and \(2^{\ell/4}\), respectively. Geometric sums prove (7). For a final unaffordable attempt the second bound counts its full planned length at filler cost, already covered by (4)–(5).

### Summing the pass

Write \(M_g=(B/g)^p\). Let \(C_g\) bound the pass's expected regret plus \(T\mathbb E G_J\). By (6)–(7) one may use
\[
 C_g\lesssim M_g H(Tg/M_g)+
 \begin{cases}
 \sqrt{M_gQ\,H(Tg/\sqrt{M_gQ})},& e<g,\\
 Te,& e\ge g .
 \end{cases}                                                     \tag{8}
\]
In fact \(M_j\asymp M_g(g/a_j)^p\), so the first sum is geometric with at most linear growth in the logarithm going backwards. The variance sum for \(e<g\) has the same property with exponent \(p/2\). For \(e\ge g\), use the horizon term in (7) on \(a_j\le e\), and sum the variance bound above e by \(\sqrt{Q(B/e)^p}=Te\). These calculations hold for every fixed \(p>0\). On success, a commitment to y costs at most an additional \(T\mathbb E G_J+C Tg\). For a prescribed \(g>B\) skip the pass, keep all sites, take \(G_J=0\), and use any reference. The gap bounds then hold by oscillation.

## 3. A stopped finite-arm phase with tunable smoothing

Use [the weighted optimistic policy](WEIGHTED.md) with exponent \(1/2\), list size N and losses \(1-Y\). In the notation there write \(\mathcal B=2(\sqrt N-1)\) for the regularizer constant, to distinguish it from the norm bound. The current penalty \(X=\mathcal B\beta\) starts at one. At the end of each round, for the played position with probability x, observed loss l and current predictor m, its update is
\[
 w=\min(\beta,2/\sqrt x),\qquad X_{\rm next}^2=X^2+\mathcal B w(l-m)^2.
\]
The predictor remains the weighted empirical mean on that label as in the linked policy. Stop the phase at horizon or after the first update with \(X\ge Tb\). Use this only when \(S=N\), so \(Tb=NL\ge2\).

There is a useful refinement of the weighted proof. Write \(X_f\) for the terminal X. For one label write \(W_j=\sum_{h\le j}w_h\) over its visits. On visits with \(w_j/W_j\le1/2\), the weighted prediction loss \(w_j(l_j-m_j)^2\) is at most twice the increase of the minimized weighted sum of squares, by completing the square. At the other visits, the successive \(W_j\) more than double and the last one is at most \(2X_f/\mathcal B\). Their total loss is at most \(4X_f/\mathcal B\), since the loss and predictor are in \([0,1]\). Thus, with \(a_i=1-\mu_i\) on the list,
\[
 X_f^2\le1+2\mathcal B\sum_t w_t(l_t-a_{I_t})^2+4NX_f.
\]
The expected weighted variance sum is at most \(2\sqrt N Q\) by conditioning before each fresh draw. This uses the global budget even when the list is random and the phase is stopped. Solving the quadratic before taking expectation and using \(X_{\rm next}\le\sqrt2 X\) gives
\[
                \mathbb E X_f\lesssim\min\{Tb,N+\sqrt{NQ}\}.       \tag{9}
\]
Use \(X_f=1\) for an absent phase. This refinement removes the logarithm in the prediction part of the finite-arm bound.

For any fixed \(0<\eta\le1\) smooth the best list position by uniform mass \(\eta\). Write \(\delta\) and \(\bar\Delta\) for the best and average global gaps in the list. The phase's expected regret is at most
\[
 T\mathbb E\delta+\eta T\mathbb E\bar\Delta
       +2N\log(1/\eta)+C\mathbb E X_f.                            \tag{10}
\]
Here the list gaps are zero for absent phases. Indeed the pathwise stability and potential inequalities of [WEIGHTED](WEIGHTED.md) apply at every stopped length. The smoothed comparator's barrier cost is at most \(2N\log(1/\eta)\) and its Tsallis cost at most \(X_f\). The comparator can depend on the list at phase entry. Each played-round indicator is predictable before its action draw, so conditional unbiasedness suffices when taking expectations. These arguments permit repeated labels.

## 4. Combining the pieces

If \(e\ge B\), oscillation proves (1) for any policy, since then \(\sqrt{NQ}\ge TB\). The following analysis can assume \(e<B\). The algorithm never uses e.

**Dense case \(S<N\).** Run the spatial pass to \(g=b\) and commit to y on success. More generally this routine, denoted the fallback, works for either S and has expected regret
\[
                            O(Tb+Te)                              \tag{11}
\]
even on a shorter suffix with the original T in all tests. Indeed \(M_b=S\), \(S H(L)\lesssim Tb\), and for \(e<b\) the variance term in (8) is at most \(C Tb\) by boundedness of \(x\sqrt{H(1/x)}\) on \((0,1]\) with \(x=\sqrt{S Q}/(Tb)\le1\). The case \(e\ge b\) is immediate. For \(S<N\), \(Tb=S\). If \(e\le b\), (11) suffices. Otherwise \(\sqrt{NQ}\ge Te\) and \(F=Te\).

**Finite case \(S=N\).** Set \(A=H(L)\) and use the following policy.

1. Run the spatial pass to \(g=b A^{1/p}\), skipping it if \(g>B\).
2. On success form a list of N labels by replacing each eliminated label by a copy of the final reference y. Run the stopped weighted policy of §3.
3. If the threshold is crossed with time left, discard everything and run the fallback to b on the remaining suffix. All tests throughout use the original horizon T.

First, the pass's expected regret plus \(T\mathbb E G_J\) satisfies
\[
                         C_g\lesssim NA+F .                         \tag{12}
\]
When it runs, \(M_g=N/A\) and \(Tg/M_g=L A^{1+1/p}\), so the deterministic term of (8) is \(O_p(N)\). For \(e\ge g\) we have \(F=Te\). If \(b\le e<g\), then \(F=Te\) as well and
\[
 \frac{\sqrt{M_gQ\,H(Tg/\sqrt{M_gQ})}}{Te}
      =(e/g)^{p/2}\sqrt{H((g/e)^{1+p/2})}\lesssim_p1.
\]
For \(0<e<b\), write \(v=\sqrt{Q/N}\), so \(F=Nv\), \(v<L\). The variance term in (8) divided by N is
\[
 v\sqrt{H(L A^{1/p+1/2}/v)/A}
       \lesssim_p v+v\sqrt{\log_+(1/v)}\lesssim_p v+1.
\]
This is why the initial spatial cutoff is slightly coarser than b.

For (10) take \(\eta=N/(Tg)\le1\) in the analysis. We have \(\delta\le G_J\), and \(\mathbb E\bar\Delta\le\mathbb E G_J+C g\) by (6) applied to each fixed original site and to the reference y. This remains valid for a skipped pass by oscillation. Smoothing therefore costs at most \(T\mathbb E G_J+O(N)\), and the barrier costs \(O_p(NA)\). Finally (9) is \(O(N+F)\) because either \(F=\sqrt{NQ}\) or \(F=Te\ge Tb\). This proves the desired phase cost. Simply running a finite-arm algorithm without the stop would leave \(\sqrt{NQ}\), which can be much larger than \(Te\).

For the restart let P be its probability. By (9),
\[
                    P\lesssim\min\{1,(N+\sqrt{NQ})/(Tb)\}.
\]
With exogenous independent time vectors the suffix budget is still at most Q conditional on its starting history, and (11) finishes the proof. For predictable laws under an expected variance budget, the conditional expected suffix budget given the restart event is at most \(Q/P\) when \(P>0\). This conditioning preserves the future conditional mean property because restart is known at the suffix start. Equivalently condition on each starting history and apply Jensen to (11) over the event. The resulting unconditional charge is at most
\[
                    C[Tb\,P+Te\,P^{1-1/(p+2)}].
\]
For \(e\ge b\) this is \(O(Te)\). For \(e<b\), let \(x=\sqrt{NQ}/(Tb)<1\) and \(y=\min(1,(N+\sqrt{NQ})/(Tb))\). Then \(x\le y\), \(P\lesssim y\), and \(e/b=x^{2/(p+2)}\). Thus the charge is at most \(C Tb[y+y^{1+1/(p+2)}]\lesssim N+\sqrt{NQ}\). This proves (1).

## 5. A smaller variance quantity in the upper bound

Write \(v_t(i)\) for the conditional variance at the site corresponding to position i. In (1) one may replace Q in the **upper** bound by the following policy-dependent quantity
\[
 Q_{\rm eff}=\mathbb E\left[
 \sum_{t\ {\rm spatial\ probe}}v_t(I_t)
 +\sum_{t\ {\rm weighted}}\frac1{2\sqrt N}
       \sum_i p_{ti}\min\{\beta_t,2/\sqrt{p_{ti}}\}\,v_t(i)\right],
 \qquad Q_{\rm eff}\le Q.
\]
Count the actual measurements from §1 in both spatial passes, including any padded estimates. Discarded fillers and calls after final commitment do not enter. The weighted coefficients are predictable and sum to at most one by Cauchy–Schwarz. The first term bounds every empirical-residual charge in (4). The second multiplied by \(2\sqrt N\) is exactly the expected weighted variance sum in (9). Conditional on a restart of probability P the suffix's expected spatial-probe variance is at most \(Q_{\rm eff}/P\), which is the only additional budget argument required. In particular when \(S<N\) the upper bound uses only the expected cumulative variance of the sites actually measured in spatial tests, even if the unqueried coordinates have much higher variances.

The result concerns a theoretical bound. It does not establish numerical competitiveness or priority. Neither exact tests for determinism nor any per-round variance data are needed.
