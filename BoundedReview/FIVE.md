# Five groups suffice for the stationary rate

This is a separate calculation by the coordinator. The two blinded submissions do not see it. It refines the [Pareto tournament](../BanditLab/bounded/PARETO.md) and the [exponential-priority proof](../BanditLab/bounded/TOURNAMENT.md). Both reference proofs use large moments to limit over-allocation to poor arms. Here a new estimate can only decrease a surviving arm's future allocation in that epoch. A poor arm that keeps receiving long probes must repeatedly look competitive on independent batches. Seven or more such comparisons permit a summable probability estimate even with five groups.

**Target.** Use the model of the [brief](BRIEF.md), \(a=\max(1,\sqrt{Q/K})\), and d defined there. The policy below has expected cumulative gap at most \(C[Ka+K(1+d)]\), also at most T. All constants in the policy are explicit. Performance at modest horizons does not follow from the size of C. The theorem uses the actual number of groups stated here. There is no restriction on the number of arms. For \(Q=0\) sample each arm once and commit, truncating if needed. Assume henceforth \(Q>0\).

## Policy

Epochs have dyadic \(n=1,2,4,\ldots\). Write
\[
 e=a/n,\quad L=n^{24/25},\quad k_j=\lceil K2^{-j}\rceil,\quad
 s=15/16,\quad p=9/8,\quad b_j=2^{-17j/40}.
\]
For \(J=\lceil\log_2 K\rceil\), stages \(0\le j<J\) keep at most \(k_{j+1}\) labels. Every measurement except validation is the median of **five** disjoint averages of the stated group size. Uniformly permute each batch's designated slots together with its filler slots using independent randomness. The preceding winner fills spare slots. Use arm one as initial winner. Record only designated samples. Use a prefix of the last batch at horizon T.

1. At epoch one set every \(h_i=0\), and initialize \(F=0\). Later let \(h_i=(F-M_i)_+/e\), using the preceding validation F and raw estimates M. Start the tournament with labels having \(h_i\le L\). For each label draw an independent priority with \(\Pr(P_i>u)=u^{-12/5}\) for \(u\ge1\), fresh per epoch, reused throughout its stages.
2. The first calibration D uses the stage-zero measurements of epoch one, which all have group size one. Subsequent calibration epochs start at \(n_0=2^{\lceil\log_2\max(4,K/Q)\rceil}\). After each such calibration at m the next is the smallest dyadic integer at least \(m^{10/9}\). In a calibration epoch other than one, precede the stages by \(5Kn\) slots, with group size one on **every** arm. Store this new D until the next calibration. Screening uses the old estimates, independently of the current calibration.
3. At stage j provide \(5k_j\lceil n2^{sj}\rceil\) slots. For each remaining i take estimate \(Y_{ij}\) using group size
\[
                  \left\lceil n2^{sj}(1+h_i)^{-p}\right\rceil .
\]
Keep the \(k_{j+1}\) largest scores \(Y_{ij}+e b_j P_i\), or everyone if fewer. Break ties by index. For every survivor set
\[
                h_i\leftarrow\max(h_i,(F-Y_{ij})_+/e).
\]
Even if only one remains, use the stated schedule. Take the final survivor as winner, or arm one if the initial set was empty. Set \(M_i=Y_{i0}\) on the initial set and \(M_i=D_i\) elsewhere.
4. Validate the winner with three groups of \(\lceil Kn/3\rceil\) slots, taking the median of the three means as the new F. All these slots play the winner.

Total epoch length is deterministic and comparable to Kn. The stage lengths sum geometrically since \(s<1\) and \(K2^{-j}\le k_j\le2K2^{-j}\) through the last active stage. The number of calibrations is \(O(1+d)\) since their log times grow by at least \(10/9\) after starting at log time comparable to \(1+\log_+(K/Q)\). A calibration has \(5K\) actual probes. A theoretical continuation after the horizon uses deterministic true means. This preserves independence and pays nonnegative extra loss.

## Moment budget

