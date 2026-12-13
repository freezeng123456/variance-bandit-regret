# Independent check of the leading constant

I found no counterexample to [the proposed equivalent](CONSTANT.md). The following extension drops the upper bound on K and replaces the fixed power margin on q by \(q=o(d^2)\). It uses the technical estimates of [the tournament](../BanditLab/bounded/TOURNAMENT.md), abbreviated below as Tmt. The construction is for the leading minimax constant only.

## Audit of the original argument

* For an arbitrary randomized policy, fix its random seed on the entire null path. Matching this path in alternative i requires the zero outcome at exactly the pulls of i. The probability is the product in (3) even with adaptive sampling. At \(t_j\) the contribution from the event of both small count and small information is at least \(\epsilon t_j e^{-(1-\delta)z_j}/2\) times its null probability. Thus K cancels. The exceptional probability need only vanish separately and uniformly in i. The augmented-information multiplier covers every pull including those before the first checkpoint. Flooring is absorbed by \(t_j\ge K e^{z_j}/2\). The lower bound therefore needs no growth restriction on K or q as long as \(d\to\infty\). In fact, policies exceeding \(CKd\) already satisfy the lower bound, with no existence assumption.
* Checks precede confirmations and the old records are used throughout both blocks. This timing gives the advertised multiplication on the keep event and a fresh five-slot estimate after a trigger. Appending independent deterministic vectors permits full-block calculations at truncation. An intermediate record error can persist without being serious. The union over records *ever written*, followed by multiplying by the number of epochs, correctly controls its contribution to the trigger count under the stated polynomial growth restriction.
* Conditioning on all diagnostics leaves independent fine slots with their original laws since diagnostic choices use no fine outcomes. A run has constant records. If good, its scaled means lie in \([0,1]\). The Tmt median estimate uses only independence and finite variances. One can also clip estimated means after forming each median to \([0,1]\), since projection cannot increase the error. The calibration and initialization estimates hold with an uncapped budget and the trivial prefix bound uses mean gaps only.
* Even for unrestricted K, the fine cost comparison holds. Put \(v=\log(K/k)\). The numerator inside the logarithm defining \(d'_k\) increases by a factor at most \(1+v\), and its denominator decreases by a factor at most \(1+v+|\log(16\epsilon^2)|\). Multiplying by \(k=K e^{-v}\) gives \(k(1+d'_k)\le K(d+O_\epsilon(1))\), with leading coefficient one independent of the tolerance.
* For a fixed tolerance u, the initial record can always use \(m=\lceil\sqrt d\rceil\). Conditional on the permutation, a group's error exceeding \(u/4\) has probability at most \(2e^{-m u^2/8}\) by Hoeffding. The shuffled median bound also gives \(C_{r,u}(q/m^2)^r\) per label. The geometric mean of the exponential bound and the second bound capped by one is at most \(e^{-c C_1(A+\log d)}\) for large d with sufficiently large fixed r. Indeed \(\min(1,q)^r=e^{-r(A-1)}\). This accommodates any fixed additional polynomial factor in d. Thus the original proof already covers \(q=o(d^2)\) with polynomial K.

## Extension without any K restriction

Take the stationary exogenous model with known common cap and notation of the proposed equivalent. For **arbitrary \(K\ge2\)**, \(d\to\infty\) and \(q=o(d^2)\), I obtain
\[
             \mathcal R\sim (K-1)d/\log 2 .
\]
The following upper bound changes the policy. The original all-arm restart argument still pays a union bound over K.

