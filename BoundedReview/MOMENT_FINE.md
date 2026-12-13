# Ordinary play with an \(L^r\) variance budget

**Working brief.** Can a fine policy on a mean interval of width \(w\) keep its leading exploration cost proportional to \(w\) when the total predictable variance is bounded only in \(L^r\)? For fixed arms and fixed \(r>1\), the answer is yes. A constant probe hazard until a quota is reached controls the selected variance after predictable truncation. Optimizing the truncation gives an error moment above two. A shallower allocation rule than the one in [the hard-cap proof](CONDITIONAL_FIXED.md) then keeps the normalized excess in a moment above one, enough to sum all fixed gaps. The essential check at a restart is to charge the actual conditional moment on that history. A uniform bound on conditional remaining budgets would be unjustified.

## Result

Let \(K\) be fixed and \(1<r<\infty\). At each round, given the pre-action history, the reward vector has fixed conditional means \(\mu_i\), maximal conditional coordinate variance \(v_t\), and is independent of the fresh action coin. Its law may adapt to the public past. The means have diameter at most a supplied \(w>0\). Write \(V=\sum_{t\le T}v_t\) and suppose \(\|V\|_r\le Q\). The policy below, with scale \(a=\max(w,\sqrt Q)\), achieves
\[
 \mathbb E\sum_{t\le T}(\max_i\mu_i-\mu_{I_t})
 \le C_{K,r}\left[w(1+\log\log(e+T))+\sqrt Q\right].
 \tag{1}
\]
The constant is independent of \(w,Q,T\) and the individual gaps. The case \(w=0\) costs zero. The proof does not bound observations by \(w\) or require their range to shrink with \(w\).

More generally, let \(\mathcal H\) be the starting history of one run, possibly after a stopping time, let \(V_R\) count only the variance in its slots, and put \(Q_{\mathcal H}=(\mathbb E[V_R^r\mid\mathcal H])^{1/r}\). Use any scale \(a\ge w\) fixed at the start. For some \(1<\gamma<r\) the conditional expected cumulative gap in that run is at most
\[
 C_{K,r}\left[w(1+\log\log(e+T))
       +a\left(1+(Q_{\mathcal H}/a^2)^\gamma\right)\right].
 \tag{2}
\]
Here \(T\) is a deterministic upper bound on the number of run slots. The arm set can be chosen at the start and gaps are relative to its own best arm. The policy does not use \(Q_{\mathcal H}\). For deterministic \(a,w\) and any \(\mathcal H\)-measurable entry event \(A\) on which the width condition holds, multiplying (2) by \(\mathbf1_A\) and averaging charges the term involving \(Q_{\mathcal H}\) at most
\[
 C_{K,r}a^{1-2\gamma}\Pr(A)^{1-\gamma/r}
     \big(\mathbb E[\mathbf1_A V_R^r]\big)^{\gamma/r}.
 \tag{3}
\]
This follows by Hölder and the tower property. In particular (1) follows at the initial start. A bound on the unconditional moment alone need not give \(Q_{\mathcal H}\le Q\).

## Sampling and truncation

Work throughout conditional on \(\mathcal H\), using \(\Pr_{\mathcal H},\mathbb E_{\mathcal H},\|\cdot\|_{u,\mathcal H}\) for this law. Further conditioning at group or batch starts will be explicit. The run can pause between slots, provided each next slot is designated before its fresh action randomization and the conditional law hypotheses hold in those pre-action histories. After a horizon or adaptive end, extend the run with deterministic observations equal to the true means and fresh action coins. This only increases cumulative gaps and leaves \(V_R\) unchanged. It avoids conditioning on any future continuation decision.

At a group start fix a target \(i\), filler \(f\), and quota \(1\le m\le n\). If \(i\ne f\), propose \(i\) at each slot with fresh probability \(m/n\), using \(f\) otherwise. Stop probing at the \(m\)-th success. Pad with filler to at least \(n\) slots if needed. Use the average \(G\) of the \(m\) probes. The group length is at most \(n\) plus the waiting time for \(m\) successes, hence its conditional expectation is at most \(2n\). When \(i=f\) simply play \(i\) for \(n\) slots and average all \(n\) observations. Charge \(m\) of those slots as probes and the rest as filler.

For analysis let \(q>0\) be fixed given \(\mathcal H\), and \(C_t\) be cumulative run variance through slot \(t\), including the current predictable \(v_t\). For \(i\ne f\) put
\[
 \widetilde G-\mu_i
 =m^{-1}\sum_{t\ {\rm in\ group}}
 \mathbf1_{\{C_t\le q\}}B_t(X_{ti}-\mu_i)
\]
where \(B_t\) indicates a probe. Given the group start, the second moment of this centered sum is at most
\[
 m^{-2}\mathbb E\left[\sum_{t\ {\rm in\ group}}
 \mathbf1_{\{C_t\le q\}}(m/n)v_t\ \middle|\ {\rm group\ start}\right]
 \le q/(nm).
\]
Indeed the increments are orthogonal martingale differences, group membership and truncation are predictable, and the conditional probe probability is at most \(m/n\). One may first stop at a deterministic slot count and use Fatou, since the group ends almost surely. For \(i=f\) the analogous bound is \(q/n^2\). On \(V_R\le q\), every such truncated estimate equals its actual counterpart. The groups, actions and estimates used to set later quotas always follow the actual process.

