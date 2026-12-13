# Reusing a random priority throughout a tournament

Consider the stationary-mean experiment of [the lower bound](LOWER.md), with K arms, independent time vectors in \([0,1]^K\), arbitrary dependence between arms within each time vector, and
\[
                \sum_{t\le T}\max_i\operatorname{Var}(Y_{ti})\le Q.
\]
Write Q for the supplied upper bound capped at \(T/4\) and d for the difference of logarithms in the lower bound. The policy below achieves expected cumulative gap at most a universal constant times
\[
                    \min\{T,\ K(1+d)+\sqrt{KQ}\}.                    \tag{1}
\]
Individual variance information is unnecessary. The numerical constants are very large. The construction is for a rate comparison.

Take \(K\ge2,T\ge K,Q>0\). Otherwise use the trivial horizon bound, or visit each arm once and commit under zero noise. Round K up to a power of two by duplicating any arm. This changes the target bound by at most a constant factor, since copies use different rounds and the per-time maximum variance does not increase. Below K denotes this rounded value. Define
\[
 a=\max(1,\sqrt{Q/K}),\quad J=\log_2 K,\quad k_j=K2^{-j},\quad
 w_j=2^{-j/16},\quad b_j=2^{-j/8}.
\]
Write \(f_*=\max_i\mu_i,\ \Delta_i=f_*-\mu_i\) using the fixed true means. Epochs are indexed by \(n=1,2,4,\ldots\). In epoch n the value unit is \(e=a/n\) and the unknown normalized gaps are \(x_i=\Delta_i/e\).

## 1. Policy

Fix \(P=8192\), an odd integer \(r>100P\), and a numerical integer \(C\ge 8r\). Randomly permute each batch's slots uniformly, including unassigned slots. Fill every unassigned slot with the preceding epoch's winner, initialized arbitrarily. Only designated probes enter the estimates. An estimate with group size m is the median of r averages on disjoint groups of m probes of the arm. If the horizon cuts a batch short, execute its affordable prefix. For the proof append deterministic vectors of the true means after T.

**Occasional calibration.** At epoch 1 and epochs
\[
 n_0,\ n_0^2,\ n_0^4,\ldots,\qquad
 n_0=2^{\lceil\log_2\max(4,K/Q)\rceil}
\]
start with a batch of length \(CKn\). Take one estimate \(D_i\) with group size one for every arm. Continue using the latest such vector until replaced. This takes \(O(K(1+d))\) probes, since only epochs with \(n\le C'T/K+1\) can start, and \(\log n_0\asymp1+\log_+(K/Q)\).

**Previous estimates.** Let \(M_i\) be the last epoch's stage-zero estimate for each arm and F its winner's final estimate. Initialize both to zero. Set \(h_i=(F-M_i)_+/e\). Draw independent unit exponential priorities \(P_i\), independent of previous data. Reuse the same draws throughout this epoch. Start with all K labels.

**Stages.** At \(0\le j\le J\) there are \(k_j\) labels remaining. Provide \(\lceil CK n\,2^{-j/8}\rceil\) slots. For each remaining i do the following.

* If \((F-D_i)/e>n^{7/8}2^{j/4}\), use \(Y_{ij}=D_i\) without any probe.
* Otherwise compute a fresh estimate \(Y_{ij}\) with group size
\[
                 m_{ij}=\lceil n 2^{j/2}(1+h_i)^{-3/2}\rceil .
\]
The probes fit since \(r k_j(1+n2^{j/2})\le 2rKn2^{-j/2}\). At every stage before J retain the top half by
\[
                          Y_{ij}+e w_j P_i,
\]
with fixed ties. At stage J the single remaining arm wins. Use this label's final raw estimate as the next F, and keep all stage-zero estimates for the next M. The total epoch length is \(O(K n)\), including ceilings.

## 2. Error estimates with summable excesses

For a fresh estimate in a batch of length L with sum of maximal variances q, conditional on its starting history, the error E obeys
\[
      \Pr(|E|>t)\le\min\{1,C_r(q/(L m t^2))^{(r+1)/2}\}.              \tag{2}
\]
Conditional on the permutation, Chebyshev bounds a group's failure by the sum of its slot variance bounds divided by \(m^2 t^2\). Distinct groups use independent times. For h specified failing groups expand the product of their sums. Each of the \(m^h\) terms is evaluated on h distinct uniform slots and has expectation at most \((q/(L-h+1))^h\) by expanding \(q^h\). Union over choices of \(h=(r+1)/2\) failures. Thus the error norms through order \(16P\) are bounded by \(C'\sqrt{q/(L m)}\). Below C in estimates can vary.