Let \(\mu_*\) be the best mean, \(x_i=(\mu_*-\mu_i)/e\), \(q_n\) the epoch sum of maximal variances divided by \(Ka^2\), and \(P=5/2\) an exponent distinct from the priorities \(P_i\). Thus \(\sum_n q_n\le1\). By [the random-slot calculation](../BanditLab/bounded/TOURNAMENT.md), the error of a fresh five-group median of means of size m in B slots with variance sum v has conditional tail at most
\[
                       \min(1,C(v/(Bmt^2))^3)
\]
above absolute threshold t. In fact the **sixth moment** is bounded by \(C(v/(Bm))^3\) directly. If three group errors reach the median's absolute error then the sixth power is at most the product of their squares. Sum over triples, condition on slot assignments, and expand the products using distinct uniform slots. Do not integrate a borderline tail for this step. Similarly validation has conditional fourth moment at most \(C(v/B^2)^2\) given its initial history. In particular for \(N=|F_{\rm next}-\mu_{\rm winner}|/e\), \(\mathbb E N^2\le C q_n\), \(\mathbb E N^4\le C q_n^2\).

Write \(W=|D_i-\mu_i|/e\). Uniformly,
\[
                   \|W\|_6\le C n^{11/20}.
\]
After \(n_0\) the last calibration time m satisfies \(m\ge n^{9/10}\), giving \(Cn/\sqrt m\). Before \(n_0\) use \(Cn\sqrt{Q/K}/a\le C\sqrt n\). This includes epoch one.

Let \(\eta=1/16\), and in the current units write
\[
 V_i^{\rm next}=(|M_i^{\rm next}-\mu_i|/e-\eta x_i)_+,\quad
 X_{ij}=(|Y_{ij}-\mu_i|/(e b_j)-\eta x_i)_+,\quad
 X_i=\max_j X_{ij}.
\]
Missing measurements in the X definition contribute zero. Write \(V_i\) for the preceding quantity in the preceding epoch's units. We will prove
\[
      \sup_{n,i}\mathbb E(V_i^{\rm next})^P\le C,\qquad
             \mathbb E[X_i^P\mid (P_l)_l]\le C q_n^{P/2}.              \tag{1}
\]
The second bound is conditional on *current priorities alone*. Earlier observations retain their distributions. Put \(B_+=(F-\mu_*)_+/e\), bounded above by twice the preceding N and zero initially. Throughout the stages,
\[
         h_i\le (1+\eta)x_i+B_++2V_i+\max_{\ell<j}X_{i\ell}
\]
with the old term zero initially. This uses a maximum rather than adding estimation errors. On a fresh stage, given the history, the error divided by \(e b_j\) is bounded by
\[
      C 2^{-j/80}\sqrt{q_n}(1+h_i)^{p/2} Z,
          \qquad \mathbb E[Z^6\mid{\rm history},(P_l)_l]\le 1 .
\]
The exponent follows from \((2s-1)/2-17/40=1/80\). On absent labels set Z zero. Absorb the \(x_i^{p/2}\) term against \(\eta x_i\) by Young's inequality. Its remainder raised to P needs only \(P/(1-p/2)=40/7<6\) moments. The other terms need at most P. Summing the P-th powers over stages and using the geometric decay gives, for \(U=\mathbb E[X_i^P\mid(P_l)_l]\),
\[
        U\le C q_n^{P/2}\{1+(\mathbb EV_i^P)^{p/2}+U^{p/2}\}.
\]
All quantities are finite at finite K and n. Since \(p/2<1\), one may remove the last term by increasing C.

For an inactive label, if \(x_i\ge L/2\), the P-th power of \((W-\eta x_i)_+\) has expectation at most \(C n^{6(11/20)}L^{P-6}\). Otherwise inactivity requires \(B_++2V_i\ge c L\). Hölder and Markov then bound its contribution by
\[
 C n^{(11/20)P} L^{-P(1-P/6)}
               (1+\mathbb E V_i^P)^{1-P/6}.
\]
Both n powers are strictly negative since \(6(11/20)<(24/25)(6-P)\). Active labels use \(X_{i0}\). Induction on n with both powers of the previous bound below one proves (1). In particular (1) holds uniformly before any conditioning on the survival of an individual label.


## Survival and sums across scales

