# A tournament for predictable laws and growing K

**Working brief.** Can a predictable environment concentrate its variance on trajectories where its favorite arms survive, and thereby increase the minimax rate for growing K? Assume fixed conditional means, reward vectors in \([0,1]^K\), a hard almost-sure sum of maximal conditional variances \(Q\), and fresh private randomization after the environment chooses the current law. The bound below matches the independent-environment lower bound. The obstacle is that even a valid unconditional per-arm error estimate proportional to expected epoch spending cannot simply be raised to a fractional power and summed. The test is to reprove the survival and selected-error bounds on low-spending epochs conditional on the current priorities, and charge all high-spending epochs by their pathwise count. This is an order result with very large constants.

## Claim and model

For \(K\ge2, T\ge1\) and a supplied bound \(Q\), the minimax expected cumulative gap has order
\[
 \min\{T,\ K(1+d)+\sqrt{KQ}\},\qquad
 d=\big[\log(1+\log_+(T/K))-\log(1+\log_+(K/Q))\big]_+.
 \tag{1}
\]
Cap \(Q\) at \(T/4\) and take \(d=0\) at \(Q=0\). Let \(v_t\) be the maximum conditional coordinate variance before action \(t\). The law may depend on all earlier public choices and observations. We use that conditional on the past, including the policy's past private randomization, the means are fixed, \(v_t\) is predictable with \(\sum v_t\le Q\) almost surely, and the current reward vector is independent of the fresh action coin. Private priorities are generated independently of the past. This includes any predictable kernel of the public history satisfying the stated conditions. The independent constructions of [LOWER](../BanditLab/bounded/LOWER.md) remain available.

For the upper bound, the cases \(T<K\) and \(Q=0\) use the horizon bound and one visit per arm respectively. Otherwise duplicate labels up to the next power of two as in [TOURNAMENT](../BanditLab/bounded/TOURNAMENT.md). In (1) this at most doubles K, decreases d and preserves the variance bound. Write K for the rounded number and set
\[
 P=8192,\quad r=16P+1,\quad c=256P,\quad
 a=\max(1,\sqrt{Q/K}),\quad J=\log_2 K,\quad
 k_j=K2^{-j},\quad b_j=2^{-j/8},\quad w_j=2^{-j/16}.
\]
Use dyadic epochs \(n=1,2,4,\ldots\), with unit \(e=a/n\), true optimum \(f_*=\max_i\mu_i\), gaps \(\Delta_i=f_*-\mu_i\) and \(x_i=\Delta_i/e\). Extend the environment deterministically by its means after T when analyzing a partial batch. We may sum over all dyadic epochs, since all bounds below apply first to finite prefixes. All filler calls play the previous winner, initialized arbitrarily, and never enter estimates. Constants denoted C are numerical and may change.

## Policy

* At epoch 1 and \(n_0,n_0^2,n_0^4,\ldots\), where \(n_0=2^{\lceil\log_2\max(4,K/Q)\rceil}\), calibrate all labels. Use r successive blocks of \(Kn\) slots. In each block, assign one slot per label and all remaining slots to filler by drawing uniformly from the remaining multiset at each time. Cache the median \(D_i\) of the r observations for each label until the next calibration.
* Use the preceding winner's final estimate F and all preceding stage-zero estimates \(M_i\), initialized to zero. Set \(h_i=(F-M_i)_+/e\). Give the labels a fresh random permutation of ranks \(R_i\in\{1,\dots,K\}\) and keep priorities \(p_i=\log(K/R_i)\) throughout this epoch.
* Start with all labels. At stage \(0\le j\le J\), the \(k_j\) present labels form \(I_j\). Cache users with \((F-D_i)/e>n^{7/8}2^{j/4}\) take \(Y_{ij}=D_i\). For each remaining label prescribe
\[
 m_i=\left\lceil n2^{j/2}(1+h_i)^{-3/2}\right\rceil .
\]
Use r successive blocks each of length \(L=\lceil c K n 2^{-j/8}\rceil\). In each slot of each block independently propose one fresh label with respective probabilities
\[
 \rho_i=32P(m_i+1+\log n+j)/L
\]
and otherwise propose filler. Play only the first \(m_i\) proposals for i in that block as probes, filling all unused slots. These probabilities fit since \(\sum_i m_i\le 2Kn2^{-j/2}\) and \((1+\log n+j)k_j\le 3Kn2^{-j/8}\). If any block has fewer than \(m_i\) proposals for i, set \(Y_{ij}=0\) for that label. Otherwise take the median of the r block averages.
* Before the final stage retain the best half by \(Y_{ij}+e w_j p_i\), with ties resolved by label. At stage J take the sole remaining label as winner and its raw estimate as the next F. Keep all stage-zero estimates as the next M.

