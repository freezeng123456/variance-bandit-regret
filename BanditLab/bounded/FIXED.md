# A matching horizon dependence for fixed arm count

Let independent reward vectors have coordinates in \([0,1]\), fixed means \(\mu_i\), and \(\sum_{t\le T}\max_i\operatorname{Var}(Y_{ti})\le Q\). The policy knows Q. It sees only the coordinate it plays. Coordinates of a vector may be dependent. For each fixed K the construction below gives
\[
 \mathbb E R_T\le C_K\left(K[1+\log\log(e+T/K)]+\sqrt{KQ}\right).             \tag{1}
\]
The constant is independent of T, Q and all gaps. In particular the result applies when Q grows or vanishes with T. The proof below uses a K-dependent moment bound and does not establish the conjectured universal constant.

Write \(a=\max(1,\sqrt{Q/K})\), \(\Delta_i=\max_j\mu_j-\mu_i\). An epoch certificate periodically removes large-gap arms to avoid paying for a fresh probe of each arm every doubling phase. Within the certified set, a separate stream of estimates controls small gaps. These estimates are carried through certificate changes.

## Sampling and a moment calculation

Use phases of lengths \(4rK\tau\), where \(\tau=1,2,4,\ldots\) and \(r=129\). A partial final phase uses the corresponding prefix. For analysis one may extend the reward sequence to the end of this phase with deterministic vectors of the true means. All probe counts, labels and the filler label for a phase are chosen before the phase begins. Assign their slots by an independent uniform permutation of all slots in the phase. The mean estimates below use only designated probe slots.

An estimate of one arm uses r disjoint groups of n slots each, taking the median of the r group averages. For error E, conditional on pre-phase history, we have
\[
 \Pr(|E|>x)\le\min\left(1,{r\choose h}
                \left(\frac{a^2}{\tau n x^2}\right)^h\right),
 \qquad h=(r+1)/2=65.                                               \tag{2}
\]
Indeed, condition on the permutation. A particular group has, by Chebyshev, failure probability at most the sum of its slot variance bounds divided by \(n^2x^2\). Failures in disjoint groups are independent given the permutation because they use distinct time vectors. For h specified groups, expand the product of these h sums. Each term contains h distinct uniformly sampled slots. The expected product of their variance bounds is at most the h-th power of their average bound by the elementary symmetric mean inequality. Alternatively, direct expansion bounds it by \(Q^h/(4rK\tau-h+1)^h\). There are \(n^h\) terms. Union over the choices of h bad groups gives (2). Thus for every fixed \(0<p<130\),
\[
            \mathbb E|E|^p\le C_p(a/\sqrt{\tau n})^p.              \tag{3}
\]
Using the small *average* variance in a phase is essential. Independent vectors make it legitimate to scatter the probes uniformly in time.

## Sparse certificates

At phases \(H_j=2^{2^{j+3}}\), \(j\ge0\), allocate an extra r probe slots to every arm and construct separate estimates with \(n=1\). Set \(c_j=aH_j^{-1/4}\). Use the arms within \(4c_j\) of the estimated maximum as the active set for phases \(2H_j\le\tau\le H_j^2=H_{j+1}\). Before the first certificate takes effect all arms are active.

Call a certificate good if all its errors are at most \(c_j\). Equation (2) bounds its failure probability by \(C K H_j^{-65/2}\). A good certificate includes every arm with \(\Delta_i\le2c_j\), and includes only arms with \(\Delta_i\le6c_j\). If consecutive certificates are good, their active sets are nested since \(6c_{j+1}\le2c_j\). Write \(S_\tau\) for the active set. For each phase the following conclusions fail jointly with probability at most \(C K\tau^{-16}\).
* The set contains a true optimizer and all its arms have \(\Delta_i\le6a\tau^{-1/8}\).
* The set is contained in the preceding active set, when there is one.

For the first assertion use \(\tau\le H_j^2\). The second assertion needs the earlier certificate only at \(\tau=2H_j\), when \(H_{j-1}=\sqrt{H_j}\). The initial phases obey the gap assertion deterministically. These statements concern pre-phase events, so no conditioning on future survival is necessary. The extra certificate slots cost at most \(C K[1+\log\log(e+T/K)]\).

