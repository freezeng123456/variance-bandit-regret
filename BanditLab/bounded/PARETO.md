# A bounded-reward policy with the small-budget crossover

Consider the model of independent reward vectors in \([0,1]^K\) with stationary coordinate means \(\mu_i\), bandit feedback, and a known upper bound Q on the sum over time of maximum coordinate variances. The coordinates within each vector may be dependent. Write \(Q_*=\min(Q,T/4)\), and for \(Q_*>0\) put
\[
 u=\sqrt{Q_*/K},\quad
 d=\left[\log(1+\log_+(T/K))-\log(1+\log_+(K/Q_*))\right]_+ .
\]
Use natural logarithms, \(\log_+ x=\max(0,\log x)\) and \(d=0\) at zero budget.

**Claim.** There is an absolute C and a policy with
\[
              \mathbb E R_T\le C\min\{T,K(1+d)+\sqrt{KQ_*}\}.
 \tag{1}
\]
The policy uses large absolute constants. The distinct ingredients are a sparse refresh of all raw estimates, a randomized tournament with one random priority per arm shared across stages, and a comparison along one randomly chosen path through the tournament. Ranking the raw estimates alone would require a different survival analysis.

Assume \(T\ge K\ge2\) and \(Q_*>0\). At zero budget play each arm once and commit. For \(T<K\) use the trivial bound. Write \(\mu_*=\max_i\mu_i\), \(\Delta_i=\mu_*-\mu_i\), and fix one optimal label \(*\). The analysis uses doubling phases \(n=1,2,4,\ldots\), each of deterministic length between \(Kn\) and \(C Kn\). Stop at the horizon. For the proof extend the final partial phase with independent deterministic vectors at the true means.

## Measurements and schedule

Use \(R=1025\) groups per estimate. An estimate using m slots per group is the median of R group means. In each subblock of length l, the arm labels and probe counts are decided before the subblock. Place all probes and filler actions by a fresh uniform permutation. For any one estimate in that subblock, conditional on entry,
\[
        \|\widehat\mu_i-\mu_i\|_p\le C\sqrt{Q_*/(lm)},
               \qquad 1\le p\le640.
 \tag{2}
\]
Indeed after conditioning on the permutation, a group deviates by more than x with probability at most the sum of its variance bounds divided by \(m^2x^2\). For \(h=(R+1)/2\) specified groups the probabilities multiply by independence across times. Expanding the product of the variance sums gives \(m^h\) terms, each using h distinct slots with expected product at most \((Q_*/(l-h+1))^h\) by sampling without replacement. Here \(l\ge R\). Union over choices of h groups and integration of the tail of order \(2h\) prove (2). This argument accommodates arbitrary revealed history before a subblock, since all future time vectors have fixed laws independent of that history.

Set
\[
 A=\max(1,1/u),\quad S=An,\quad L=S^{9/10},\quad e=u/n,\quad
 x_i=\Delta_i/e,\quad
 J=\lceil\log_2 K\rceil,\quad k_j=\lceil K2^{-j}\rceil.
\]
Here S, L, e and \(x_i\) refer to the current phase. The \(x_i\) are analytical only. Additional constants are
\[
      a=3/2,\qquad b=7/8,\qquad c=(ab)^{-1/2}=4/\sqrt{21}.
\]

1. **Refresh.** At phases \(n=n_h\), starting with \(n_0=1\), take an extra \(RK\) probes in a subblock of length \(RKn\), one slot per group for each label. Store these estimates \(C_i\) until replaced at the next refresh. Set \(n_{h+1}\) equal to the smallest power of two at least \(2 A n_h^2\).
2. **Screen.** At \(n=1\) use \(h_i=0\) for all i. Otherwise use the raw arm estimates \(M_i\) and validated recommendation value F from the preceding phase. Set \(h_i=(F-M_i)_+/e\). Activate labels with \(h_i\le L\). If none qualify, skip the tournament, recommend any single label, fill the tournament subblocks as usual, and set all new raw estimates to \(C_i\). Always validate the recommendation as below.
3. **Tournament.** Draw independent random priorities \(P_i\) for all arms, independent of all previous data, with \(\Pr(P_i>z)=z^{-48}\) for \(z\ge1\). Reuse the same priorities at every stage in this phase. Start with the active set \(U_0\). At stages \(0\le j<J\), take fresh estimates \(F_{ij}\) for all \(i\in U_j\), using
   \[
     m_{ij}=\left\lceil\frac{n a^j}{(1+h_i)^{3/2}}\right\rceil
   \]
   slots per group in a subblock of length \(\lceil4RKn b^j\rceil\). Keep the \(k_{j+1}\) largest scores \(F_{ij}+e c^j P_i\), or everyone if fewer, breaking ties by index. Call the survivors \(U_{j+1}\). Recommend the final survivor. The counts fit because \(k_j\le2K2^{-j}\), \(m_{ij}\le2na^j\), and \(a/2<b\).