Denote the entrants at stage j by \(I_j\). Use occupied true-gap bands \([g,2g)\) for \(g=1,1/2,\ldots\), with \(h_g\) members and \(m_g\) labels of gap at most \(g/4\). For i in the band,
\[
  \Pr(i\in I_j)\le C k_j/m_g+C[(1+x_i)/L]^P.                           \tag{2}
\]
If \(m_g\ge 2k_j\) take U to be the \(2k_j\)-th largest priority among the better labels. Since \(P_l^{-12/5}\) is uniform, the chance \(P_i\ge U/4\) is at most \(4^{12/5}2k_j/(m_g+1)\). For any of these better labels l the initial screen fails with probability at most \(C[(1+x_i)/L]^P\), by the initial h bound, also conditional on current priorities. The probability \(X_l\ge U/4\) or \(X_i\ge U/4\) given priorities is at most \(C U^{-P}\). Use Markov for the number of bad rivals among the top \(2k_j\), at threshold \(k_j\). All other top rivals outrank i at every joint comparison if \(P_i<U/4\) and \(X_i<U/4\). This follows from \(x_l\le x_i/4\), and priority advantage at least \(3U/4\) against additive errors totaling at most \(U/2\) in units \(e b_j\). They cannot disappear before i. Averaging \(U^{-P}\le U^{-12/5}\) proves (2), with the trivial bound if fewer rivals exist.

For \(\phi(x)=x/(1+x)^p\) the following two bounds hold, with the second stated for \(0<t\le C_0\) for any fixed constant \(C_0\):
\[
 \sum_n\mathbb E\frac1{k_j}\sum_{i\in I_j}\phi(x_i)\le C(1+j),\qquad
 \sum_n\mathbb E\frac1{k_j}\sum_{i\in I_j}x_i\,{\bf1}_{x_i\le t}
                                        \le C_{C_0}t(1+j).           \tag{3}
\]
Indeed restrict first to \(x_i\le n^{1/4}\). The additive screening term in (2) contributes at most
\(\min(1,C2^j n^{-P(24/25-1/4)})\) to the total excess expected fraction across all bands per epoch, summing to \(O(1+j)\). The other fraction for each band is at most \(\min(1,h_g/k_j,C h_g/m_g)\), whose sum over g is \(O(1+j)\) by grouping the dyadic bands in three lists modulo three and telescoping log counts as in [§3](../BanditLab/bounded/TOURNAMENT.md). The sum over dyadic n of either function's supremum in a fixed band is \(O(1)\) or \(O(t)\), since the normalized gaps double. For \(x_i>n^{1/4}\) use \(\phi(x_i)\le n^{-1/32}\), and for the second function \(n<t^4\). These exceptional scales cost at most the desired orders since the total fraction is at most one.

## Summing winners

An inactive fixed maximizer has probability at most \(CL^{-P}\). Its contribution to expected normalized winner loss is at most \(Cn L^{-P}\), summable. On the other paths mark this maximizer. Write \(z_j\) for the current mark's normalized gap. Set
\[
 D_j=(4\sum_i X_i^P/k_j)^{1/P},\quad
 H_j=2^{5j/12},\quad \lambda_j=2^{-j/240}.
\]
If dropped, replace the mark by a smallest-gap survivor with \(X_i\le D_j\). At least \(k_j/4\) such survivors exist whenever a mark drops. These are analysis choices made with knowledge of the entire epoch. The old mark has \(X_i\le X_*+D_j\) by monotonicity, where the star refers to the initial maximizer.