## Adaptive probes and filler plays

At phase start let \(M_i\) be the preceding phase's ordinary estimate for active arm i, or zero if absent. Write
\[
 x_i=\tau\Delta_i/a,\qquad
 \hat x_i=(\tau/a)(\max_{j\in S_\tau} M_j-M_i),\qquad
 n_i=\left\lceil\frac{\tau}{(1+\hat x_i)^{3/2}}\right\rceil.
\]
Only \(\hat x_i,n_i\) are used by the policy. Allocate r groups of \(n_i\) slots to each active arm for its next ordinary estimate, denoted \(M'_i\). The counts fit since \(n_i\le\tau\). Fill every remaining slot with the current estimated maximizer among active arms, with fixed tie breaking.

Consider the scaled excess error at the start and end of the phase,
\[
 W_\tau=\max_{i\in S_\tau}[(\tau/a)|M_i-\mu_i|-x_i/4]_+,\qquad
 Z_\tau=\max_{i\in S_\tau}[(\tau/a)|M'_i-\mu_i|-x_i/4]_+.
\]
Whenever the active set includes an optimizer,
\[
            3x_i/4-2W_\tau\le\hat x_i\le5x_i/4+2W_\tau.          \tag{4}
\]
The lower bound compares to that optimizer. For the upper bound, every estimate is at most \(\max_j\mu_j+(a/\tau)W_\tau\).

We claim \(\sup_\tau\mathbb E W_\tau^4\le C K^4\). To see this, the conditional p-th moment of \(Y_i=(\tau/a)|M'_i-\mu_i|\) is at most \(C_p(1+x_i+W_\tau)^{3p/4}\) by (3) and (4). For \(x_i\le1+W_\tau\) use \(p=4\). For larger \(x_i\), use
\[
    \mathbb E(Y_i-x_i/4)_+^4
      \le (4/x_i)^{20}\mathbb E Y_i^{24}
      \le C x_i^{-2}.
\]
Thus the conditional fourth moment of \(Z_\tau\) is at most \(C K (1+W_\tau^3)\) when the optimizer is active. If it is absent use \(Z_\tau\le\tau/a\) and the certificate failure bound. Under nesting, \(W_{2\tau}\le2Z_\tau\). Otherwise \(W_{2\tau}\le2\tau/a\), and the same failure estimate at the next phase controls this contribution. Consequently
\[
   \mathbb E W_{2\tau}^4\le C K [1+(\mathbb E W_\tau^4)^{3/4}].
\]
Induction proves the claim since \(W_1\le1\).

## Regret accounting

The expected total contribution of ordinary phases without the certificate conclusions is at most \(C\sum_\tau K\tau\cdot K\tau^{-16}=O(K^2)\). In the other phases, the ceiling in each \(n_i\) costs at most \(C K a\tau^{-1/8}\) across all arms. This sums to \(O(Ka)\). For the remaining terms, (4) and the fourth moment bound give
\[
 \Pr(W_\tau> x_i/8)\le \min(1,C K^4 x_i^{-4}).
\]
If \(W_\tau\le x_i/8\), then \(\hat x_i\ge x_i/2\), and an arm with positive gap cannot be the filler. For any fixed suboptimal arm the non-ceiling probe cost is at most \(C a x_i(1+x_i)^{-3/2}\) on this event. On its complement, bound all the arm's ordinary plays including fillers by \(C K a x_i\). Both contributions sum to a finite bound as \(x_i\) doubles each phase. More explicitly,
\[
 \sum_{\tau} x_i (1+x_i)^{-3/2}\le C,\qquad
 \sum_{\tau} x_i\min(1,C K^4 x_i^{-4})\le C K.
\]
Summing over arms gives an explicit bound \(C K^3 a+C K[1+\log\log(e+T/K)]\), proving (1). A fixed gap can be arbitrarily small. Its early phases cost a geometric sum of the gaps paid on all calls, and its late phases cost a geometric sum of the decaying probe allocation and error probabilities.
