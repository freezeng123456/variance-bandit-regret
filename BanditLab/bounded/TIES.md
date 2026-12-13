# A uniform upper bound with independent time vectors

Assume independent random vectors \(Y_t\in[0,1]^K\) with fixed coordinate means \(\mu_i\) and \(\sum_t\max_i\operatorname{Var}(Y_{ti})\le Q\). The coordinates at a fixed time can be dependent. Only the played coordinate is observed. The learner knows Q. The construction below uses an absolute constant and gives
\[
       \mathbb E R_T\le C\{K[1+\log\log(e+T/K)]+\sqrt{KQ}\}.           \tag{1}
\]
The constant is large. The policy is intended to establish a rate. Its two uses of the independence assumption are the random placement of probes in subblocks and the deterministic accounting of their variance masses.

Write \(a=\max(1,\sqrt{Q/K})\), \(\mu_*=\max_i\mu_i\), \(\Delta_i=\mu_*-\mu_i\). We can take \(K\ge2\). Throughout, C denotes absolute constants that can change between displays.

## Calendar and elementary estimate

Use doubling phases \(\tau=1,2,4,\ldots\). Put
\[
 J=\lceil\log_2 K\rceil,\quad m_j=\lceil K2^{-j}\rceil,\quad
 w_j=2^{-j/32},\quad r_j=2^{-j/64},\quad
 p=256,\quad c=10^{-4},\quad R=4097.
\]
There is one ordinary tournament per phase. At sparse phases \(H_l=2^{2^{l+3}},\ l\ge0\), also run a separate certificate tournament. Every tournament has stages \(0\le j\le J\) of predetermined lengths
\[
                    L_j=\lceil 10R K\tau 2^{-j/8}\rceil.
\]
Thus a phase has length between \(K\tau\) and \(CK\tau\). A partial last phase can be analyzed by padding with exact mean vectors. No future decisions affect earlier actions. Define the deterministic mass
\[
       q_\tau=(Ka^2)^{-1}\sum_{t\text{ in phase }\tau}
                   \max_i\operatorname{Var}(Y_{ti}),\qquad
             \sum_\tau q_\tau\le1.
\]
The policy never uses these masses. This normalization also covers Q equal to zero.

At each stage choose all probe counts before the subblock. Place the probes and filler plays by an independent uniform permutation. An estimate of one label uses R groups of n probe slots each and is the median of their means. Filler observations are ignored. Given the pre-stage history, for any \(1\le s\le 12p\) the error E has
\[
       \|E\|_s\le C\,a\sqrt{q_\tau 2^{j/8}/(\tau n)}.              \tag{2}
\]
Indeed, condition on the permutation and apply Chebyshev to each group. For any \(h=(R+1)/2\) specified groups, multiply the bounds using independence across times. Expand the product of the sums of variance bounds. Each of the \(n^h\) terms uses h distinct uniform slots and has mean at most \((Ka^2 q_\tau/(L_j-h+1))^h\) by direct expansion without replacement. Union over choices of bad groups and integrate the resulting tail with exponent \(2h>12p\). All later uses of (2) are conditional on stage entry. The two tournaments use disjoint slots.

The ordinary tournament uses the currently active labels. A stage list has at most \(m_j\) entries. After scoring it, retain the highest \(m_{j+1}\), or all if fewer. Ties use a fixed rule. The last stage measures the one remaining label. All stage measurements use fresh observations. The **filler distribution** in every subblock of a phase is the distribution computed at the end of the previous ordinary tournament, arbitrary at the first phase. Thus no filler choices require later data. One may sample a single label from this distribution and use it for the entire phase, independently of the new probe randomizations.

## Sparse certificates

At \(H=H_l\) run a tournament starting with all labels using \(n=\lceil2^{3j/8}\rceil\) per group and ranking by the raw estimates. Denote the first-stage estimates by \(A_i\) and the final estimate by F. With \(b_H=aH^{-1/4}\), take
\[
                 S=\{i:A_i\ge F-4 b_H\}
\]
for ordinary tournaments of phases \(2H\le\tau\le H^2\). If empty take all labels. Before the first certificate takes effect all labels are active. Certificate probes cost \(C\sum_j m_j2^{3j/8}\le CK\) per sparse phase.

