# An exact asymptotic constant for repeated testing

Use the [stationary model](BRIEF.md) with exogenous independent time vectors, bounded responses in [0,1], K arms, known horizon T and known **upper bound** Q on the sum of the per-round maximum variances. The learner sees no individual variance announcements. Write
\[
 H=T/K,\qquad q=Q/K,\qquad A=1+\log_+(1/q),\qquad
 d=\log[(1+\log H)/A].
\]
Take sequences with \(d\to\infty\), in particular \(q>0,\ H>1\). Suppose that for some fixed \(C_0<\infty,\ 0<\eta\le2\),
\[
                         K\le d^{C_0},\qquad q\le d^{2-\eta}.         \tag{1}
\]
Constants or fixed multiplicative factors can be absorbed by loosening these exponents. This covers every fixed \(K\ge2\) and every fixed \(Q>0\). If \(\mathcal R\) is minimax expected cumulative mean gap, the proposed equivalent is
\[
                   \boxed{\quad
              \mathcal R=(1+o(1))(K-1)d/\log 2 .\quad}               \tag{2}
\]
In particular, with fixed K and Q, the leading term is \((K-1)\log_2\log(T/K)\). Natural logs are used except where indicated. This refines [the order result](../BanditLab/bounded/LOWER.md) in its repeated-testing regime. The condition on K limits how many simultaneously inaccurate records must be guarded against. The asymptotic statement gives no recommended finite-sample parameter setting.

## 1. A pathwise information lower bound

It suffices to consider policies with worst risk at most \(C Kd\), for a fixed sufficiently large C. Such policies exist by the [original upper bound](../BanditLab/bounded/TOURNAMENT.md) under (1). Fix \(0<\epsilon<1/4\). Under a deterministic null, arm one pays \(1-2\epsilon\), the others zero. In alternative i change only label \(i>1\). At time t it pays zero with probability
\[
       p_t=\frac{c_\epsilon \min(1,q)}
                      {(1+t/K)[1+\log(1+t/K)]^2},
\]
otherwise \((1-\epsilon)/(1-p_t)\). Take \(c_\epsilon\le\min(\epsilon,1/4)\). The draws are independent, the reward is bounded, its mean is \(1-\epsilon\) and its variance is at most \(2p_t\). The denominator's reciprocal sums to at most K by integral comparison. Each alternative obeys the budget, and its advantage over every other arm is at least \(\epsilon\). The alternatives and null are given the same cap. Their actual variance profiles need not coincide.

For a path under the null, let \(N_i(t)\) be its count of pulls of arm i through t and
\[
        L_i(t)=\sum_{s\le t:\,I_s=i}\log(1/p_s).
\]
Conditional on private randomization the probability of the same prefix in alternative i is precisely \(\exp(-L_i(t))\). Thus
\[
             CKd\ \ge\ \epsilon\,
       \mathbb E_0[(t-N_i(t))\exp(-L_i(t))].                          \tag{3}
\]
This prefix bound applies at every deterministic time. The crucial point is to infer simultaneous lower bounds on L along typical paths before summing pull costs.

Fix \(0<\delta<1/4\). Put \(z_0=A d^2,\ z_j=z_0(1+\delta)^j,\ t_j=\lfloor K e^{z_j}\rfloor\) through the last j with \(z_j\le\log H\). There are \(O_\delta(d)\) checkpoints. At each checkpoint, except with probability at most \(C_\epsilon d e^{-\delta z_j}\), either \(N_i(t_j)>t_j/2\) or \(L_i(t_j)\ge(1-\delta)z_j\), by (3). For a fixed i all these implications hold simultaneously except with probability \(o(1)\), uniformly in i. A count exceeding half of any checkpoint is already much larger than d.