Choose
\[
 d=\min(3,r+1),\quad b=1+d/(2r),\quad
 L=\lfloor d/(2-b)\rfloor+1,\quad g=2L-1.
\]
Thus \(2<d<2r,\ br>d,\ (2-b)L>d\). A batch estimate \(Y\) is the median of \(g\) successive group averages with the same \(i,n,m,f\), all fixed at batch start. Define \(s=\max(1,\sqrt{Q_{\mathcal H}}/a)\). For \(z\ge1\) take \(q=a^2s^2 z^b\). Then
\[
 \Pr_{\mathcal H}\!\left\{\frac{\sqrt{nm}|Y-\mu_i|}{as}>z\right\}
 \le z^{-br}+\binom{g}{L} z^{-(2-b)L}.
 \tag{4}
\]
The first term bounds \(\Pr_{\mathcal H}(V_R>q)\). For the second, conditional Chebyshev at each group start bounds its truncated error probability at threshold \(asz/\sqrt{nm}\) by \(z^{b-2}\). For any specified \(L\) groups iterate that conditional bound in time order, then take a union. The truncated errors of completed groups are measurable in the histories used here, even though \(v_t\) need not be known to the algorithm. No independence across groups or conditioning on the terminal variance event is used.

Integrating (4) yields
\[
 \left\|\sqrt{nm}|Y-\mu_i|/a\right\|_{d,\mathcal H}
 \le C_r s .
 \tag{5}
\]
This includes random quotas fixed before the first group. For a skipped batch define the normalized error in (5) as zero. Only the original run-start conditioning is used in (5).

## Policy

Set
\[
 \alpha=\tfrac34-\tfrac1{2d},\quad
 p=d(1-\alpha),\quad \gamma=\frac{1}{2(1-\alpha)},\quad
 \beta=\tfrac12(1+1/(2\alpha)),\quad
 c=\frac{1}{2(1-\alpha\beta)}.
\]
In particular \(1/2<\alpha<1-1/d,\ p>1,\ 1<\gamma<d/2<r,\ \beta<1,\ \alpha\beta>1/2,\ c>1\).

Use dyadic epochs \(n=1,2,4,\ldots\) and let \(e_n=a/n\). The filler throughout each epoch is the previous winner, initially any arm.

* At \(n=1\) and distinct indices \(n=2^{\lceil c^j\rceil}\) for integers \(j\ge0\), take one batch estimate per arm with quota \(m=1\). Cache these medians \(D_i\) until the next calibration.
* In every epoch compute \(h_i=(\max_lY^-_l-Y^-_i)/e_n\) from the preceding epoch's estimates, initially all equal. If \(h_i>H=n^\beta\), set \(Y_i=D_i\) and skip the regular batch for \(i\). Otherwise take a fresh regular batch with quota \(m_i=\lceil n/(1+h_i)^{2\alpha}\rceil\) and set \(Y_i\) to its median.
* Choose a maximizer of \(Y_i\) as the next winner with deterministic tie breaking.

At least one regular batch is fresh. Since every group consumes at least \(n\) slots, an epoch started through \(T\) has \(n\le T\). The expected epoch length given its start is at most \(4gKn\), by the group bound and iteration. We may charge the complete extended epochs with \(n\le T\) to bound the actual cost.

## Error recursion

Put \(\Delta_i=\max_j\mu_j-\mu_i,\ x_i=\Delta_i/e_n,\ \eta=1/100\), and
\[
 S_n=\max_i (|Y_i-\mu_i|/e_n-\eta x_i)_+,\qquad
 A_n=\|S_n\|_{p,\mathcal H},\qquad S_{1/2}=A_{1/2}=0.
\]
For \(n>1\), comparison with a true maximizer and the bound on each previous error give
\[
 (1-\eta)x_i-4S_{n/2}\le h_i\le (1+\eta)x_i+4S_{n/2}.
 \tag{6}
\]
Indeed the previous maximum is within \(2e_n S_{n/2}\) of the true maximum. Initially \(h_i=0,\ x_i\le1\).

For a fresh estimate let \(Z_i=|Y_i-\mu_i|/[e_n(1+h_i)^\alpha]\), and take \(Z_i=0\) on a skip. Equation (5) and the quota give \(\|Z_i\|_{d,\mathcal H}\le C_r s\). By (6) and Young's inequality the fresh excess is bounded by
\[
 C Z_i(1+S_{n/2})^\alpha+C_\eta Z_i^{1/(1-\alpha)} .
\]
Its \(p\)-norm is bounded by \(C_r[s(1+A_{n/2})^\alpha+s^{1/(1-\alpha)}]\), using Hölder with \(1/p=1/d+\alpha/p\). In particular no conditional moment bound at the regular batch start was assumed.