Fix \(0<u<1/20\), \(1<\gamma<2\) and \(c>1\) with \(c\gamma<\min(1+c,3)\). Write
\[
 Z=C_1(A+\log d),\qquad z_j=Z\gamma^j,\qquad
 N_j=2^{\lceil z_j/\log 2\rceil},\quad j\ge0 .
\]
Use \(C_1\) sufficiently large depending on the fixed parameters. All estimates below are for sufficiently large d. The fine tournament uses dyadic epochs \(n=1,2,4,\ldots\), with each epoch of deterministic length between \(Kn\) and \(CKn\), including any diagnostic batches below. A special epoch is one with \(n=N_j\). Diagnostic batches precede the regular calibration and stages in such an epoch. Unassigned slots throughout use the preceding fine winner and ignore the response. Padding past the horizon uses deterministic true means. The horizon may interrupt any batch. There are at most \(d/\log\gamma+O(1)\) started special epochs by the preceding epoch length and \(Z\ge A\).

### 1. Diagnostics independent of the fine process

Initialize a separate record per original arm at cost \(o(Kd)\) using the initial median just described. In special epoch j take one check per original arm uniformly shuffled into \(Kn\) slots. On disagreement by more than \(u/2\) with its record replace that arm's record by the median of five fresh singleton observations shuffled into a second \(5Kn\)-slot batch. Other arms keep their records. For the event of a coordinate error above u the recursion of the proposed proof holds **per label** with no K factor
\[
       P_{i,j+1}\le C_u q e^{-z_j}P_{i,j}+C_u q^3 e^{-3z_j},
       \qquad P_{i,0}\le e^{-cZ}.
\]
Thus after the update the probability is at most \(e^{-c z_{j+1}}\). The probability that a given arm ever has a written error above \(u/4\) is at most \(e^{-c Z}+C_u q^3\sum_j e^{-3z_j}\). Otherwise a trigger requires check error above \(u/4\). Since \(q\le d^2\), the expected confirmations per label over all started epochs are \(o(1)\).

Estimate the top mean to accuracy \(3u\) as follows. Partition labels into groups of size at most \(s=\lceil d\rceil\), using \(\lceil K/s\rceil\) groups. Take the highest updated record per group. For \(K\le s\) simply use the highest record as reference. Otherwise compare the representatives by a fresh halving tournament padded by duplicates to the next power of two. Stage l uses \(\lceil 16Kn\,2^{-l/8}\rceil\) slots and the median of five means of \(\lceil 2^{l/2}\rceil\) observations per survivor, with a uniform shuffle in each stage. Keep the top half, finally estimating the last representative by its own stage. The slots fit since the rounded representative count is at most K for large d when \(K>s\). These estimates take \(O(K/s)\) actual probes in total and \(O(Kn)\) slots including filler.

The group of a fixed maximizer starts with a representative of gap at most \(2u\) except with probability \(s e^{-c z_{j+1}}\). At stage l the probability for each current label of error above \(t_l=u2^{-l/16}/100\) is at most \(C_u(q/n)^3 2^{-3l/4}\) by Tmt (2), conditional on the past. Mark the initial representative of the maximizer's group. If dropped, replace the mark by an accurate survivor. The probability that the mark is inaccurate or there is no accurate survivor is bounded by three times the preceding error probability by Markov. This analytic choice of mark only needs past and present data and fixed true means. On success a replacement adds at most \(2t_l\) to the gap. Since \(2\sum_l t_l<u\), the final estimate R is within \(3u\) of \(f_*\) outside an event of probability \(s e^{-c z_{j+1}}+C_u(q/n)^3\).

Use as active arms those whose updated records are at least \(R-8u\), through the epoch before \(N_{j+1}\). Before \(N_0\) all are active. For each fixed label, the probability of being inactive if its true gap is at most \(2u\), or active if its gap exceeds \(12u\), is at most
\[
 p_j=(s+1)e^{-c z_{j+1}}+C_u q^3 e^{-3z_j}.
\]
In particular
\[
 \sum_j N_{j+1}p_j=o(1),\qquad
 \sum_{n\ {\rm dyadic}} p(n)^{1/64}=o(1),
 \quad p(n)=p_j\ \text{on }[N_j,N_{j+1}),\quad p(n)=0\ \text{before }N_0 .
 \tag{A}
\]
The first estimate follows from \(c>1,\gamma<2,q\le d^2\) and large \(C_1\). The second uses only \(O(z_{j+1})\) dyadic epochs per interval.