On any other such path consider a pull at s after the first checkpoint and through the last. If \(t_j<s\le t_{j+1}\), then
\[
 \log(1/p_s)\le z_{j+1}+O_\epsilon(A+\log(1+z_{j+1}))
          \le (1+\delta+o(1))z_j
          \le \frac{1+\delta+o(1)}{1-\delta} L_i(s-1).
\]
The little-oh is uniform since \(z_0/A=d^2\) and \(\log(1+z_0)/z_0\to0\). Each earlier pull adds at most \((1+o(1))z_0\). Consequently \(L_i+2z_0\) grows at each pull by a factor at most \(2/(1-\delta)+o(1)\) at all the times being counted. At the last checkpoint this augmented quantity is at least \(c_\delta\log H\). Since
\[
           \log((\log H)/z_0)=d-2\log d+o(1),
\]
each inferior arm needs at least \((d-O_\delta(\log d))/\log(2/(1-\delta)+o(1))\) pulls on the indicated paths. Sum expectations on the null, multiply by \(1-2\epsilon\) and let \(\delta,\epsilon\) decrease to zero after taking limits. This proves the lower half of (2). This argument does not need a union bound over K.

## 2. A check once per arm, with confirmation on disagreement

Fix a small tolerance \(\epsilon>0\) and \(1<\gamma<2\). Choose \(c>1\) so close to one that
\[
                     c\gamma<\min(1+c,3).
\]
Write \(Z=C_1(A+\log d)\) for a sufficiently large fixed \(C_1\), and \(z_j=Z\gamma^j\) hereafter. All parameters can use the supplied budget and horizon. The constants \(C_1\) and a fixed odd group count below may depend on the exponents in (1), \(\gamma,c,\epsilon\).

**Initial record.** Use a fixed odd number \(2r-1\) of groups of size \(m=\lceil d^{1-\eta/4}\rceil\) per arm in one random permutation across all slots. Let \(D_i\) be the median group mean. This costs \(o(Kd)\). For large d we may take r so that
\[
       \Pr(\max_i|D_i-\mu_i|>\epsilon/4)\le e^{-c Z}.                 \tag{4}
\]
Indeed the shuffled median calculation of [§2](../BanditLab/bounded/TOURNAMENT.md) bounds this by \(C_{r,\epsilon} K(q/m^2)^r\). The ratio is at most \(d^{-\eta/2}\) and also at most \(q\) when q is small. Taking r large after \(C_1\) proves (4).

**Epoch j.** Allocate two consecutive blocks, each of length \(B_j=K\lceil e^{z_j}\rceil\). In the first choose one uniformly placed probe per arm without replacement. If every such observation differs by at most \(\epsilon/2\) from its stored record, keep the records. Otherwise, in the second block take a fresh median of five singleton observations for each arm using uniformly shuffled designated slots. Replace *all* records by these medians at the end of the block. Other slots throughout the epoch use the fine policy below, with the old records for both blocks. Truncate at T. In analysis one may complete the last partial epoch by independent deterministic vectors of the true means.

**Fine policy.** For \(D^*=\max D_i\), play only labels with \(D_i\ge D^*-2\epsilon\). Use the [finite-arm policy](../BanditLab/bounded/TOURNAMENT.md) on that subset, restarting only at record replacement. For its inputs subtract \(D^*-3\epsilon\) from each observed reward, divide by \(4\epsilon\), and supply variance bound \(Q/(4\epsilon)^2\). Use that bound directly without capping it at a putative variance limit. The policy uses dyadic epochs and can operate without knowing the number of future fine slots. For a singleton set play its only label. The next section checks exactly where the scaled application is valid.


## 3. Reliability, restarts and cost