The epoch length is deterministic and \(O(Kn)\). The conditional proposal probability is fixed throughout a stage, even after some labels have filled their quotas. The logarithmic allowance in the proposal rate only uses slots that can revert to filler.

## Spending and the two sampling schemes

Write \(q_n=\sum_{t\text{ in epoch }n}v_t/(Ka^2)\), so \(\sum_n q_n\le1\) pathwise. In a calibration block of length N, let \(d_t\) be the conditional probability of probing a fixed label at slot t, equal to its remaining quota divided by the remaining slots. It is a bounded martingale indexed by the pre-slot histories, since each assignment is freshly uniform. The final value \(d_N\) is the indicator of assignment to the last slot. Conditional on the block's start,
\[
 E\sum_t d_t v_t=E\left[d_N\sum_t v_t\right]\le Q/N.
\]
This uses only predictability of \(v_t\) and the hard cap. The left side bounds the second moment of the chosen observation's error by fresh randomization and the conditional means. Conditional Chebyshev in each successive block and a union over \((r+1)/2\) failures give the median \(L^{16P}\) error norm at most \(C\sqrt{Q/N}\). If the latest calibration is at epoch m, then \(m\ge\sqrt n\) for \(n\ge n_0\). Before \(n_0\), \(\sqrt{Q/K}/a\le Cn^{-1/2}\). Consequently
\[
 \big\|\,|D_i-\mu_i|/e\,\big\|_{16P}\le C n^{3/4}.
 \tag{2}
\]

For a fixed fresh label at a stage let \(\mathcal H\) be the stage's initial history, including priorities. On full quotas set
\[
 Z=\frac{m_i |Y_{ij}-\mu_i|}{\sqrt{\rho_i K a^2}},
\]
and set \(Z=0\) on shortfall or absence. For \(0<u\le1\) and \(2<s<r+1\),
\[
 E[Z^s{\bf1}_{q_n\le u}\mid\mathcal H]
 \le C_s u^{s/2-1}E[q_n\mid\mathcal H].
 \tag{3}
\]
To see this, in each block use the sum of centered rewards on its first \(m_i\) proposals for i. Its increments are martingale differences with conditional second moments at most \(\rho_i v_t\). For a fixed ordered subset of \((r+1)/2\) failing blocks at normalized threshold t, use the ordinary sum in the earliest block. Its probability of failure conditional on \(\mathcal H\) is at most \(E[q_n\mid\mathcal H]/t^2\). In each later block use the sum stopped before the cumulative variance in the epoch would exceed \(uKa^2\). This is predictable and leaves all sums unchanged on \(\{q_n\le u\}\). The conditional failure probability given that block's past is at most \(\min(1,u/t^2)\). Iterating, taking the finite union and integrating \(s t^{s-1}\) times the tail, split at \(\sqrt u\), proves (3). There is no conditioning on a realized future variance path.

Conditional on \(\mathcal H\), each proposal count has the prescribed binomial law. Chernoff and a union bound give shortfall probability at most \(r\exp[-4P(1+\log n+j)]\). Its contribution to the P-th moment of \(|Y_{ij}-\mu_i|/(b_j e)\) is at most \(C n^{-3P} 2^{-jP}\). On full quotas
\[
 \frac{|Y_{ij}-\mu_i|}{b_j e}
 \le C 2^{-j/32}(1+h_i)^{7/8}Z .
 \tag{4}
\]
Indeed the coefficient before Z is at most
\(C2^{-j/16}(1+h_i)^{3/4}\sqrt{1+(1+\log n+j)/m_i}\).
Use \(\log n\le\log m_i+\frac32\log(1+h_i)\), absorbing the square root into \(C2^{j/32}(1+h_i)^{1/8}\).

## A summable control conditional on fresh ranks