Let \(q_n\) be the sum of maximal variances in epoch n divided by \(Ka^2\), so \(\sum_n q_n\le1\). The batch lengths are deterministic. The last calibration obeys
\[
             \|\,|D_i-\mu_i|/e\,\|_{16P}\le C n^{3/4}.               \tag{3}
\]
Once \(n\ge n_0\), its epoch is at least \(\sqrt n\). Before \(n_0\) the calibration at epoch one has the extra factor \(\min(1,\sqrt{Q/K})\le C n^{-1/2}\). Apply (2) in either case.

With \(\eta=1/100\) put
\[
 \begin{aligned}
 S_i&=\max_{j:\ i\ {\rm present}}
           (b_j^{-1}|Y_{ij}-\mu_i|/e-\eta x_i)_+,\\
 A_n&=\max_i\|S_i\|_P,\qquad B_n=\|(F_{\rm next}-f_*)/e\|_P .
 \end{aligned}
\]
The maximum defining \(A_n\) is outside the norm. Use zero controls for the epoch preceding epoch one. Then
\[
 A_n\le C\{\sqrt{q_n}(1+A_{n/2}+B_{n/2})^{3/4}
        + n^{-1/16}(1+B_{n/2})^{15/16}\},\qquad
 B_n\le C(1+A_n).                                                   \tag{4}
\]

For a fresh estimate its absolute error in units \(b_j e\) is at most
\(C 2^{-j/16}\sqrt{q_n}(1+h_i)^{3/4} Z\)
for a variable with conditional \(4P\)-norm at most one, by (2). The old scores imply \(h_i\le C(1+x_i+S_i^{\rm old}+|F-f_*|/e)\). Apply Young's inequality to the term involving \(x_i^{3/4}\), subtracting \(\eta x_i\) and leaving at most \(C(2^{-j/16}\sqrt{q_n}Z)^4\). The other terms satisfy the first bound in (4) after integration and geometric summation over j. A label not probed contributes zero to the fresh calculation.

For a cached estimate put \(W=|D_i-\mu_i|/e=n^{3/4}Z\) with \(\|Z\|_{16P}\le C\), and \(\ell=n^{7/8}2^{j/4}\). At \(x_i\ge\ell/2\),
\((2^{j/8}W-\eta x_i)_+\le C(2^{j/8}W)^9\ell^{-8}\).
At smaller gaps reuse requires \(W>\ell/4\) or \(|F-f_*|/e>\ell/4\). In the former event the same ninth-power bound pays for \(2^{j/8}W\). In the latter multiply \(2^{j/8}W\) by \((4|F-f_*|/(e\ell))^{15/16}\) for an upper bound. These two expressions have P-norms at most \(C n^{-1/4}2^{-7j/8}\) and \(C n^{-9/128}2^{-7j/64}(1+B_{n/2})^{15/16}\) by Hölder. They sum geometrically, without independence of F and the old calibration.