Let \(P_j\) be the probability that the records entering epoch j have an error above \(\epsilon\) in at least one coordinate. On this event choose the first offending label given the past. Keeping those records requires an error of at least \(\epsilon/2\) on its fresh probe. The per-label probability conditional on past epochs is at most \(C_\epsilon q e^{-z_j}\) by the variance sum and uniform placement. On a replacement, conditional on its trigger, five fresh singleton measurements in the second block give probability at most \(C_\epsilon K(q e^{-z_j})^3\) of any record error above \(\epsilon/4\). Hence
\[
                P_{j+1}\le C_\epsilon q e^{-z_j}P_j+
                                    C_\epsilon K q^3 e^{-3z_j}.
\]
By (4), (1) and the two strict inequalities defining c, sufficiently large \(C_1\) gives \(P_j\le e^{-c z_j}\) by induction. The expected number of slots in epochs with serious errors is at most
\[
                       2\sum_j B_j P_j=o(K).
\]
A record error between \(\epsilon/4\) and \(\epsilon\) need not obey this recurrence. To count restarts, the probability that **any record ever written** has error above \(\epsilon/4\) is at most \(e^{-c Z}+C_\epsilon Kq^3\sum_j e^{-3z_j}\). When all entering errors are at most \(\epsilon/4\), a trigger requires a fresh discrepancy from truth of at least \(\epsilon/4\), of probability at most \(C_\epsilon Kq e^{-z_j}\). There are at most \(d/\log\gamma+O(1)\) initiated epochs, since the previous length is at least \(K e^{z_{j-1}}\) and \(Z\ge A\). Thus the expected number of triggers is \(o(1)\), increasing \(C_1\) if needed. Confirmations have expected regret \(o(K)\).

Condition on the diagnostic schedule, all used check and confirmation observations and their independent slot permutations. It suffices to generate these first. They are chosen without using any fine observations. Because time vectors are independent, unused slots keep their original laws and the fine policy has independent randomization. The fine sequence breaks into at most one plus the number of triggers many runs, each with fixed records. A run with accurate records throughout includes an optimal label, and all active means are in \([D^*-3\epsilon,D^*+\epsilon]\). A run with inaccurate records has already been paid for in the serious-error term. These statements are uniform over the conditioning.

The normalized observations in a good run may be outside [0,1]. The [reference proof](../BanditLab/bounded/TOURNAMENT.md) uses bounded **means**, finite variance and the uniform slot permutation. Its tail estimate uses only Chebyshev and independence. Its calibration, ceiling, initial gap and trivial horizon bounds use only means in [0,1]. No range bound on realized observations is needed there. For a supplied normalized budget exceeding the run length one can use the very same nominal policy. All formulas in the argument hold with \(a\ge1\), \(\sum q_n\le1\) and the uncapped input budget. Taking a prefix of a batch costs at most its nonnegative full mean gap. This proves the version needed here without an additional variance assumption.

For k active labels, the original-scale bound per good run is therefore
\[
           C\left\{\epsilon k(1+d'_k)+\sqrt{kQ}\right\},\qquad
 d'_k=\left[\log\frac{1+\log_+(T/k)}
             {1+\log_+(16\epsilon^2 k/Q)}\right]_+ .
\]
The constant C here is independent of \(\epsilon,\gamma\). Uniformly \(k(1+d'_k)=O(K(1+d))\) with absolute limiting constant at each fixed \(\epsilon\). Indeed the numerator log increases by at most \(\log(1+\log K)\) on replacing K by k, and the denominator log can fall by at most \(\log(1+\log K+|\log(16\epsilon^2)|)\). These are \(o(d)\) under (1). The summed expected fine cost is at most \(C'\epsilon Kd+o(Kd)\) by (1) and the expected restart bound.

Each first block's checks cost at most \(K-1\) in cumulative mean gap because they probe each arm at most once. Summing over the initiated epochs gives an upper bound
\[
      (K-1)(d/\log\gamma+O(1))+C'\epsilon Kd+o(Kd).
\]
Take the limsup, then let \(\gamma\uparrow2\) and \(\epsilon\downarrow0\). These are fixed parameter families yielding a minimax upper bound. The construction does not assert a uniform finite-sample approximation at the limiting parameters. This proves (2).

The leading constant comes from paying for only **one** check of a clearly inferior arm per large epoch. If a stored record is badly wrong, each apparently consistent check multiplies the failure probability by a new small factor. A conflict buys a more expensive, independent confirmation. Simply overwriting the record with the latest singleton would lose the product and the factor of two in the growth of log time.