These diagnostics never inspect the fine estimates or filler responses. Conditional on the diagnostic choices and their observations, the active sets are fixed and fine probe slots keep their independent original laws. Diagnostic batch lengths including filler are fixed in advance.

### 2. One continuing fine tournament

Use Tmt on \(M\in[K,2K)\) labels obtained by padding to a power of two, carrying each original label's activity to its copies. Put \(a=\max(1,\sqrt{Q/M})\), \(e=a/n\). An inactive label represents a deterministic zero arm for this epoch. It receives zero estimates and uses no probes. Map a virtual winner to an arbitrary physical arm when filling the next epoch, at gap at most \(f_*\), its virtual gap. A physical winner fills the next epoch using its actual label regardless of any activity change. Clip all raw fine estimates to \([0,1]\) after each median.

Before \(N_0\) use the usual Tmt calibration epochs with M in place of K. From \(N_0\) onward calibrate exactly at the special epochs. This preserves Tmt (3), since \(N_{j+1}\le N_j^2\) for large d and the last calibration at or after the original first nontrivial calibration is at least \(\sqrt n\). The number of initial calibrations is \(O(1+\log(1+\log d))=o(d)\) since \(\log N_0=O(A+\log d)\) and the first nontrivial Tmt calibration has log of order A. At each later calibration take ordinary Tmt estimates \(D_i^{\rm f}\) for the active labels only. Their expected total probe regret is at most
\[
             C M\sum_{j\ {\rm started}} (12u+p_j)
              \le C' u Kd+o(Kd)
\]
with a coefficient allowed to depend on \(\gamma,c\) but independent of u. No diagnostic record enters the fine estimates.

Choose \(0<\beta<1/2\) with \(1-\beta<c/2\) and put \(\tau_n=n^{-\beta}\). Choose a fixed integer \(b\) with \(b(1/2-\beta)>4\) and increase the fixed Tmt median count and length constant if needed for (2) to give moments through order \(bP\). Keep all Tmt rules except the following initialization upon activation. For a newly active label in epoch n, use
\[
 h_i=(F-D_i^{\rm f}-\tau_n)_+/e,\qquad
 R_i=(|D_i^{\rm f}-\mu_i|-\tau_n)_+/e .
\]
Here F is the previous fine winner estimate. The same epoch always has a fresh regular calibration. For other active labels use the usual previous stage-zero formula. Set \(R_i=0\) elsewhere. Conditional on the diagnostics,
\[
 \|R_i\|_P\le C_b(n/a)\tau_n^{1-b}(q/n)^{b/2}\le n^{-1}
\]
at each activation by the b-th power bound on the excess and Tmt (2), since \(n\ge N_0,\ q\le d^2\) and \(C_1\) can be taken sufficiently large after b. With \(x_i=\Delta_i/e,\ B=|F-f_*|/e\), activation gives
\[
          h_i\le x_i+B+R_i,\qquad
          h_i\ge x_i/2-B-R_i\quad\text{if }\Delta_i\ge4\tau_n.
\tag{B}
\]
For a newly active label of gap below \(4\tau_n\), charge all its fresh probes directly. Its non-ceiling charge if present at stage l is at most \(C n\tau_n2^{l/2}\). If \(U_n\) such labels enter, summing over l bounds this charge by
\[
       C n\tau_n\sum_l 2^{l/2}\min(U_n,M2^{-l})\le C n^{1-\beta}\sqrt{MU_n}.
\]
There is no new activation at \(N_0\). For \(n=N_j,\ j\ge1\), such labels were inactive in the preceding epoch and \(4\tau_n<2u\), so \(\mathbb E U_n\le M p_{j-1}\). Their expected total charge is \(o(K)\), since
\[
      \sum_{j\ge1} N_j^{1-\beta}\sqrt{p_{j-1}}=o(1)
\]
by \(2(1-\beta)<c<3/\gamma\) and sufficiently large \(C_1\). The square root is important when a small set of entrants survives many halving rounds.