Let \(n'\) be the latest calibration epoch. The calendar gives \(n'\ge n^{1/c}/2\), so \(W_i=|D_i-\mu_i|/e_n\) satisfies
\[
 \|W_i\|_{d,\mathcal H}\le C_r s\,n/\sqrt{n'}
 \le C_r s\, n^{\alpha\beta}=C_r s H^\alpha.
\]
When \(x_i\ge H/2\), the cached excess is bounded by \(C_\eta(W_i/H^\alpha)^{1/(1-\alpha)}\), by considering \(W_i>\eta H/2\). When \(x_i<H/2\), skipping forces \(S_{n/2}\ge c_0H\) for a numerical \(c_0>0\) by (6). Thus in this case the contribution is at most \(C W_i(S_{n/2}/H)^\alpha\). Their \(p\)-norms are bounded respectively by \(C_r s^{1/(1-\alpha)}\) and \(C_r s A_{n/2}^\alpha\). This includes arbitrary dependence of the cache and regular estimates.

Write \(B=s^{1/(1-\alpha)}\ge1\). Combining over arms yields
\[
 A_n\le C_{K,r}\big[B+s(1+A_{n/2})^\alpha\big],
 \qquad \sup_n A_n\le C'_{K,r}B .
\]
For the second bound divide by \(B\), use \(s B^\alpha=B\), and induct with a sufficiently large constant since \(\alpha<1\).

## Cost

For any fixed positive gap, \(x_i=n\Delta_i/a\) doubles. Splitting dyadic sums at \(B\) and at one respectively gives
\[
 \sum_n x_i\min(1,(B/x_i)^p)\le C_p B,\qquad
 \sum_n x_i/(1+x_i)^{2\alpha}\le C_\alpha .
 \tag{7}
\]
Zero gaps incur no cost.

**Filler.** If \(i\) wins then \((1-\eta)x_i\le2 S_n\). Markov and the first bound of (7) give \(\sum_n x_i\Pr_{\mathcal H}(i\text{ wins at }n)\le C_{K,r}B\). Given the history through that win, the next epoch has expected length at most \(8gKn\). Its filler cost is thus bounded in expectation by charging \(8gKa x_i\) per such win. Including initialization, all filler costs \(O_{K,r}(a B)\).

**Regular probes.** The unrounded charge per fresh arm is \(ga x_i/(1+h_i)^{2\alpha}\). If \(x_i\le1\) or \(h_i\ge x_i/4\), sum by the second inequality of (7). Otherwise (6) forces \(S_{n/2}\ge c_1 x_i\) for a numerical \(c_1>0\), and the first inequality of (7) bounds the expected sum by \(O_{K,r}(a B)\). Rounding adds at most \(ga x_i/n\) on a fresh arm, where (6) implies \(x_i\le C(n^\beta+S_{n/2})\), also true at initialization. The expected sum is \(O_{K,r}(a B)\) because \(\sum_n(n^{\beta-1}+B/n)=O_r(B)\) on the dyadic calendar.

**Calibrations.** Each costs at most \(gKw\) in probes. At most \(C_r(1+\log\log(e+T))\) such epochs start. Adding all costs proves (2), since \(B=\max(1,(Q_{\mathcal H}/a^2)^\gamma)\).

For fixed \(K,r,Q\), (1) makes the coefficient of \(\log\log T\) at most \(C_{K,r}w\), uniformly even for varying \(w\). Constants can become large as \(r\downarrow1\). At \(r=1\) this proof loses the slack needed simultaneously for \(2\alpha>1\) and \(p>1\).

## Many disjoint runs

Suppose \(A_j\) is the event that run \(j\) starts and its selected arm set has diameter at most \(w\). This is start-measurable for each fixed truth, even if the policy cannot test it. Count regret within that set on \(A_j\). Let \(M\ge1\) bound \(\sum_j\Pr(A_j)\), and assume the runs use disjoint sets of slots, possibly interleaved. Then
\[
 \sum_j\mathbb E[\mathbf1_{A_j} V_{R_j}^r]\le\mathbb E V^r\le Q^r.
\]
Summing (3) by Hölder over \(j\) bounds the total conditional-moment charge by \(C_{K,r}a^{1-2\gamma} M^{1-\gamma/r} Q^\gamma\). Choose \(a=\max(w,\sqrt Q M^{-1/(2r)})\) for every run. The charge is at most \(C_{K,r} M a\), so summing all terms gives the bound
\[
 C_{K,r}\left[ M w(1+\log\log(e+T))+\sqrt Q\,M^{1-1/(2r)}\right].
\]
In particular for fixed \(K,r,Q\), \(M=O(\log\log T)\) and \(w=o(1/\log\log T)\) suffice for \(o(\log\log T)\) total cost on these events. Any loss from excluding a true best arm, or from runs on which the diameter condition fails, needs a separate estimate.