For each i, the error of \(A_i\) exceeds \(b_H\) with probability at most \(CH^{-3p}\). The same bound holds for \(|F-\mu_*|\). Here are details for the latter. By (2) with moment order \(12p\), a present arm has stage error exceeding \(c_0 b_H w_j\) with probability at most \(C H^{-3p}2^{-36jp/32}\), for a small fixed \(c_0>0\). With failure probability \(CH^{-3p}\) in total, at every stage the best true member has error within this tolerance and fewer than \(m_j/4\) errors exceed it, by conditional Markov and summation. If the best is dropped, one retained arm has an accurate score and gap within \(2c_0 b_H w_j\) of that best. If no elimination occurs there is no loss. Sum over j and include the terminal error, choosing \(c_0\) sufficiently small.

Consequently, for each fixed label with \(\Delta_i\le2b_H\) exclusion has probability \(\le CH^{-3p}\). For each with \(\Delta_i>6b_H\) inclusion has the same bound. The empty-set fallback requires an error at the fixed best or F. No simultaneous accuracy over K labels was used. Put \(s_\tau=b_H\) in these phases and \(s_\tau=a\) in the initial phases. Then
\[
 a\tau^{-1/4}\le s_\tau\le C a\tau^{-1/8}.
\]
The following probabilities are at most \(C\tau^{-3p/2}\) for each fixed i.
* Exclusion if \(\Delta_i\le2s_\tau\), or inclusion if \(\Delta_i>6s_\tau\).
* Being active now and absent in the preceding phase, except at the first phase.

For the first bound use \(\tau\le H^2\). For the change-of-set statement only \(\tau=2H\) matters. The preceding certificate used \(\sqrt H\), and \(6 b_H\le2 b_{\sqrt H}\). Split on whether \(\Delta_i\le6 b_H\). Before the first certificate all labels are present, so the transition into the first certified set poses no problem. In particular a fixed optimal arm is absent with probability at most \(C\tau^{-3p/2}\).

## Ordinary measurements and random shifts

For analysis put \(x_i=\tau\Delta_i/a\). At phase start let M be the preceding final raw estimate, and \(M_i\) its first-stage raw estimate of i, both set to zero when unavailable. For active sites define
\[
 h_i=(\tau/a)(M-M_i)_+,\qquad
 n_{ji}=\left\lceil\frac{\tau 2^{3j/8}}{(1+h_i)^{3/2}}\right\rceil .
\]
At each stage give label i in the list R groups of \(n_{ji}\) slots. These fit by the definition of \(L_j\). Write \(F_{ji}\) for the raw estimate. Draw fresh independent unit exponential variables \(P_i\) for **all** labels once per phase, reused throughout that tournament. Rank stage j by
\[
                         F_{ji}+(a/\tau) w_j P_i .
\]
The final raw estimate is denoted by \(F_{\rm end}\).

Define a computable \(H\ge1\) to be the least integer such that for all j
\[
      \#\{i:P_i>H(j+1)\}\le m_j/32 .
\]
For \(n\ge2\) Markov's inequality and summation over j give \(\Pr(H>n)\le C e^{-n}\). This H concerns the random shifts only and is distinct from a sparse phase length.

For a fixed sufficiently large numerical A, compute the filler distribution as follows. Choose the **first** stage j at which at least \(m_j/32\) labels satisfy
\[
                  F_{ji}\ge F_{\rm end}-2 A H r_j a/\tau.          \tag{3}
\]
Use the uniform distribution on these qualifying labels. The final stage always qualifies. All comparisons in (3) are unshifted.

## Error bookkeeping without a union over labels