### 3. Recovery after missing the maximizer

Continue conditioning on the diagnostics. Call epoch n bad if the fixed original maximizer is inactive. By (A),
\[
        \mathbb E\sum_{n\ {\rm bad}} n
            \le 2\sum_j N_{j+1}p_j=o(1).
\]
Charge bad epochs directly at \(CMn\), in addition to the diagnostic and calibration accounting above. All true gaps, including virtual gaps, are measured from the fixed original \(f_*\), even on bad epochs.

Let \(E_n\) be the sum of the conditional P-norms of the winner's normalized gap and normalized absolute error of F from \(f_*\) after epoch n, plus the largest over labels of the P-norm of the stage-zero error in e units after subtracting \(\eta x_i\) and taking the positive part. The stage-zero error uses that epoch's physical or virtual mean. Set \(E_{1/2}=0\). On a bad epoch \(E_n\le3n/a\) by clipping. On a good epoch, Tmt (4) applies with its first right side replaced by
\[
 L_n=C\{\sqrt{q_n}(1+E_{n/2})^{3/4}
             +n^{-1/16}(1+E_{n/2})^{15/16}\},\qquad
 E_n\le C(1+L_n).
\tag{C}
\]
Here \(q_n\) is the sum of maximal variances over the deterministic epoch divided by \(Ma^2\), so \(\sum_n q_n\le1\). To see this, inactive errors vanish. A still-active label has the original previous stage-zero control. On activation use (B) in the fresh-group bound of Tmt (4), with \(\|R_i\|_P\le1\). The cached estimate has the usual calibration bound because no membership change occurs between calibrations. The mark for Tmt (5) starts at the fixed active maximizer. This proves (C) including the winner term. Conditional on any current priorities, \(L_n\) also bounds each label's full \(S_i\) in P-norm by Tmt §3 since the diagnostics are independent of fine priorities and all current fresh slot assignments.

The sublinear powers in (C) imply \(E_n\le E_{n/2}/2+C\) on good epochs. Put
\[
      H_n=\sum_{m<n\ {\rm bad}}(m/a)\,2^{-\log_2(n/(2m))}.
\]
Then \(E_{n/2}\le C+3H_n\) and \(\sum_n H_n\le2\sum_{\rm bad} m/a\). Call good epochs with \(H_n>1\) affected and the remaining good epochs regular. On affected epochs \(L_n+E_n+E_{n/2}\le C H_n\). On regular epochs
\[
            \sum_{n\ {\rm regular}} L_n^{64}\le C
\tag{D}
\]
by (C). Consequently the sum of \(E_n\) over all nonregular epochs has expectation \(o(1)\). This controls carryover without an observable restart test.

### 4. Survival and summation with changing membership

On regular epochs use the fixed physical gaps of all M padded labels to define the Tmt bands. A virtual label is treated separately, with the one additional fixed gap \(f_*\). For a physical band starting at \(g\le 2u\), let \(m_g\) count all physical gaps up to \(g/4\), whether active or inactive. The probability over diagnostics that fewer than half these labels are active is at most \(2p(n)\) by Markov. On every other diagnostic outcome that is regular, Tmt (7) holds for each active label of the band with \(m_g/2\) in place of \(m_g\) and \(L_n\) in place of \(A_n\), since at least this many better labels are present with their actual means. The priorities are independent even for duplicates.