To bound \(B_n\), mark a fixed true maximizer. This analysis can use future errors. At stage j at most \(k_j/8\) labels have \(S_i\) exceeding
\(D'_j=(8\sum_i S_i^P/k_j)^{1/P}\).
Use the analogous \(G_j\) with priorities \(P_i\) in place of \(S_i\). If dropped, replace the mark by any survivor meeting both bounds. Otherwise keep it. Its error quantity is at most \(S_*+D_j'\), where the star refers to the starting maximizer. With \(z_j\) the marked true gap in epoch units, direct score comparison gives
\[
 (1-\eta b_j)z_{j+1}
     \le(1+\eta b_j)z_j+b_j(S_*+2D'_j)+w_jG_j .                      \tag{5}
\]
The bound holds also for an unchanged mark. The product of the multiplicative factors is bounded. Since \(\|D'_j\|_P\le C2^{j/P} A_n\) and \(\|G_j\|_P\le C_P 2^{j/P}\), summation gives \(\|z_J\|_P\le C(1+A_n)\). The final estimate's error uses \(b_J(S_*+D'_J+\eta z_J)\), proving (4). Its exponents strictly below one imply uniform boundedness of \(A_n+B_n\) by induction. Substitution in (4) yields
\[
                          \sum_n A_n^{64}\le C.                       \tag{6}
\]
The n's here are dyadic. This use of the variance actually spent in each epoch is important.


## 3. What the persistent priorities buy

Let \(I_j\) be the labels present at stage j. Partition the nonzero gaps into occupied bands \([g,2g)\) with dyadic g starting at 1. Write \(h_g\) for their sizes and \(m_g\) for the number with gap at most \(g/4\), including at least one maximizer. For each i in band g,
\[
       \Pr(i\in I_j)\le \min(1,C k_j/m_g)+C A_n^P .                  \tag{7}
\]
Indeed if \(S_i\le1\), any label l of gap at most \(g/4\) with \(S_l\le1\) and \(P_l>P_i+2\) outranks i at every stage where both are present. The error terms are at most \(b_j(1+\eta x)\) for each contestant and \(b_j\le w_j\). If i is retained, all such labels must still be present by induction. The same priorities are used in every round of thinning.

It is important that errors can depend on the priorities. For the proof, expose all priorities before the tournament and also consider the **potential** estimates of each fixed label in every stage. The following argument spells out the conditioning needed for (7). Conditional on the new priorities only, all older errors, old scores and calibrations have their original distributions, since the new priorities are fresh and do not enter the calibration. At each new stage, given its starting history and these priorities, the exact same slot calculation (2) applies to any present label. The first inequality of (4) therefore holds conditional on **every** choice of current priorities, with the same unconditional controls from the preceding epoch. To avoid equating this common bound with the unconditional norm \(A_n\), from here on enlarge \(A_n\) to the right side of the first inequality of (4), using the original preceding controls. This enlargement still satisfies (6) and bounds the conditional norms. No estimate on an absent label is required.

If \(m_g\ge2k_j\), let U be the \(2k_j\)-th largest priority among the \(m_g\) better labels. When \(P_i<U-2\) and i survives, at least \(k_j\) of these \(2k_j\) labels must have \(S_l>1\) or i must have \(S_i>1\). Conditional Markov gives probability at most \(3 A_n^P\) for these error events. Since the priorities are independent exponentials,
\[
          \Pr(P_i\ge U-2)\le e^{2}\,\mathbb E \exp(-U)
                        = e^{2}\,\frac{2k_j}{m_g+1}.
\]
Here the exponential constant denotes Euler's number, and the final identity follows from the uniform order statistics of the transformed priorities. Smaller \(m_g\) use the trivial probability bound.

For later use let
\[
    C_{gj}=\min\{1,h_g/k_j,C h_g/m_g\}.
\]
Then \(\sum_g C_{gj}\le C(1+j)\). Order the bands from smallest to largest in three separate lists by the exponent modulo three. On any list \(m_g\) is at least one plus the total of the earlier \(h\)'s. Before this running total reaches \(k_j\), sum \(h_g/k_j\) and bound the straddling term by one. After that, use \(\min(1,h/m)\le C\log(1+h/m)\) with the running total as m. The logs telescope to at most \(C\log(K/k_j)\).

Here are two consequences. For \(\phi(x)=x/(1+x)^{3/2}\), and any \(t>0\),
\[
 \begin{aligned}
 \sum_n\mathbb E\frac1{k_j}\sum_{i\in I_j}\phi(x_i)
                      &\le C(1+j+2^{j/64}),\\
 \sum_n\mathbb E\frac1{k_j}\sum_{i\in I_j}x_i\,{\bf1}_{x_i\le t}
                      &\le Ct(1+j+2^{j/64}).                         \tag{8}
 \end{aligned}
\]
The \(C_{gj}\) part of the expected band fraction follows from (7) and the two deterministic count bounds. For a fixed g, the normalized gap \(ng/a\) doubles. Thus the sum over n of the supremum of the first weight in the band is bounded, and for the truncated weight is at most \(4t\). The remaining expected fraction across all bands at epoch n is at most \(\min(1,C2^j A_n^P)\): indeed the fractions sum to at most one, and the positive excesses above \(C_{gj}\) sum to at most \(C K A_n^P/k_j\). Raising this last estimate to power \(1/64\) and using (6) gives a sum at most \(C 2^{j/64}\). This proves (8) without a union bound over K or over the epochs.

## 4. The winner and the value estimate

We show
\[
  \sum_n\mathbb E[x_{\rm winner}]\le C.          \tag{9}
\]
Use a slightly different analysis mark. Start at a fixed maximizer. Write \(V_i=(S_i-1)_+\), \(D_j=(8\sum_i V_i^{P/64}/k_j)^{64/P}\). Then
\[
 \|V_i\|_{P/64}\le A_n^{64},\qquad
 \mathbb E D_j\le C2^{j/128} A_n^{64}.
\]
If the mark is discarded take a survivor of **smallest true gap** among the survivors with \(V_i\le D_j\). There are at least \(3 k_j/8\) qualified survivors. Keep an old mark if retained. Its \(V_i\) at stage j is at most \(V_*+D_j\), with the star denoting the initial maximizer. Denote its normalized gap by \(z_j\).

Set \(\lambda_j=2^{-j/32}\). If \(z_{j+1}\le(1+\lambda_j) z_j\), no extra charge is needed. Otherwise every qualified survivor i has \(x_i\ge z_{j+1}>(1+\lambda_j)z_j\) and outranked the old mark. Using its nonnegative old priority and comparing scores gives
\[
 (1-\eta b_j)x_i\le(1+\eta b_j) z_j
          + b_j(2+V_*+2D_j)+w_jP_i .
\]
Since \(b_j\le\lambda_j\) and \(\eta=1/100\), subtracting the first term on the right leaves a coefficient at least \(\lambda_j/3\) on \(x_i\). Consequently, with a fixed numerical constant C and \(t_j=w_j/\lambda_j=2^{-j/32}\),
\[
 z_{j+1}\le (1+\lambda_j) z_j
   + C(b_j/\lambda_j)(V_*+D_j)
   +\frac{C}{k_j}\sum_{i\in I_j} x_i\,{\bf1}_{x_i\le C t_j(1+P_i)}.   \tag{10}
\]
For clarity, if the error term alone pays half the new gap, increase its coefficient by two. Otherwise each qualified survivor has \(x_i\) bounded by twice its priority-dependent allowance, so their average pays the gap.

The products \(\prod_j(1+\lambda_j)\) are bounded by a numerical constant. The error terms sum in expectation over all epochs and stages by (6). To sum the last term split at \(P_i=4(j+1)\). Below this threshold apply (8) at \(t=C' (1+j)t_j\). The result is summable over j because \(1/32>1/64\). Above the threshold ignore survival. For a fixed nonzero gap and a fixed priority value z, the sum of \(x_i\) over dyadic n with \(x_i\le C t_j(1+z)\) is at most \(2 C t_j(1+z)\). This calculation integrates against the identical marginal exponential law in every epoch, even though the actual priority draws are fresh. Its contribution after summing over labels and dividing by \(k_j\) is at most \(C 2^j t_j(1+j)\exp(-4(j+1))\). This is summable too. Iterating (10) proves (9).

For the scalar estimate only the excess of the error beyond one value unit needs to be summable. The sharper statement for the pair of outputs is
\[
 \sum_n\mathbb E\!\left[x_{\rm winner}
             + (|F_{\rm next}-f_*|/e-1)_+\right]\le C.               \tag{11}
\]
Indeed \(b_J\le1\), \(|F_{\rm next}-f_*|/e\le(1+\eta b_J)z_J+b_J(1+V_*+D_J)\), and \(b_J\mathbb E(V_*+D_J)\le C A_n^{64}\).

## 5. Probes and filler

The previous winner fills at most \(C K n\) slots, paying at most \(C K a\) times twice its previous normalized gap. Equation (11) and the initialization cover all filler calls by \(O(Ka)\).

For a fresh group the ceiling in its size costs at most one additional sample per subgroup. Put \(B=|F-f_*|/e\) in the current epoch. The decision to use a fresh estimate implies
\[
        x_i\le n^{7/8}2^{j/4}+B+|D_i-\mu_i|/e.
\]
Thus the total expected ceiling cost at stage j in epoch n is at most
\[
 C(a/n)\{ k_j(n^{7/8}2^{j/4}+1)+
                 k_j 2^{j/P} n^{3/4}\}.
\]
Use (3), (4), and Hölder over the k selected labels from K for the last term. This sums to \(O(Ka)\).

For the non-ceiling part, old estimation errors give
\(h_i\ge(1-\eta)x_i-B-2S_i^{\rm old}\).
With \(W_i=(S_i^{\rm old}-1)_+\),
\[
   \frac{x_i}{(1+h_i)^{3/2}}
       \le C\{\phi(x_i)+(B-2)_++W_i\}.                              \tag{12}
\]
For example, when \(x_i\) is bounded use \(\phi(x_i)\asymp x_i\). At large \(x_i\) either \(h_i\ge x_i/4\), or the other two terms pay a fixed fraction of \(x_i\). The first epoch uses \(x_i\le1\) directly. The average of \(W_i\) over any selected \(k_j\) labels has expectation at most \(2^{j/128} A_{n/2}^{64}\). The sum of \(\mathbb E(B-2)_+\) is bounded by (11) with the factor two from doubling n. The expected non-ceiling charge at stage j divided by \(Ka\) is therefore bounded after summation over n by
\[
              C2^{-j/2}\{1+j+2^{j/64}+2^{j/128}\},
\]
using (8) and (12). This is summable in j. Adding the calibration cost proves (1).

The only control of reward variance used by the algorithm is the supplied global bound Q. Random slot assignment requires the time sequence of reward laws to be fixed independently of those assignments. No conclusion for an adversary that changes its variance after observing the assignment follows from this proof.