Let
\[
 B_0=(\tau/a)|M-\mu_*|,\quad
 W_i=\mathbf1_{i\in S}[(\tau/a)|M_i-\mu_i|-x_i/8]_+ .
\]
For present labels
\[
         7x_i/8-B_0-W_i\le h_i\le9x_i/8+B_0+W_i .
\]
Let \(e_{ji}=(\tau/a)(F_{ji}-\mu_i)\), set to zero if absent, and
\[
 D_i=\sum_{j=0}^J (|e_{ji}|/w_j-cx_i)_+,\quad
 D=(K^{-1}\textstyle\sum_i D_i^p)^{1/p},\qquad
 D_*=D_{i_*}
\]
for a fixed true optimizer \(i_*\). These are analytical variables and may use later measurements. With \(U=1+\mathbb E B_0^p+\max_i\mathbb E W_i^p\), (2) gives
\[
             \max_i\mathbb E D_i^p\le C q_\tau^{p/2} U^{3/4}.      \tag{4}
\]
Indeed, the normalized error \(|e_{ji}|/w_j\) is bounded by
\[
 C 2^{-3j/32}\sqrt{q_\tau}\, Z_{ji}
       [(1+x_i)^{3/4}+B_0^{3/4}+W_i^{3/4}],
\]
where the nonnegative multiplier has bounded conditional \(4p\)-th moment, by division in (2). At zero mass the error vanishes. Use \(z x^{3/4}\le c x+C_c z^4\), then conditional moments and Minkowski over j. No stage selection bias is introduced for a fixed label, because its presence precedes its fresh estimate.

A pathwise bound for the final measurement, when \(i_*\) is active, is
\[
       (\tau/a)|F_{\rm end}-\mu_*|\le C(H+D+D_*).                 \tag{5}
\]
Start with the true optimizer marked. Whenever the mark is dropped select a retained arm with \(P_i\le H(j+1)\) and \(D_i\le C_1 2^{j/128}D\). Such a choice exists since fewer than \(m_j/8\) labels violate these two inequalities, by the definitions and \(p=256\). The mark is used only in a pathwise comparison. Its error at every later stage is bounded by \(w_j(cx_i+C_1 2^{j/128}D+D_*)\). The nonnegative shift of the old mark helps. A replacement's gap satisfies
\[
 x_{\rm new}\le(1+C c w_j)x_{\rm old}
     + C w_j[(j+1)H+2^{j/128}D+D_*].
\]
The product of these multipliers is bounded and the additive series converges. The final error obeys the same bound. This proves (5).

At the next phase, on labels active in both phases the new \(W_i\) is at most \(2 D_i\), since \(c<1/8\). Else bound it by \(2\tau/a\) on the rare entry event. Likewise use (5) for the new \(B_0\) and bound by \(2\tau/a\) when the true optimum was absent. The certificate estimates and (4) yield \(U_{2\tau}\le C(1+U_\tau^{3/4})\). Therefore \(\sup_\tau U_\tau\le C\) by induction. In particular
\[
          \max_i\mathbb E D_i^p+\mathbb E D^p+\mathbb E D_*^p
                     \le C q_\tau^{p/2}.                            \tag{6}
\]

## Probe cost

The ceiling in \(n_{ji}\) costs at most \(CKa\tau^{-1/8}\) per phase from labels with gap at most \(6s_\tau\). For other labels the expected count at stage j is at most \(\min(m_j,CK\tau^{-32})\), whose sum over j is \(O(K\tau^{-16})\) by the geometric mean bound. These costs sum to \(O(Ka)\).

For non-ceiling probes set \(f(x)=x/(1+x)^{3/2}\). The contribution of i at j is bounded by
\[
 C a 2^{3j/8} f(x_i)(1+B_0+W_i)^{3/2}\mathbf1\{i\text{ reaches }j\}, \tag{7}
\]
by the lower bound on \(h_i\). The last factor involving errors has bounded moments through order 64 and is independent of the current shifts.