Use \(\eta=1/100\). Define
\[
 S_{ni}=\max_{j:i\in I_j} (|Y_{ij}-\mu_i|/(b_j e)-\eta x_i)_+,\qquad
 A_n=\max_i E S_{ni}^P,\qquad
 D_{nj}=(8\sum_i S_{ni}^P/k_j)^{1/P}.
\]
The maximum over labels is outside expectation. For the epoch preceding epoch 1 take zero error controls. Denote the winner's normalized gap by \(z_J\) and its final raw estimate by \(F_{\rm next}\). There is a fixed \(C_0\) such that
\[
 E\left[(z_J-C_0)_+^P+(|F_{\rm next}-f_*|/e-C_0)_+^P\right]\le C A_n .
 \tag{5}
\]
Mark a fixed maximizer at stage zero. Whenever dropped, replace the mark by a survivor with \(S_{ni}\le D_{nj}\) and \(p_i\le H_j=\log(8K/k_j)\). At least \(k_j/4\) survivors qualify, by the deterministic rank counts and the definition of \(D_{nj}\). Use the smallest true gap among them. By monotonicity of \(D_{nj}\) the mark's error control is at most \(S_{n*}+D_{nj}\) where the star denotes the original maximizer. Comparing scores with its nonnegative priority, the marked gap \(z_j\) satisfies
\[
 (1-\eta b_j)z_{j+1}
 \le (1+\eta b_j)z_j+b_j(S_{n*}+2D_{nj})+w_j H_j.
 \tag{6}
\]
This includes the case of an unchanged mark. The product of the ratios is bounded, \(\sum w_j H_j\le C\), and \(\|D_{nj}\|_P\le C2^{j/P} A_n^{1/P}\). The final estimate adds at most \(b_J(\eta z_J+S_{n*}+D_{nJ})\) to \(z_J\). These give (5).