Therefore the expected band fractions restricted to regular epochs admit exactly the deterministic terms \(C_{gl}\) of Tmt §3 with a larger numerical constant. The sum of the positive excesses across bands is bounded by
\[
 \min\{1,\ C2^l(\mathbb E[{\bf1}_{\rm regular} L_n^P]+p(n))\}.
\]
Its sum over n is \(O(2^{l/64})\). For the \(L_n\) term use the deterministic envelope \(C(\sqrt{q_n}+n^{-1/16})\) on regular epochs in (C), and for the other term use (A). For larger g simply bound the fraction by one, with at most \(O(1+|\log u|)\) such bands. The virtual labels also need only the bound one on their fraction. The normalized gaps within each physical band and the additional virtual gap still double with n whenever present. Thus both estimates of Tmt (8) hold in expectation on regular epochs with an additional \(O(1+|\log u|)\) in their brackets.

Apply Tmt (10) and (11) on regular epochs with these modified bounds. For the large-priority term one may sum over both possible gaps of each label, physical and virtual, dropping membership and regularity indicators. The exponential marginal law is unchanged. The error terms use (D) conditional on the diagnostics. This gives
\[
 \sum_{n\ {\rm regular}}\mathbb E\left[
          x_{\rm winner}+(|F_{\rm next}-f_*|/e-1)_+
                                    \right]\le C_{\gamma,c,u},
\]
where summation over regular epochs means inserting their indicators inside expectation. Adding nonregular contributions using \(E_n\) gives the corresponding bound over all epochs. Hence even with the extra batches the filler cost is \(O_{\gamma,c,u}(Ma)\).

For completeness, the remaining fine probe charges are as follows.

* The Tmt §5 ceiling bound on any good epoch holds with its scalar 1 replaced by \(C(1+E_{n/2})\). This follows from the same fresh-probe test and the unchanged calibration bound, ignoring virtual labels which incur no probes. The additional affected-epoch term sums in expectation to \(O(Ma)\) by the bound on \(\sum H_n\).
* On affected good epochs, apart from the already paid small-gap activations, Tmt (12) and (B) bound the non-ceiling charge divided by \(Ma\) at stage l by \(C2^{-l/2}(1+2^{l/P})(1+E_{n/2})\) in conditional expectation. Here one uses the P-norm for the previous stage-zero excess and \(R_i\), and Hölder for arbitrary sets of \(M2^{-l}\) labels. The sum is \(O(\sum H_n)\).
* On regular epochs, for unchanged active labels use Tmt (12) with the old stage-zero excess alone. For activations with \(\Delta_i\ge4\tau_n\) use (B), which gives the same inequality replacing the excess by \(R_i\). Indeed if \(x_i\) is large and \(h_i<x_i/4\), then \(B+R_i\ge x_i/4\). The activated error averages are bounded by \(2^{l/P}n^{-1}\) and the usual \(\phi\) and scalar terms sum by the preceding estimates. If the predecessor is regular, the old excess above one uses \(2^{l/128}L_{n/2}^{64}\) as in Tmt. Otherwise use \(2^{l/P}E_{n/2}\), summable over such predecessors. All stage terms carry the factor \(2^{-l/2}\), hence sum to a finite constant depending only on the fixed parameters.

### 5. Total cost

The fine cost outside calibrations is \(O_{\gamma,c,u}(Ma)+o(Kd)=o(Kd)\), since \(a=o(d)\). Diagnostics other than the once-per-original-arm checks cost \(o(Kd)\), including the \(O(K/s)\) reference probes per special epoch when \(K>s\). The checks cost at most \(K-1\) each special epoch, even on a truncated batch. Thus the upper bound is
\[
         (K-1)(d/\log\gamma+O(1))+ C_{\gamma,c}u Kd+o(Kd).
\]
Take the limsup, then \(u\downarrow0\) at fixed \(\gamma,c\), then \(\gamma\uparrow2\). Allowing the fine median count to depend on c is harmless in this order of limits. The lower argument above completes the equivalent. This proof is a theoretical extension with large fixed batch sizes. It gives no comparison of reduced implementations.