Use dyadic true-gap bands \([d,2d)\) with counts \(c_d\) and \(b_d=\#\{k:\Delta_k\le d/4\}\). For i in this band, reaching stage j is covered by a shift-only event of probability at most \(C m_j/b_d\), and an exceptional event of probability at most
\[
                      C(q_\tau^{p/4}+\tau^{-16}).                    \tag{8}
\]
To see this, set \(\rho=\min(1,C_2(q_\tau^{p/4}+\tau^{-16}))\). If \(\rho=1\) the claim is immediate. Otherwise treat inclusion of i when \(\Delta_i>6s_\tau\), or \(D_i>1\), as exceptional. Every one of the \(b_d\) competitors now has gap \(\le2s_\tau\). By (6), the expected fraction unavailable or with \(D_k>1\) is \(O(\rho^2)\). More than \(\rho b_d\) such labels is exceptional by Markov. Every remaining competitor with \(P_k>P_i+3\) outranks i at every stage where both are present. This follows by comparing the scores using \(|e_{jk}|\le w_j(c x_k+1)\) and \(x_k\le x_i/4\). Such a competitor cannot disappear while i survives. Hence the count of all \(b_d\) competitors with \(P_k>P_i+3\) is at most \(m_j+\rho b_d\). Conditional on \(e^{-P_i}\), a uniform variable, that count is binomial with success probability \(e^{-3}e^{-P_i}\). Integrating the binomial lower tail bounds the probability by \(C(m_j/b_d+\rho)\), since the integral of each binomial probability over \([0,1]\) is \(1/(b_d+1)\). Split at count \(m_j\) to separate the shift-only event of probability \(C m_j/b_d\) from the additional count interval of probability \(C\rho\). This proves (8).

Exceptional contributions in (7) sum to \(O(Ka)\). Indeed the expected count is at most \(\min(m_j,C K\rho)\). Hölder with exponent 16 over labels and probability, and \(f\le1\), gives an error-weighted count at most \(CK(m_j/K)^{15/32}\rho^{15/32}\). The exponent \(15/32>3/8\) pays for the stage multiplier. The powers of \(q_\tau\) and \(\tau^{-1}\) sum.

For the regular part, independence from the shift-only event bounds the expected error-weighted count in gap band d by \(C c_d\min(1,m_j/b_d)\). It is also bounded by \(C m_j (K/m_j)^{1/16}\) by Hölder because the stage list has size at most \(m_j\). For fixed d, \(f(x_i)\le C f(\tau d/a)\) and this last quantity sums to a constant over dyadic phases. The elementary rank sum is
\[
     \sum_d \min(c_d,m_j,m_j c_d/b_d)\le C m_j(1+j).
\]
Partition dyadic bands by their exponent modulo three and order each class from small to large gaps. Then \(b_d\) includes all previous counts in that class. Before the cumulative count reaches \(m_j\), the capped contribution is at most \(2m_j\). Afterwards use \(\min(1,x)\le C\log(1+x)\) and telescope. Replacing the middle cap by \(m_j(K/m_j)^{1/16}\) costs at most the same multiplicative factor \((K/m_j)^{1/16}\). Summing (7) over j therefore costs \(O(Ka)\).

## Filler cost

It suffices to bound the sum, over phases, of the expected **scaled** gap of a label drawn from (3) by a constant. Its next phase has at most \(CK\tau\) slots, giving the required \(O(Ka)\). Write X for the conditional mean scaled gap in that distribution. When the optimum is present,
\[
                         X\le C_A(H+D+D_*).                         \tag{9}
\]
Indeed (3) and (5) bound a qualifying gap at stage j by \(C_A(H+D+D_*)+C w_j D_i\). The qualifying set has size at least \(m_j/32\), and its average \(D_i\) is at most \((32K/m_j)^{1/p}D\). Use \(w_j(K/m_j)^{1/p}\le C\). If the optimum is absent, \(X\le\tau/a\) and its expected contribution is summable. By (6) and (9) the events \(D+D_*>1\) also contribute a summable amount via Cauchy–Schwarz and \(\sum q_\tau\le1\).

The remaining argument is a comparison with a deterministic tie size. For each positive integer n define
\[
  j_*(n)=\min\{j:\#\{i:x_i\le A n r_j\}\ge m_j/8\}.
\]
It exists because of the optimal arm. Apply it with \(n=H\). We may disregard \(A H>\tau^{3/4}\) at summable expected cost by (9) and the exponential tail of H. For each remaining n, fix a set of \(\lceil m_{j_*}/8\rceil\) labels satisfying the displayed threshold. Their gaps are at most \(a\tau^{-1/4}\le s_\tau\). More than half being absent or having \(D_i>1\) has probability at most \(C(q_\tau^{p/2}+\tau^{-32})\) by (6) and Markov. For the random n, sum the geometric mean of this bound and \(\Pr(H=n)\) over n. By (9) and Cauchy–Schwarz the resulting contribution is summable. From now on use the complementary events.

Every present label from this fixed set with \(D_i\le1\) survives to stage \(j_*\). The true optimizer does as well. At an earlier stage j any such label has \(x_i\le 2^{-1/64} A H r_j\). Except for fewer than \(m_j/8\) competitors, we have \(P_k\le H(j+1)\) and \(D_k\le C_1 2^{j/128}D\). To outrank the designated label such a competitor must satisfy
\[
  (1-cw_j)x_k\le(1+cw_j)2^{-1/64} A H r_j
                    +w_j(1+C_1 2^{j/128}+H(j+1)).
\]
Choose A sufficiently large once and for all. Then \(x_k\le A H r_j\), since \((1+c)2^{-1/64}<1-c\) and the last term divided by \(H r_j\) is uniformly bounded. By minimality of \(j_*\), fewer than \(m_j/8\) such competitors exist. The designated labels cannot be dropped.

Restart the pathwise mark of (5) at the optimum at stage \(j_*\). Summing the tail of the same geometric series gives
\[
          (\tau/a)|F_{\rm end}-\mu_*|\le C H r_{j_*}.
\]
The constant here does not depend on A. The designated surviving labels have raw estimates at least \(\mu_*-(a/\tau)[(1+c)A H r_{j_*}+w_{j_*}]\). For A sufficiently large this verifies (3) for at least \(m_{j_*}/32\) labels. The actual stopping stage l thus satisfies \(l\le j_*\).

By (3) at this stage, each qualifying site has
\[
             x_i\le C_A H r_l+C w_l D_i.
\]
The part with \(D_i>2^{l/128}\) in the last term contributes at most
\[
      C\sum_j (K/m_j) w_j 2^{-(p-1)j/128}\,\mathbb E D^p
           \le C q_\tau^{p/2}
\]
to the expected average, by the qualifying count and (6). For smaller \(D_i\), absorb the term into the first. More explicitly one can bound the average by the sum of twice the actual gaps with \(x_i\le C'_A H r_l\) divided by the qualifying count, plus twice the exceptional term above.

Finally, for each fixed n and l with \(l\le j_*(n)\), every label satisfying \(x_i\le C'_A n r_l\) has true gap rank \(\#\{k:\Delta_k\le\Delta_i\}\le C''_A m_l\). Choose a fixed integer b large enough that \(A r_{l-b}\ge C'_A r_l\) when \(l\ge b\). Minimality at \(l-b<j_*\) proves the assertion there. When \(l<b\) use \(K\le 2^b m_l\). The rank restriction depends only on the true gaps and l, and hence is fixed across phases. For a fixed such label,
\[
     \sum_{\tau:\,\tau\Delta_i/a\le C'_A n r_l}\tau\Delta_i/a
                        \le 2 C'_A n r_l.
\]
There are at most \(C''_A m_l\) eligible labels. Divide by \(m_l/32\), multiply by the uniform bound \(C e^{-n}\) for \(\Pr(H=n)\), and sum over n and l. The result is finite. This proves the filler estimate and (1).

## Scope

The probes at each stage are randomized in advance, with later decisions permitted to depend on earlier stages. The argument does not require independent arms. It would require further work for a noise adversary reacting to the probe order, since (2) and the summable deterministic variance masses are used throughout.