Write \(\pi_n\) for the fresh rank permutation and \(\alpha=P/32\). For any \(\epsilon>0\), \(0<u\le1\), \(n\ge1/u\), and every choice of \(\pi_n\),
\[
 \max_i E[S_{ni}^P{\bf1}_{q_n\le u}\mid\pi_n]
 \le u^\alpha\left\{C_\epsilon(E[q_n\mid\pi_n]+n^{-\alpha})
                  +\epsilon A_{n/2}\right\}.
 \tag{7}
\]
To prove it, note \(h_i\le C(1+x_i+U_i)\) where
\(U_i=S_{n/2,i}+(|F-f_*|/(2e)-C_0)_+\), taken as zero at initialization. By (5), \(E U_i^P\le C A_{n/2}\). Previous errors and calibrations have unchanged laws under the new permutation. From (4), first absorb the term \(C2^{-j/32}x_i^{7/8}Z\) against \(\eta x_i\) by Young's inequality. A further application to \(Z^P U_i^{7P/8}\) bounds the P-th power of the fresh excess on full quotas by
\[
 C2^{-jP/32}\left[ Z^P+C_{\epsilon'}u^{-7\alpha}Z^{8P}
                  +\epsilon' u^\alpha U_i^P\right].
\]
Use (3) at orders P and \(8P\) and integrate back to \(\pi_n\). Both \(P/2-1\) and \(4P-1-7\alpha\) exceed \(\alpha\). The shortfall terms sum to \(C n^{-3P}\).

For cache users put \(W=|D_i-\mu_i|/e,\ \ell=n^{7/8}2^{j/4},\ B=|F-f_*|/e\). When \(x_i\ge\ell/2\), the excess is at most \(C(2^{j/8}W)^9\ell^{-8}\). When \(x_i<\ell/2\), reuse requires \(W>\ell/4\) or \(B>\ell/4\). In the former case the same bound works. In the latter use \(2^{j/8}W(4B/\ell)^{15/16}\). By (2), (5) and Hölder their P-norms are at most
\[
 C n^{-1/4}2^{-7j/8},\qquad
 C n^{-9/128}2^{-7j/64}(1+A_{n/2}^{15/(16P)}).
\]
At initialization \(B\le1\). The sum of their P-th moments is bounded by \(C n^{-9P/128}(1+A_{n/2}^{15/16})\). Since \(9P/128>2\alpha\) and \(1/n\le u\), this is at most \(u^\alpha(C_{\epsilon'} n^{-\alpha}+\epsilon' A_{n/2})\). Sum over j and choose \(\epsilon'\) small enough for (7).

Setting \(u=1,\epsilon=1/2\) proves
\[
 \sum_n A_n\le C.
 \tag{8}
\]
In particular (7) with \(\epsilon=1\) has right side at most \(C u^\alpha L_n(\pi_n)\), where \(L_n(\pi)=E[q_n\mid\pi_n=\pi]+n^{-\alpha}+A_{n/2}\) and \(\sum_n E L_n(\pi_n)\le C\).

## Surviving a stage after adaptive spending

For each j set \(u_j=2^{-j/128}\) and
\[
 G_{nj}=\{n\ge1/u_j,\ q_n\le u_j\}.
\]
The number of epochs outside this event is at most \(C(1+j+1/u_j)\) on every trajectory. The first restriction removes only early dyadic epochs. The second removes at most \(1/u_j\) epochs because \(\sum q_n\le1\). On this event the price of summing errors over K and dividing by \(k_j\) is controlled because \(2^j u_j^\alpha=2^{-j}\).

In particular
\[
 \sum_n E[(D_{nj}-1)_+]\le C 2^{j/P}(1+j+2^{j/128}).
 \tag{9}
\]
On \(G_{nj}\) dominate the excess by \(D_{nj}^P\) and apply (7) summed over labels and epochs. Off \(G_{nj}\), Hölder over both probability and the counting measure on epochs gives a bound by
\[
 \left(C 2^j\sum_n A_n\right)^{1/P}
 \left(\sum_n\Pr(G_{nj}^{c})\right)^{1-1/P}.
\]
Equations (7) and (8) also give \(\sum_n E[(S_{n*}-1)_+]\le C\).

Partition positive gaps into occupied dyadic bands \([g,2g)\). Write \(h_g\) for each band size and \(m_g\) for the number of gaps at most \(g/4\). For a label i in band g,
\[
 \Pr(i\in I_j,\ G_{nj})
 \le C k_j/m_g + C u_j^\alpha E L_n(\pi_n).
 \tag{10}
\]
If \(m_g\ge2k_j\), take U the \(2k_j\)-th highest priority among these better labels. A better label with priority above \(p_i+2\) and \(S_{n\ell}\le1\) outranks i whenever both are present and \(S_{ni}\le1\). Indeed \(b_s\le w_s\) at each stage s and the multiplicative gap errors have coefficient at most \(\eta\) for each arm. Hence when \(p_i<U-2\) and i survives, either \(S_{ni}>1\) or at least \(k_j\) of those best \(2k_j\) priorities among the better labels have \(S_{n\ell}>1\). Conditional on \(\pi_n\) these labels are fixed. Markov and (7) bound the conditional probability of the intersection of their union with \(G_{nj}\) by \(C u_j^\alpha L_n(\pi_n)\), without assuming the errors are independent of priorities or spending.

To estimate \(\Pr(p_i\ge U-2)\), first permute all labels except i, then insert i at an independent uniform rank among K. The \(2k_j\)-th best rank among the \(m_g\) labels before insertion has expectation \(2k_j K/(m_g+1)\) by symmetry of spacings. Insertion increases it by at most one. The rank of i must be at most \(\exp(2)\) times this increased rank. Its probability is at most \(\exp(2)(2k_j/(m_g+1)+1/K)\), proving (10). For smaller \(m_g\) the first term is enough.

Consequently, for \(\phi(x)=x/(1+x)^{3/2}\) and all \(t>0\),
\[
 \begin{split}
 \sum_n E\, k_j^{-1}\sum_{i\in I_j}\phi(x_i)&\le C M_j,\\
 \sum_n E\, k_j^{-1}\sum_{i\in I_j}x_i{\bf1}_{x_i\le t}&\le Ct M_j,
 \qquad M_j=1+j+2^{j/128}.
 \end{split}
 \tag{11}
\]
For detail, the expected fraction in a band on \(G_{nj}\) is at most
\[
 C_{gj}=\min(1,h_g/k_j,C h_g/m_g)
\]
plus \(C(h_g/k_j)u_j^\alpha E L_n(\pi_n)\). Summing these extra terms over all bands and epochs gives at most \(C2^j u_j^\alpha\). In the principal term \(\sum_g C_{gj}\le C(1+j)\). Indeed order the bands from smallest gap to largest separately within each dyadic exponent modulo three. On any list \(m_g\) is at least one plus the number of earlier labels. Use \(h_g/k_j\) until this running count reaches \(k_j\), bounding the crossing band by one. Thereafter use \(\min(1,h/m)\le C\log(1+h/m)\) with the running count as m, and telescope up to \(K+1\). For each band \(ng/a\) doubles, so the sum of supremal weights over n is bounded for \(\phi\) and at most \(4t\) for the truncated weight. Finally the total contribution outside \(G_{nj}\) follows from the pathwise count and the supremum of each weight. This proves (11).

## Winner, value and cost

Retain the same mark and qualified survivors as in (6), and let
\(\lambda_j=2^{-j/32}\), \(t_j=w_j/\lambda_j=2^{-j/32}\), \(V_n=(S_{n*}-1)_+\) and \(W_{nj}=(D_{nj}-1)_+\). Then
\[
 z_{j+1}\le (1+\lambda_j)z_j+
 C(b_j/\lambda_j)(V_n+W_{nj})
 +\frac{C}{k_j}\sum_{i\in I_j} x_i{\bf1}_{x_i\le C(1+j)t_j}.
 \tag{12}
\]
Indeed if \(z_{j+1}>(1+\lambda_j)z_j\), all qualified survivors have \(x_i\ge z_{j+1}\) by the choice of replacement. Comparing each score with the old mark yields
\[
 \frac{\lambda_j}{3} x_i
 \le b_j(3+V_n+2W_{nj}) + w_jH_j.
\]
Here \((1-\eta b_j)-(1+\eta b_j)/(1+\lambda_j)\ge\lambda_j/3\). Either the excess errors pay at least half of the new gap after scaling, or every qualified survivor is within the displayed cutoff in (12), and their number is at least \(k_j/4\). This proves (12).

Since \(\prod_j(1+\lambda_j)\le C\), (9) and (11) make the right-side charges in (12) summable in j and n. In particular \(1/P+1/128<3/32\) and \(1/128<1/32\). The final raw estimate has error in units e at most
\((1+\eta b_J)z_J+b_J(2+V_n+W_{nJ})\). Thus
\[
 \sum_n E\big[z_J+(|F_{\rm next}-f_*|/e-2)_+\big]\le C.
 \tag{13}
\]

Filler regret is at most \(C K a\) by (13), since the next epoch has at most \(C K n\) slots for previous epoch n. The initial epoch also costs at most \(C K a\). Calibration uses \(O(K(1+d))\) probes as each calibration has r probes per label, only epochs \(n\le C(T/K+1)\) can start, and \(\log n_0\asymp1+\log_+(K/Q)\).

For a fresh label, the ceiling costs at most one extra probe per block. The decision to probe implies \(x_i\le n^{7/8}2^{j/4}+B+|D_i-\mu_i|/e\), where \(B=|F-f_*|/e\). By (2), (5), (8), and Hölder over any \(k_j\) of K labels, the expected ceiling regret at stage j is at most
\[
 C(a/n) k_j\left(n^{7/8}2^{j/4}+1+2^{j/P}n^{3/4}\right).
\]
Summing gives \(O(Ka)\). For the remaining probes, at \(n\ge2\) the preceding estimates give \(h_i\ge(1-\eta)x_i-B-2S_{n/2,i}\), so
\[
 \frac{x_i}{(1+h_i)^{3/2}}
 \le C\left\{\phi(x_i)+(B-4)_++(S_{n/2,i}-1)_+\right\}.
\]
For bounded x this follows from \(\phi(x)\asymp x\), and for large x either \(h_i\ge x_i/4\) or the excesses pay a fixed fraction of x. For any \(k_j\) selected labels, use \((s-1)_+\le\min(s,s^P)\) and Hölder to get
\[
 k_j^{-1}\sum_{\text{selected}}(S_{n/2,i}-1)_+
 \le \min(D_{n/2,j}, D_{n/2,j}^P).
\]
The sum of expectations of this minimum obeys (9) by exactly the same good and bad epoch split. The B term sums by (13) and the factor two in doubling n. Thus after division by \(Ka\) the expected non-ceiling cost at stage j, summed over epochs, is at most
\[
 C2^{-j/2}(M_j+2^{j/P}M_j).
\]
This is summable. Together with the horizon bound this proves (1) for all K, T and Q.

The argument concerns the full theoretical policy. It does not establish performance for reduced block counts, reduced lengths or other practical implementations.