If \(z_{j+1}>(1+\lambda_j) z_j\), every qualified survivor i has \(x_i\ge z_{j+1}\) and
\[
           (1-\eta b_j)x_i\le(1+\eta b_j)z_j+b_j(P_i+X_*+2D_j).
\]
The coefficient left on \(x_i\) after subtracting the old gap term is at least \(\lambda_j/3\), since \(b_j\le\lambda_j\). Put \(t_j=b_j/\lambda_j\) and \(R_j=(X_*-H_j)_++2(D_j-H_j)_+\). Either \(C t_j R_j\) covers the new gap or all qualified survivors have \(x_i\le C t_j(H_j+P_i)\). Thus
\[
 z_{j+1}\le(1+\lambda_j)z_j+C t_j R_j+
        \frac C{k_j}\sum_{i\in I_j} x_i\,{\bf1}_{x_i\le C t_j(H_j+P_i)} .
\]
The product of the multiplicative factors is bounded. By (1),
\(\mathbb E R_j\le C H_j^{1-P}2^j q_n^{P/2}\le C H_j q_n^{P/2}\).
The sum of \(q_n^{P/2}\) is at most one. For priorities below \(H_j\) use (3) at \(2C t_jH_j\). For larger ones ignore survival. At fixed priority z the sum of a label's normalized gaps over dyadic n below \(2C t_j z\) is at most \(4C t_j z\). Integrating against the common priority law and summing labels gives \(C 2^j t_j H_j^{1-12/5}=C t_j H_j\). Finally \(t_j H_j=2^{-j/240}\). Summing the geometric series even with the factor \(1+j\) proves
\[
                         \sum_n\mathbb E x_{\rm winner}\le C.        \tag{4}
\]
This small exponent explains why the guarantee can be conservative even with few groups.

## Charging probes by persistent overestimation

Filler and validation cost \(O(Ka)\) in expectation by (4) and doubling. Calibrations cost \(O(K(1+d))\). For any initially active i write \(B=(\mu_*-F)_+/e\). The initial inequality gives
\((1-\eta)x_i\le L+B+2V_i\) after epoch one. Moreover \(\mathbb E B\le C\) by validation and (4). For the ceiling overhead over all stages it suffices to charge five probes per active label in every stage reached. For the stage-j sum of \(V_i\), Hölder over the cardinality cap and (1) give expectation at most \(C k_j2^{j/P}\). Hence the expected ceiling charge over a whole epoch is at most \(C K a (1+L)/n\), summable. Epoch one is harmless by \(x_i\le1\).

It remains to bound the unrounded groups. The expected cost at stage j in units Ka is at most
\[
                C 2^{-j/16}\mathbb E\frac1{k_j}
                  \sum_{i\in I_j}\frac{x_i}{(1+h_i)^p}.              \tag{5}
\]
Here h is the current value **before** the stage. If \(x_i\le 16\) or \(h_i\ge x_i/4\), (3) suffices. For \(x_i>16,\ B\ge x_i/4\) the average costs at most \(8(B-2)_+\) and \(\sum_n\mathbb E(B-2)_+<\infty\) by (4), doubling and \(\mathbb E N^2\le C q_n\). For the remaining case consider the first seven stages \(0\le j<7\) separately. The initial h bound from below,
\(h_i\ge(1-\eta)x_i-B-2V_i\), implies \(V_i\ge c x_i\) whenever h is still below \(x_i/4\). For each label the sum over n of \(x_i\Pr(V_i\ge c x_i)\) on \(x_i>16\) is bounded by a geometric series from (1). Summing over K and dividing by \(k_j\) is harmless for these finitely many stages.

For \(j\ge7\), if this remaining case occurs then **every** earlier measured score of i was at least \(F-e x_i/4\), by the maximum update. In particular the first seven estimates erred upward by at least \(e x_i/2\), while each group had entering \(h_i<x_i/4\). Conditional on any entering history satisfying those conditions up to that stage, the fresh sixth-moment bound gives conditional probability at most
\[
              C q_n^3 x_i^{3p-6}=C q_n^3 x_i^{-21/8}
\]
of the next required error. If i has already disappeared, the required event is impossible. Iterating conditional expectations gives \(C q_n^{21} x_i^{-147/8}\) for the event of interest. This avoids conditioning on final survival. In any dyadic band of **normalized** gaps \([u,2u)\) with \(u\ge16\), its expected fraction is bounded by
\[
       \min(1,C2^j q_n^{21}u^{-147/8})\le
                        C 2^{j/18} q_n^{21/18} u^{-147/144}.
\]
The cost includes a factor at most \(2u\). Since \(147/144>1\), dyadic summation in u converges. Since \(21/18>1\), summation over n converges. Finally \(1/18<1/16\) pays for the stage exponent in (5). This proves the claim.

The proof pays for both recommendation and measurement. Its mechanism uses repeated conditional tests **only** for arms still receiving unnecessarily large allocations. Replacing the maximum update by a frozen estimate would remove this particular justification.