4. **Update and validate.** Set the new raw estimate of each active label to its stage-zero estimate. For all other labels use the stored \(C_i\). In an additional block of length \(RKn\), play the recommendation throughout, estimating its mean F with \(Kn\) slots per group. All fillers in every other subblock play the preceding phase's recommendation, arbitrary in phase one. Ignore filler observations.

Every nominal subblock has its prescribed length, including any that require only fillers. The geometric sum of lengths is \(O(Kn)\). On the empty-screen branch use \(U_j=\varnothing\) and charge the recommendation separately. The choice of h uses only the preceding phase, regardless of whether new certificates are collected.

## Uniform accuracy of individual estimates

For every phase let
\[
 V_i=(|M_i-\mu_i|/e-x_i/8)_+,\qquad
 Z_i=(h_i-9x_i/8)_+.
\]
At the first phase set \(V_i=Z_i=0\). We show that their 80th moments are uniformly bounded. For every later phase, in the screening inequality
\[
           Z_i\le V_i+(F-\mu_*)_+/e
\]
the positive term in F is bounded by its fresh validation noise relative to the preceding winner. Its normalized 80th moment is bounded by (2), even if that winner was poor. This direction avoids any dependence on the as-yet unproved quality of the recommendation.

Let \(D=1+\max_i\mathbb E V_i^{80}\), so \(\mathbb E Z_i^{80}\le C D\). For any stage define
\[
 X_{ij}=\mathbf1\{i\in U_j\}
            \left(\frac{|F_{ij}-\mu_i|}{e c^j}-x_i/8\right)_+ .
\]
Interpret this as zero when unmeasured. We have
\[
           \mathbb E[X_{ij}^{80}\mid(P_l)_{l=1}^K]\le C D^{3/4}.
 \tag{3}
\]
Indeed, by (2), after entry the normalized error before subtracting \(x_i/8\) is at most \(Y(1+h_i)^{3/4}\) with \(\mathbb E[Y^{320}\mid\text{entry}]\le C\). One may take Y to be that error divided by the displayed factor. Use \(h_i\le9x_i/8+Z_i\) and \(C Y x_i^{3/4}\le x_i/8+C'Y^4\). The remaining terms are bounded by \(C(Y+Y^4+Y Z_i^{3/4})\). The entry history includes all priorities. The screening errors are independent of the new priorities. This proves (3) without a joint accuracy event across arms.

For an inactive label, the stored certificate comes from some \(n_h\le n<4A n_h^2\). Thus \(n/\sqrt{n_h}\le C S^{3/4}\), and by (2)
\[
 \left\|(C_i-\mu_i)/e\right\|_{640}\le C S^{3/4}.
\]
When \(x_i\ge L/2\), the 80th moment of its excess above \(x_i/8\) is at most \(C S^{(3/4)640}L^{-560}\le C\). When \(x_i<L/2\), inactivity requires \(Z_i\ge 7L/16\). Its probability is at most \(C D L^{-80}\). Hölder bounds the 80th moment of the normalized certificate error times this indicator by
\[
 C S^{60}(D L^{-80})^{7/8}\le C D^{7/8}.
\]
This comparison uses unconditional moments of stored estimates. Conditioning them on later reactivation could be invalid. Since e halves and \(x_i\) doubles at the next phase, the normalized excess doubles for unchanged raw data. Thus the next value of D is at most \(C(1+D^{7/8})\) by the preceding bounds and (3) at stage zero. Induction gives a universal bound. In particular the optimal label is inactive with probability at most \(C S^{-72}\). The empty-screen branch has this same bound.

## Probability of surviving a stage

Use dyadic true-gap bands \([d_0,2d_0)\) with \(d_0=1,1/2,1/4,\ldots\), ignoring empty bands. Write \(N_d\) for the count in a band with lower endpoint d and \(B_d=\#\{i:\Delta_i\le d/4\}\). In this part d is a gap scale, distinct from the crossover in (1). For any i in that band and any \(0\le j\le J\),
\[
 \Pr(i\in U_j)\le C(1+j)k_j/B_d+
                    C[(1+x_i)/L]^{80}.
 \tag{4}
\]
If \(B_d<2k_j\) this is immediate. Otherwise take W equal to the \(2k_j\)-th largest priority among these \(B_d\) better labels. Because \(P_i^{-48}\) is uniform on \((0,1)\), \(\mathbb E W^{-48}=2k_j/(B_d+1)\). The probability \(P_i\ge W/4\) is at most \(4^{48}\mathbb E W^{-48}\) by independence.

For each label l set \(Y_l=\max_{h<j}X_{lh}\), zero for the empty maximum. Conditionally on all priorities, \(\mathbb E Y_l^{80}\le Cj\) by (3). Conditional Markov bounds the probability that \(Y_i\ge W/4\), or at least \(k_j\) of the top \(2k_j\) better labels have \(Y_l\ge W/4\) or are inactive, by
\[
 C j W^{-80}+C[(1+x_i)/L]^{80}.
\]
For inactivity use \(h_l\le9x_i/32+Z_l\) and independence of screening from priorities. If none of these events occurs, at least \(k_j\) better active labels have priority at least W and all measured errors within their tolerances. They strictly outrank i at every earlier stage where i is present, since \(x_l\le x_i/4\) and the priority difference exceeds the two additive errors. Such a label cannot be removed while i survives. This contradicts \(|U_j|\le k_j\). Averaging and using \(W^{-80}\le W^{-48}\) gives (4).

Set
\[
       A_{dj}=\min(1,N_d/k_j,C(1+j)N_d/B_d).
\]
Then
\[
                \sum_d A_{dj}\le C'(1+j)^2 .
 \tag{5}
\]
Split the dyadic bands into three classes by exponent modulo three. Within a class take the bands from small to large gaps, so \(B_d\) includes every prior count. Before the running total reaches \(k_j\), the terms sum to at most two including the crossing band. Later sum \(\min(1,N_d/B_d)\) using \(\min(1,z)\le C\log(1+z)\) and telescope the running counts. The result is \(O(1+\log(K/k_j))=O(1+j)\) before the factor \(C(1+j)\). For bands restricted to \(x_i\le n^{1/4}\), the expected count in \(U_j\) is at most
\[
                    k_j A_{dj}+C N_d n^{-52}
 \tag{6}
\]
by (4), the deterministic list cap, and \(L\ge n^{9/10}\).

## Recommendation and summability

Denote the recommendation by I. We prove
\[
   \sup_n\mathbb E x_I^{32}\le C,\qquad
                  \sum_{n\text{ dyadic}}\mathbb E x_I\le C.
 \tag{7}
\]
If the optimum is inactive, \(x_I\le1/e\le S\), and \(CS^{-72}\) covers both statements. On the other paths mark the optimum initially. Whenever a mark is removed, draw a new mark uniformly among the survivors, using independent coins for analysis only. The final mark equals I. Write \(M_j'\) for the marked label before elimination at stage j. Conditional on the full trajectory without the marking coins, the probability of any particular label i being marked at j is at most
\[
        \mathbf1\{i=*\}+\sum_{l=1}^j k_l^{-1}
        \le\mathbf1\{i=*\}+C 2^j/K .
\]
Indeed a replacement can occur only when exactly \(k_l\) labels survive. Thus \(\mathbb E X_{M_j'j}^{32}\le C2^j\) by (3), taking zero when the optimum is initially absent. This handles selection of the mark even if individual error bounds were proved only marginally.

Write \(r=32\), \(\beta_j=c^{j/2}/8\), \(G_j=(1+2\beta_j)/(1-2\beta_j)\). A replacement i has score at least the old mark's. Using \(P_{M_j'}\ge0\) gives
\[
 (1-c^j/8)x_i\le (1+c^j/8)x_{M_j'}+c^j Z_{ij}',
 \qquad Z_{ij}'=P_i+X_{ij}+X_{M_j'j}.
\]
If \(x_i>G_j x_{M_j'}\), this implies \(x_i\le8 c^{j/2} Z_{ij}'\) because \(c^j/8\le\beta_j\). Let \(D_{jn}\) be the new gap in normalized units when this strict increase occurs and zero otherwise. Since \(\prod_j G_j<\infty\), \(x_I\le C\sum_j D_{jn}\) on the paths with the optimum initially active.

For fixed i, \(\mathbb E(Z_{ij}')^r\le C2^j\) since the priority has finite r-th moment. For each particular arm the conditional probability of becoming the replacement is at most \(1/k_{j+1}\) given the trajectory and preceding mark. Therefore
\[
 \mathbb E D_{jn}^r\le C c^{jr/2}2^j K/k_{j+1}\le C' c^{jr/2}2^{2j}.
 \tag{8}
\]
Put \(\rho=\sqrt c\,2^{2/r}<1\). The first part of (7) follows by Minkowski. For the second part, stages with \(n\le2^{j+1}\) contribute \(O((j+2)\rho^j)\) for this j by (8). For \(n>2^{j+1}\) the portion with new gap \(x_i>n^{1/4}\) contributes at most \(C\rho^{jr}n^{-(r-1)/4}\), summable over both indices.

For the remaining contribution in a band d write \(t=nd/u\), so \(t\le x_i<2t\). Its first moment is bounded by the smaller of
\[
 C t(A_{d,j+1}+N_d n^{-52}/k_{j+1}),\qquad
 C c^{jr/2}2^j(N_d/k_{j+1})t^{1-r}.
 \tag{9}
\]
The first bound uses (6) and uniform replacement. The relevant arms are those with \(x_i\le n^{1/4}\), so only bands with \(t\le n^{1/4}\) need to be considered. The second uses the r-th moment argument in (8) restricted to \(N_d\) labels. The additive error of the first bound costs at most \(C 2^j n^{1/4-52}\) summed over bands, hence is summable for \(n>2^{j+1}\). For the rest use
\[
   \sum_{t\text{ doubling}}\min(at,bt^{1-r})\le C_r a^{1-1/r}b^{1/r},
\]
by splitting at \((b/a)^{1/r}\). The sum over n and d in (9) is thus bounded by
\[
 C c^{j/2}2^{j/r}
 \left(\sum_d A_{d,j+1}\right)^{1-1/r}
 \left(K/k_{j+1}\right)^{1/r}
 \le C'(1+j)^2\rho^j
\]
by Hölder and (5). This proves (7).

## Cost of the probes and all remaining calls

The initial phase costs \(O(K)\). For subsequent phases put
\[
   W_i'= V_i+|F-\mu_*|/e .
\]
These variables have bounded 32nd moments by (7), the validation estimate (2) and the raw estimate bound. Now \(h_i\ge 7x_i/8-W_i'\). For an active label this implies \(x_i\le C(L+W_i')\). Thus the expected total cost from rounding each stage probe count up is at most
\[
 C e L\sum_{j<J}\sqrt{K k_j}\le C' K e L
\]
by Cauchy–Schwarz. Over phases this sums to \(O(Ku A^{9/10})=O(K+Ku)\).

For the unrounded cost put \(f(x)=x/(1+x)^{3/2}\), \(Y_i=(1+W_i')^{3/2}\), so \(\|Y_i\|_{16}\le C\). The cost at stage j is at most
\[
               C u a^j \sum_{i\in U_j} f(x_i)Y_i .
\]
For any fixed subset of m labels with expected survivor count M, the expected sum of their surviving \(Y_i\)'s is bounded by \(C m^{1/16} M^{15/16}\) by Hölder on labels and probability. Consequently the phases with \(n\le2^{j+1}\) contribute at most \(C u a^j (j+2) K^{1/16} k_j^{15/16}\). At \(n>2^{j+1}\), terms with \(x_i>n^{1/4}\) have the additional factor \(f(x_i)\le n^{-1/8}\), summable in n.

For \(x_i\le n^{1/4}\), use (6) and \(f(x_i)\le C f(nd/u)\) in a band d. The errors \(N_d n^{-52}\) inside the count bound cost at most \(C u a^j K n^{-52(15/16)}\), summable over \(n>2^{j+1}\) and j. The main part sums over n using \(\sum_{n\text{ dyadic}}f(nd/u)\le C\) for each d. Hölder over bands then yields
\[
 C u a^j\sum_d N_d^{1/16}(k_j A_{dj})^{15/16}
 \le C' u a^j K^{1/16} k_j^{15/16}(1+j)^2.
\]
The sum over j is \(O(Ku)\) since \(a 2^{-15/16}<1\).

The recommendation's validation block and all fillers in the following phase together cost at most \(C K n\,\mathbb E\Delta_I=C K u\mathbb E x_I\). Summation uses (7). The sparse refresh probes cost \(O(K)\) per refresh. The recursion gives \(\log n_h\ge(2^h-1)\log(2A)\). Every phase started has \(n\le 1+T/K\) since earlier phases used at least \(K(n-1)\) calls. As \(\log(2A)\asymp1+\log_+(K/Q_*)\), the refresh count is \(O(1+d)\). This proves (1). No variance announcements or observations of unplayed arms were used.
