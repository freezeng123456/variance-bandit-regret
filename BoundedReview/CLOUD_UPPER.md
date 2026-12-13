# A matching upper bound for bounded Matérn clouds

**Claim.** Assume the exact model of [CLOUD_LOWER](CLOUD_LOWER.md), with \(p=m/\nu>0\). In particular, reward vectors are independent across times, their laws are exogenous with stationary means, and only the upper bound \(Q\) on the sum of maximum marginal variances is supplied. There is a horizon-dependent policy, uniform over all known clouds, with
\[
 \mathbb E R_T\le C\{D(1+d)+\min(TB,\sqrt{NQ},T e_\infty)\},
 \quad b=B N^{-1/p},\qquad e_\infty=B^{p/(p+2)}(Q/T^2)^{1/(p+2)}.
\]
Here \(D=B N^{(1-1/p)_+}\) and \(H(v)=1+\log_+v\). At positive Q use
\[
 d=\begin{cases}
 d_N=[\log(H(T/N)/H(Nb^2/Q))]_+,&p\ge1,\\
 d_1=[\log(H(T)/H(B^2/Q))]_+,&0<p<1 .
 \end{cases}
\]
Use \(d=0\) at \(Q=0\). Constants depend only on the fixed kernel, geometry and smoothness. With the cited lower bound this gives the minimax order over clouds. The construction is for existence and has large constants. It makes no numerical performance claim.

Sections 1–8 prove the case \(p>1\). Sections 9–10 modify only the spatial passes, reset schedule and conditioning for the other cases. The essential step is to rebuild an independent spatial filter on a sparse subsequence of finite-arm epochs. Slots unused by the filter are filled by the preceding winner and their data discarded. This makes the filter accurate through the next refresh without paying a logarithmic factor at every depth. Between refreshes a tournament sees the same sites, with inactive sites omitted from score comparisons but counted in its schedule.

## 1. Common estimates

Write \(\mu_*\) for the best mean, \(\Delta_i=\mu_*-\mu_i\) and \(u=\sqrt{Q/N}\). The oscillation is at most \(C B\). Truncate any prescribed schedule at T, executing an affordable prefix. For analysis append deterministic true means thereafter. It suffices to charge the full deterministic lengths of phases or epochs started by T. Except in section 9, all batches have deterministic lengths. The boundaries of finite-arm epochs and tournaments remain deterministic throughout. Additional independent random permutations are used each time.

Set \(P=16,\ R=2048\), and take an odd number \(r=4097\) of groups per median. Conditional on the history before a batch of L slots, assign the required probes, including r disjoint groups of size m for a given estimate, uniformly at random without replacement among the slots. Fill spare slots as specified below. For q the sum of maximum variances over the batch, the median Y of the r group averages has
\[
             \|Y-\mu_i\|_{R\mid\mathrm{past}}\le C\sqrt{q/(Lm)}.       \tag{1}
\]
In fact, conditional on the assignment, Chebyshev gives a group failure bound equal to the sum of that group's slot variances divided by \(m^2 t^2\) at tolerance t. Multiply for \(h=(r+1)/2\) specified groups by time independence. On expansion each product uses h distinct slots, so permutation averaging bounds the mean product of those variances by \(q^h/(L-h+1)^h\). A union bound over failing groups gives a tail at most \(\min(1,C_r(q/(Lm t^2))^h)\), proving (1). Within-round dependence is immaterial. The same proof works after conditioning on fresh priorities and other independent randomness.

Use the stable fixed-size local polynomial designs of [noisy_upper](../BanditLab/noisy_upper.md), section *Local design and approximation*. In an occupied dyadic ambient cell of side \(2^{-j}\), for any nonempty subset G of its sites, a fixed number of pivots suffices for an interpolant S with
\[
             \sup_G |S-\mu|\le A a_j+C\max_{\rm pivot}|Y-\mu|,
 \qquad a_j=B2^{-j\nu}.
\]
This uses degree strictly above \(\nu\), greedy norm-one polynomial pivots and the Matérn Fourier approximation, with constants reproduced. The number of occupied cells is at most \(C(B/a_j)^p\) by smooth chart covering. At each j take a deterministic power of two \(M_j\asymp (B/a_j)^p\) bounding that count.

## 2. One spatial pass

Fix \(0<g\le B\), stopping at \(J=\max\{j:a_j\ge g\}\). At level j allocate a base slot count \(L_j\gtrsim M_j t_j\), with \(t_j\ge1\) an integer. Give each pivot of each nonempty active cell a fresh estimate with group size \(t_j\), in a common batch of \(C_0 L_j\) slots. Numerical constants in slot counts cover rounding, r and the pivot count. Put
\[
                  \sigma_j=\sqrt{Q/(L_j t_j)} .
\]
All active sites enter from level \(j-1\), initially the whole cloud. Fit each active cell and take one fitted maximizer as a candidate. Compare these candidates using the following fresh halving tournament for a reference site y and value F.

Pad by empty labels to \(M_j\) slots in the list. At stage \(\ell=0,\ldots,\log_2 M_j\), with \(k=M_j2^{-\ell}\) labels, use a batch of \(\lceil C_0 L_j2^{-\ell/8}\rceil\) slots and fresh median group sizes \(\lceil t_j2^{\ell/2}\rceil\) on the genuine labels. Retain the top half by score with empties scored at \(-\infty\). At k = 1 return its site y and score F. All probes fit. The total length at level j is \(O(L_j)\).

Let \(E_j\) be the loss in true value from the best candidate to y plus \(|F-\mu_y|\). Then \(\|E_j\|_R\le C\sigma_j\), also conditional on the candidate list and all earlier data. Indeed every genuine score error has conditional R-norm \(O(\sigma_j2^{-3\ell/16})\) by (1). Follow a true best remaining candidate. If it is discarded then every survivor is genuine, and one has absolute error at most twice the sum of all absolute errors at that stage divided by k. Comparing to this survivor bounds the true drop by this average allowance plus the old best's error. The old best was known for analysis before the batch. Sum the norms over stages and include the last score error.

Keep every active i with
\[
                       S(i)\ge F-C_1 a_j
\]
and also y. Split those survivors by next-level cell, or at J return them as the active set \(\mathcal A\). Use a fixed \(C_1>A+4\), increasing it for fixed approximation constants. All ties use a fixed rule.

### Guarantees and their proof

Suppose \(\sigma_j\le C\theta a_j(g/a_j)^{1/4}\), with \(0\le\theta\le1\). For \(\delta=\min_{i\in\mathcal A}\Delta_i\) and some fixed \(C_2\),
\[
\begin{split}
 \|\delta\|_P&\le Cg\theta^{R/P},\\
 \Pr(i\notin\mathcal A)&\le C\theta^R \quad(\Delta_i\le g),\\
 \Pr(i\in\mathcal A)&\le C\theta^R \quad(\Delta_i>C_2 g),\\
 \|\Delta_i{\bf1}_{i\in\mathcal A}\|_P&\le C g.
\end{split}                                                        \tag{2}
\]
The final reference site has expected gap \(O(g)\). The expected total regret of **probes** is bounded by
\[
                         C\sum_{j\le J} M_j t_j a_j .                \tag{3}
\]
Filler costs are accounted for separately.

For details, write \(D_G=A a_j+Z_G\) for the bound on fit error with \(\|Z_G\|_R\le C\sigma_j\) conditional on pre-fit history. For a fixed cell with no active site set \(Z_G=0\). Let x be the best active site entering this level, with gap \(\delta_{j-1}\), initially zero. The local candidate in x's cell loses at most \(2D_{G_x}\), hence
\[
           \Delta_y\le\delta_{j-1}+2D_{G_x}+E_j,\qquad
           F\le\mu_x+E_j .
\]
If x fails the cut, \(Z_{G_x}+E_j\ge c a_j\). Thus the increase of the best surviving gap is at most \(C(a_j+Z_{G_x}+E_j){\bf1}_{Z_{G_x}+E_j\ge c a_j}\). Its P-norm is at most \(C a_j\theta^{R/P}(g/a_j)^{R/(4P)}\) by taking R-th moments. Summing this geometric bound gives the first inequality of (2) at every level. A fixed site with gap at most g can first fail only with the same large-deviation event for its own cell. Summing probabilities gives the second inequality.

The reverse reference bound \(F\ge\mu_x-2D_{G_x}-E_j\) shows that every surviving i in cell G, including a forced y, satisfies
\[
       \Delta_i\le\delta_{j-1}+C a_j+C(Z_{G_x}+Z_G+E_j).             \tag{4}
\]
At J, \(a_J<2^\nu g\), so Markov on the accumulated loss and the R-th moments of the new errors proves the last two assertions of (2). Equation (4) also controls the maximum gap in any given next-level active cell in P-norm by \(C a_j\), since all its sites come from one fixed parent. This applies to each pivot and candidate, without a maximum over cells. The root uses the oscillation bound. At stage \(\ell\) Hölder over the selected k of \(M_j\) candidates therefore bounds the expected sum of their gaps by \(C k\,2^{\ell/P}a_j\). Multiplying by the group size and summing gives (3) since \(1/P<1/2\).

If a requested filter has \(g\ge B\), one may instead retain all sites and return any site as reference, with no calls. All of (2) holds with larger \(C_2\), and the reference has gap \(O(g)\).

## 3. Dense branch

If \(e_\infty\ge B\) the oscillation bound suffices. For \(b\le e_\infty<B\) take \(g=e_\infty\), \(M=(B/g)^p\le N\), so \(\sqrt{MQ}=Tg\). Use one spatial pass with
\[
           t_j=\left\lceil\frac{\sqrt{Q/M_j}}{a_j}(a_j/g)^{1/4}
                       \right\rceil,\qquad L_j=M_j t_j .
\]
Then \(\theta=1\) suffices. Fill spare slots with the preceding level's reference, arbitrary at the root. The preceding reference has expected gap \(O(a_j)\) by (4) and the best-surviving-gap bound. Commit any remaining time to the final reference. Even if the pass is interrupted the expected regret is at most
\[
 C\left\{Tg+\sum_{j\le J}\left[M_j a_j+\sqrt{Q M_j}(a_j/g)^{1/4}\right]\right\}
          \le C\{Tg+M g+\sqrt{QM}\}\le C'Tg .                        \tag{5}
\]
Both sums are geometric because \(p>1\). This also handles continuous optimization by reduction to a sufficiently fine known grid when its effective terminal scale is \(e_\infty\ge B T^{-1/p}\).

## 4. Finite branch and masks

Now \(e_\infty<b\), so the noise term is \(N u=\sqrt{NQ}\). Put \(a=\max(b,u)\). Pad to a power of two \(K\in[N,2N)\) by copies of a site for **finite tournaments only**. Site copies share mask status and receive separate observations. Epochs have dyadic index \(n=1,2,4,\ldots\), value unit \(e=a/n\) and normalized gaps \(x_i=\Delta_i/e\). A **reset** occurs at 1 and at
\[
 s_0=2^{\lceil\log_2\max(4,a^2/u^2)\rceil},\qquad
 s_{\rm next}=2^{\lceil(9/8)\log_2 s\rceil}\quad(s\ge s_0).
\]
At zero noise only reset 1 is used. Each epoch includes a tournament with length comparable to \(Kn\). Thus started epochs have \(n\le C T/N\), and there are \(O(1+d_N)\) started resets since \(\log s_0\asymp H(Nb^2/Q)\) and the log grows geometrically.

At reset s rebuild \(\mathcal A\) from scratch using the spatial pass at
\[
                      g_s=\max(b,a s^{-1/8}).
\]
Use this mask until the next reset. If \(g_s\ge B\) use the no-call option in section 2. Otherwise choose parameters as follows.

* At \(s=1\), \(g_s=a\). Set \(t_j=\lceil a\sqrt{N/M_j}\,a_j^{-1}(a_j/a)^{1/4}\rceil\) and \(L_j=M_j t_j\). This gives \(\theta=u/a\). Fill with the preceding spatial level's reference as in (5). The total expected cost including these fillers is \(O(Na)\), by (5)'s geometric sums with \(Q\) there replaced by \(Na^2\). The length is \(O(N)\) since all \(a_j\ge a\).
* At \(s>1\) use \(t_j=1,\ L_j=\lceil Ns(g_s/a_j)^{1/2}\rceil\), increasing slot constants if necessary. Indeed \(M_j\le C N(g_s/a_j)^p\). The length sums to \(O(Ns)\) and the probe regret is \(O(Nb)\) by (3) and \(p>1\). Now \(\sigma_j/a_j\le s^{-3/8}(g_s/a_j)^{3/4}\), so take \(\theta=s^{-3/8}\). Every spare slot uses the preceding finite winner, with its observation ignored.

The mask at each reset is independent of the past and of all future finite-tournament randomness and reward vectors. Its time slots are deterministic, its probe decisions use only data within the new spatial pass, and filler observations never enter it. It need not be independent of its own reference, used below only as the first filler label.

For **any** dyadic n in this block, also including the next reset index when assessing the old mask, \(\theta\le C n^{-1/3}\). This follows from \(s_{\rm next}\le 2s^{9/8}\) and \(s_0\le C(a/u)^2\). At zero noise the errors vanish. By (2), with \(\delta(\mathcal A)=\min_{i\in\mathcal A}\Delta_i\),
\[
\begin{split}
 \|d_n(\mathcal A)\|_P&\le C n^{-2},
         \qquad d_n(\mathcal A)=n\delta(\mathcal A)/a,\\
 \Pr(i\notin\mathcal A)&\le C n^{-320}\quad (\Delta_i\le g_s),\\
 \Pr(i\in\mathcal A)&\le C n^{-320}\quad (\Delta_i>C_2 g_s).
\end{split}                                                        \tag{6}
\]
Only polynomially small **marginal** errors are asserted here.

## 5. Tournament policy inside each epoch

This adapts the zero-size rule of [larch](larch.md) and persistent priorities of [TOURNAMENT](../BanditLab/bounded/TOURNAMENT.md). Two changes matter. Only active labels have scores. A label without an estimate from the previous epoch starts with a prescribed large gap estimate.

For i in the current mask that was active in the preceding epoch put
\[
         h_i=(F_{\rm old}-M_{i,\rm old})_+/e ,
\]
using its previous stage-zero score M and the previous winner's final score F. For newly active labels, including all labels at initialization, use \(h_i=n^{7/8}\). Draw a uniform random permutation of ranks \(R_i\) on all K labels, independent of everything so far. Set \(P_i=\log(K/R_i)\), reusing the same priorities in every stage of this epoch.

Start all K labels including inactive placeholders. At \(j=0,\ldots,\log_2K\) put
\[
 k_j=K2^{-j},\quad b_j'=2^{-j/8},\quad
 N_j=n2^{j/2},\quad
 m_{ij}=\left\lfloor N_j/(1+h_i)^{3/2}\right\rfloor .
\]
Raise m to at least one on resets. Use \(\lceil C_0 Kn2^{-j/8}\rceil\) slots. Each active label present gets a fresh median with group size m if positive, and otherwise reuses its old M. A zero size can occur only in a nonreset epoch with a valid M. The probes fit since \(k_j(1+N_j)\le 2Kn2^{-j/2}\). The total length is comparable to Kn. Fill spare slots with the preceding epoch's winner, using the initial spatial reference for \(n=1\). Ignore their observations.

Save the stage-zero scores as M for next time. Before the final stage retain the top half by \(Y_{ij}+e b_j'P_i\), with inactive labels scored \(-\infty\). At the last stage return the one remaining genuine label and its score as F. There is always a genuine survivor, and whenever an active marked label is discarded **every** survivor is genuine.

## 6. Conditional error control

Hereafter write \(\beta_j=b_j'\), \(\eta=1/100\), and set
\[
 V_i=\max_{j:\,i\ {\rm active\ and\ present}}
        (|Y_{ij}-\mu_i|/(\beta_j e)-2-\eta x_i)_+ ,
 \quad
 A_n(\mathcal A)=\max_{i,\pi}\|V_i\mid\mathcal A,\pi\|_P,\qquad
 \overline A_n=\|A_n(\mathcal A)\|_P .
\]
Take an empty maximum for \(V_i\) as zero. Here \(\pi\) is the whole current rank permutation, maximized over all its possibilities. The mask is fixed for an entire block. We will show
\[
                             \sum_n\overline A_n\le C.                 \tag{7}
\]

### Winner control at a fixed mask

Let \(D_j=(8\sum_i V_i^P/k_j)^{1/P}\). Mark the best active label \(*\) with deterministic ties. Whenever dropped, replace it by a survivor of smallest true gap among those with \(V_i\le D_j,\ P_i\le\log(8K/k_j)\). There are at least \(k_j/4\) qualified survivors since each restriction excludes at most \(k_j/8\) labels. This analysis mark may use all errors. Its current V is at most \(V_*+D_j\) since \(D_j\) is nondecreasing. For the old marked normalized gap z every qualified replacement i satisfies
\[
       (1-\eta\beta_j)x_i\le(1+\eta\beta_j)z+
              C\beta_j(1+j+V_*+D_j).                               \tag{8}
\]
This follows by score comparison and nonnegativity of the dropped priority. Thus the new marked gap is at most \((1+0.03\beta_j)z+C\beta_j(1+j+V_*+D_j)\), also when retained. The product of these multipliers is bounded. The terminal raw score adds at most \(\beta_j(2+\eta x_{\rm win}+V_*+D_j)\) in normalized estimation error. Since the initial gap is \(d_n(\mathcal A)\) and
\(\|D_j\mid\mathcal A,\pi\|_P\le C2^{j/P} A_n(\mathcal A)\), for fixed L large enough
\[
 \left\|\left(x_{\rm win}+|F-\mu_*|/e-L\right)_+
                \,\middle|\,\mathcal A,\pi\right\|_P
          \le C(A_n(\mathcal A)+d_n(\mathcal A)).                   \tag{9}
\]
The series converges since \(1/P<1/8\). Conditioning on the mask is useful here, as its best label is fixed under that conditioning.

### Recursion

Write \(q_n\) for the deterministic sum of maximum variances over the finite tournament of epoch n divided by \(K a^2\). Then \(\sum_n q_n\le1\). For use in the conditional recursion put
\[
 C_{\rm old}=
 \begin{cases}
 A_{n/2}(\mathcal A)+d_{n/2}(\mathcal A),&\text{nonreset},\\
 \overline A_{n/2}+\|d_{n/2}\|_P,&\text{reset after initialization},\\
 0,&n=1.
 \end{cases}
\]
Old estimates retain precisely their conditional-on-mask laws in the first case and their unconditional laws in the second case. The current permutation is independent in both. With zero terms at initialization define
\[
 H_i=V_{i,\rm old}+(|F_{\rm old}-\mu_*|/e-2L)_+ .
\]
Equation (9) gives \(\|H_i\mid\mathcal A,\pi\|_P\le C C_{\rm old}\). When i was previously active, the old stage-zero bound in the current units reads
\[
 \frac{|M_{i,\rm old}-\mu_i|}{e}
          \le4+\eta x_i+2V_{i,\rm old},\qquad
 (1-\eta)x_i-C-2H_i\le h_i\le C(1+x_i+H_i).                         \tag{10}
\]
For any current active i the upper bound on h continues to hold on adding \(J_i=n^{7/8}{\bf1}_{i\ {\rm newly\ active},\ x_i<n^{7/8}}\) to the right. At a reset with \(x_i<n^{7/8}\) its true gap is below \(a n^{-1/8}\le g_{\rm old}\). Independence of the old mask from the new one and (6) therefore give
\[
                     \|J_i\mid\mathcal A,\pi\|_P\le C n^{-2}.        \tag{11}
\]
For \(n=1\) use \(J_i\le1\), and elsewhere outside resets it is zero.

For fresh probes, (1) and \(m\ge N_j/(2(1+h_i)^{3/2})\) bound the error in units \(\beta_j e\) by
\[
        C 2^{-j/16}\sqrt{q_n}(1+x_i+H_i+J_i)^{3/4} Z_{ij},
\]
with \(\|Z_{ij}\|_{4P}\le C\) conditional on stage history, mask and ranks. Use zero when absent or at zero variance. Young's inequality gives an upper bound
\[
        \epsilon(1+x_i+H_i+J_i)
                   + C_\epsilon 2^{-j/4}q_n^2 Z_{ij}^4 .
\]
Choose fixed small \(\epsilon<\eta\). In \(V_i\) the first constant and \(x_i\) are absorbed, the same remaining H and J serve all stages, and the last terms sum geometrically.

For a reuse in a nonreset epoch let \(W=|M_{i,\rm old}-\mu_i|/e\) and \(B'=|F_{\rm old}-\mu_*|/e\). For a current active i,
\[
                 \|W\mid\mathcal A,\pi\|_{10P}\le C n^{5/9}.          \tag{12}
\]
Indeed sum the possible fresh stage-zero errors at dyadic indices t from the last reset s through \(n/2\), with zero for nonfresh. Each has \(10P\)-norm in the present units at most \(C n(u/a)/\sqrt t\) by (1) with at least one probe per group. No conditioning on the reuse decision is involved. If \(s>1\), then \(s\ge c n^{8/9}\). If \(s=1\), then \(u/a\le C n^{-1/2}\) before the second reset, including zero noise. The geometric sum proves (12). The conditional estimate holds because the mask predates all these fresh observations.

Reuse implies \(U=N_j^{2/3}=n^{2/3}2^{j/3}\le1+x_i+W+B'\). On this event the contribution to \(V_i\) is at most
\[
 C\left\{
    (W/\beta_j)^{10}/U^9
      +(W/\beta_j)((1+B')/U)^{9/10}
 \right\}.                                                        \tag{13}
\]
Indeed one of \(1+B',W,x_i\) must exceed or equal \(U/3\). In the last case positive excess forces \(W/\beta_j>\eta U/3\). By (9), (12) and Hölder, the conditional P-norm of (13) is bounded by
\[
                C 2^{-j/8} n^{-2/45}(1+C_{\rm old})^{9/10}.
\]
For the second term the n exponent is \(5/9-(2/3)(9/10)=-2/45\) and the stage exponent is \(1/8-(1/3)(9/10)<-1/8\). The first term decays faster. No independence between old M and F is required.

Combining the fresh and reuse bounds, maximizing over labels and current ranks, then taking the mask P-norm gives for sufficiently small \(\epsilon\)
\[
 \overline A_n
 \le \tfrac14\overline A_{n/2}
       +C\{n^{-2}+q_n^2+n^{-2/45}(1+\overline A_{n/2})^{9/10}\}.
\]
Here (6) bounds the old d term, the preceding controls are zero at initialization, and \(\|(1+C_{\rm old})^{9/10}\|_P\le (1+\|C_{\rm old}\|_P)^{9/10}\). Sublinearity first gives a uniform bound by induction. Summing over dyadic n now proves (7).

## 7. Which active labels survive

Let \(I_j\) contain only the active labels present at stage j, so \(|I_j|\le k_j\). Partition all fixed positive true gaps into dyadic bands \([g,2g)\). For a band g let \(h_g\) be its size and \(m_g\) the number of labels with gap at most \(g/L_0\), including an optimum, for fixed \(L_0\ge\max(4,C_2)\). The fixed full list includes all copies.

For i in this band
\[
       \Pr(i\in I_j)\le C k_j/m_g + C(\overline A_n^P+n^{-320}).       \tag{14}
\]
For \(\Delta_i>C_2 g_s\) use (6) directly. Otherwise every label counted in \(m_g\) has gap at most \(g_s\). Conditional on any current permutation, each of these better labels has probability at most \(C(n^{-320}+\overline A_n^P)\) of being inactive or having \(V>1\), by (6) and the conditional definition of \(A_n\). This integrates over masks that are independent of the new ranks. Label i itself has the same bound for \(V_i>1\). An active better label with \(V\le1\) and priority exceeding \(P_i+7\) strictly beats i with \(V_i\le1\) at every common stage by the score formula, since \(\Delta_{\rm better}\le\Delta_i/4\). If i survives, all such better labels must have survived too by induction.

For \(m_g\ge2k_j\), take the \(2k_j\) highest-priority better labels. Unless the priority of i is within seven of or higher than their lowest, survival requires \(V_i>1\) or at least \(k_j\) failures among those labels. Conditional Markov bounds these failure events as stated, without any independence of their errors. To bound the remaining rank event, remove i and let U be the rank of the \(2k_j\)-th better label in the permutation of the other \(K-1\). By uniform spacings \(\mathbb E U=2k_jK/(m_g+1)\). Reinserting i uniformly, the requisite event implies rank at most \(\exp(7)(U+1)\), with probability \(O(k_j/m_g)\). Smaller \(m_g\) need only the trivial bound.

Put \(C_{gj}=\min(1,h_g/k_j,Ch_g/m_g)\). Then
\[
                           \sum_g C_{gj}\le C(1+j).
\]
Indeed split bands by exponent modulo a fixed integer \(l\) with \(2^{l-1}\ge L_0\). In increasing order on one list \(m_g\) includes one optimum and all earlier labels. Before that running count reaches \(k_j\), use \(h_g/k_j\), charging the crossing band by one. Afterwards bound \(\min(1,Ch_g/m_g)\) by a constant times the log increase of the running count. This telescopes to \(O(1+\log(K/k_j))\).

The expected band fractions with denominator \(k_j\) have total positive excess over these bounds at most
\(\min(1,C2^j(\overline A_n^P+n^{-320}))\) by (14) and the two deterministic count bounds. Summed over n this is \(O(2^{j/P})\) by taking the \(1/P\) power and using (7). For a fixed band, normalized gaps double each epoch, so the within-band suprema of either \(\phi(x)=x/(1+x)^{3/2}\) or \(x{\bf1}_{x\le t}/t\) sum to a constant for any fixed \(t>0\). Consequently
\[
 \sum_n \mathbb E\frac1{k_j}\sum_{i\in I_j}
                 \left(\phi(x_i)+x_i{\bf1}_{x_i\le t}/t\right)
                      \le C(1+j+2^{j/P}).                           \tag{15}
\]
Gaps of zero have weight zero.

## 8. Winner, fillers and probe costs

Return to the analysis mark from (8). Take \(\lambda_j=2^{-j/32}\). If its next gap \(z'\) exceeds \((1+\lambda_j)z\), every qualified survivor has \(x_i\ge z'>(1+\lambda_j)z\) and (8) bounds
\[
                x_i\le C(\beta_j/\lambda_j)(1+j+V_*+D_j).
\]
This uses \(\beta_j\le\lambda_j\) and \(\eta=1/100\). Either the error terms pay at least half \(z'\) or all qualified survivors have \(x_i\le t_j'=C'(1+j)\beta_j/\lambda_j\). Since there are at least \(k_j/4\) of them, always
\[
 z'\le (1+\lambda_j)z+
        C(\beta_j/\lambda_j)(V_*+D_j)
        +\frac4{k_j}\sum_{i\in I_j}x_i{\bf1}_{x_i\le t_j'} .
\]
The multipliers have bounded product. The initial \(d_n\) terms sum in expectation by (6). The errors sum by (7) and \(\mathbb E(V_*+D_j)\le C2^{j/P}\overline A_n\), conditioning first on the mask. The last terms sum by (15) because \(\beta_j/\lambda_j=2^{-3j/32}\) and \(3/32>1/P\). This proves
\[
                           \sum_n\mathbb E x_{\rm win}\le C.          \tag{16}
\]
Every epoch, including its reset if any, uses \(O(Kn)\) slots. All its fillers after initialization therefore cost in total \(O(Ka)\) by (16), since the preceding winner's normalized gap doubles. The initial tournament fillers cost \(O(Ka)\) by the spatial reference guarantee.

For probes, charge the forced unit of m on resets separately. At reset s and stage j, Hölder and (2) bound the expected sum of gaps over the at most \(k_j\) active labels present by \(C k_j2^{j/P}g_s\). Thus forced units over all resets cost at most
\[
                   C K\sum_s g_s\le C K\{b(1+d_N)+a\}.              \tag{17}
\]
This also covers strongly nonuniform cell populations.

The remaining group size is at most \(n2^{j/2}/(1+h_i)^{3/2}\), so the stage cost divided by \(Ka\) is bounded by a constant times \(2^{-j/2}\) times the average over \(I_j\), with denominator \(k_j\), of \(x_i/(1+h_i)^{3/2}\). For previously active labels (10) gives
\[
                    x_i/(1+h_i)^{3/2}\le C(\phi(x_i)+H_i).
\]
At bounded x use comparability with \(\phi\), while at large x either \(h_i\ge x_i/4\) or \(H_i\) pays a fixed fraction of \(x_i\). The selected H averages are at most \(C2^{j/P}(\overline A_{n/2}+\|d_{n/2}\|_P)\) in expectation by Hölder and (9). Sum this and (15), then sum the geometric weights in j. Newly active labels occur only on resets, have \(h_i=n^{7/8}\), and satisfy \(\|x_i{\bf1}_{i\in\mathcal A}\|_P\le C n\) by (2). Hence their expected average contribution is at most \(C2^{j/P} n^{1-21/16}\) by Hölder and is summable as well. All these probes together cost \(O(Ka)\).

Finally the spatial passes themselves cost \(O(Na+Nb(1+d_N))\) by section 4, with their later fillers already counted. Adding (17) and using \(K<2N,\ a=\max(b,u)\) proves the claim in the finite branch, including \(Q=0\). All variance expenditure variables in the proof are for analysis only.

**Scope.** The geometric cost estimate \(\sum_j M_j a_j=O(M_J a_J)\) uses \(p>1\). At \(p=1\) we need a finer count of first visits. For \(p<1\) repeating a full spatial pass on every fine-scale reset can overcharge the coarsest probes. The next two sections address these issues separately.

## 9. Boundary extension, p = 1

The preceding proof used the crude geometric cost of a spatial pass. Here is a modification for \(p=1\) giving
\[
                         C\{B(1+d_N)+F_{\rm noise}\},
 \qquad F_{\rm noise}=\min(TB,\sqrt{NQ},T e_\infty).
\]
Only the spatial passes change. Two details matter. A ranking can eliminate many candidates in one step when only a fraction of a fresh group would have been needed. Unused slots in the initial pass should be placed at its end, after a good filler has been found.

Use positive real parameters \(v_j,W_j\) with \(W_j\gtrsim M_j v_j\) and define \(\sigma_j=\sqrt{Q/(W_j v_j)}\). In the dense and initial finite passes take \(v_j\) equal to the expression **inside** the ceiling defining \(t_j\) in sections 3 and 4, respectively, and \(W_j=M_j v_j\). The dense branch has \(Q>0\) whenever used. In later finite passes take
\[
           v_j=g_s/a_j,\qquad W_j=Ns(g_s/a_j)^{1/2}.
\]
The condition on W holds and \(\sigma_j/a_j\le s^{-3/8}(g_s/a_j)^{1/4}\) in the latter case. Thus all the previous \(\theta\) bounds hold.

Fit pivots with group size \(\lceil v_j\rceil\), adding \(\lceil C_0 W_j\rceil\) filler slots to the **actual** number of probes before shuffling. If \(v_j\ge1\), use the original candidate halving tournament with group sizes \(\lceil v_j2^{\ell/2}\rceil\) and stage lengths \(\lceil C_0 W_j2^{-\ell/8}\rceil\). If \(v_j<1\), take one preliminary median with group size one per genuine candidate, adding \(\lceil C_0 W_j\rceil\) filler slots as for the fit. Put
\[
       \ell_*=\min(\log_2 M_j,\ \lceil 2\log_2(1/v_j)\rceil),
       \qquad k_*=M_j2^{-\ell_*}.
\]
Keep the best \(k_*\) labels including placeholders as needed. If \(k_*=1\), return this label and its preliminary score. Otherwise begin fresh halving at \(\ell_*\) with the group sizes and lengths above. All these later groups have \(v_j 2^{\ell/2}\ge1\) before rounding.

Conditional on the candidates, each preliminary error has R-norm at most \(C\sigma_j\sqrt{v_j}\). If the true best candidate is dropped, all \(k_*\) survivors are genuine. Some survivor has absolute error at most \((\sum_i |{\rm error}_i|^R/k_*)^{1/R}\). Its R-norm is at most
\[
                C\sigma_j\sqrt{v_j}\,2^{\ell_*/R}\le C'\sigma_j
\]
since \(2^{\ell_*}\le 2/v_j^2\). Comparing to the pre-ranking best controls the loss in the best surviving value. For \(k_*=1\) the same bound controls the selected score error, also if the best candidate survives. The remaining halving argument is unchanged. This proves (2) and (4) with the new parameters.

At most a fixed number of first probes per cell and level are needed for the rounded part of the fit and the preliminary ranking, including the fixed r groups. Among these, all with \(\Delta_i\le C_3 a_j\) cost at most \(CB\) for the **whole pass** by the chart-volume charging argument (9)–(10) of [noisy_upper](../BanditLab/noisy_upper.md). That proof uses only bounded multiplicity at each spatial cell, the gap bound there, and the Sobolev norm. It applies to the last level as well. For the other first probes, (4) at the fixed parent cell and the P-norm bound on the previous best loss give expected gap times the exceptional indicator at most
\[
                    C\{g+a_j(g/a_j)^{1/4}\}.
\]
Indeed above a sufficiently large \(C_3a_j\) the constant multiple of \(a_{j-1}\) in (4) is absorbed by half the gap, leaving only the error terms and the best loss. The root needs no exception. Summing over \(M_j\asymp B/a_j\) cells and all levels costs \(O(B)\).

Other probes cost \(O(\sum_j M_j v_j a_j)\) by the same selected-candidate Hölder bound as in section 2. This is \(O(\sqrt{MQ})\) for the dense pass, \(O(Na)\) for the initial finite pass, and \(O(B)\) at every later reset. Initial or dense filler lengths at level j are bounded by \(C(W_j+1+\log M_j)\), since the preliminary batches add only the prescribed number of empty slots. With the preceding spatial reference as filler their cost is \(O(B+\sum_j W_j a_j)\), within those same bounds including the deterministic B. Later reset fillers use the old finite winner as before.

Lengths depending on the current candidate sets do not alter (1). Condition on the starting time and history of each batch and use the global deterministic Q bound. The entire pass length is bounded by \(C\sum_j(M_j+W_j)=O(Ns)\) at finite reset s. Reserve this deterministic upper length and pad **at the end** with the final spatial reference at initialization or the preceding finite winner later. Initialization adds \(O(Na)\) in expectation. No filler observations are used. The deterministic boundary keeps each mask independent of old and future tournament data as required in section 4. Dense optimization simply commits the remaining time to its reference. This repairs the two geometric sums at \(p=1\). Sections 5–8 now apply unchanged.

## 10. Smooth regime extension, 0 < p < 1

Here the target is \(C\{B(1+d_1)+F_{\rm noise}\}\). The original spatial pass of section 2 suffices, with the exponent \(1/4\) in its accuracy factor \((g/a_j)^{1/4}\) and the two initial group-size inflation factors \((a_j/g)^{1/4}\) replaced by \(\alpha=p/4\). Increase R to \(\lceil2048/p\rceil\) and r to \(2R+1\), keeping \(P=16\). The summation in (2) is valid since \(R\alpha/P>1\). The dense proof now charges \(O(B)\) for \(\sum_j M_j a_j\), and the square-root sum still converges since \(\alpha<p/2\). This gives \(O(B+T e_\infty)\) in its nontrivial branch.

For the finite branch keep \(b=B N^{-1/p}\) and **change** \(a=\max(B/N,u)\). In particular \(b\le a\). Define
\[
        r_1=B^2/Q,\qquad
        d_f=\left[\log\frac{H(T/N)}{H(r_1/N)}\right]_+ .
\]
At zero noise take \(r_1=\infty\) and both logarithmic costs zero. Use the fine reset schedule of section 4 with this a, whose count is \(O(1+d_f)\) since \(a^2/u^2=\max(1,r_1/N)\). Use the same \(g_s=\max(b,a s^{-1/8})\). For later fine passes replace their lengths by
\(L_j=\lceil Ns(g_s/a_j)^{2\alpha}\rceil\).
These dominate \(M_j\) up to constants, and \(\sigma_j/a_j\le s^{-3/8}(g_s/a_j)^{1-\alpha}\), sufficient for (6). The first pass of section 4 still has probe and filler cost \(O(B+Na)=O(Na)\) and length \(O(N)\). The later probe cost is \(O(B)\) per full pass.

Two elementary comparisons will be useful. For positive Q,
\[
       d_f\le d_1+\log H(\min(N,r_1)),\qquad
       N b(1+d_f)\le C_p B(1+d_1).                                  \tag{18}
\]
Indeed \(H(T/N)\le H(T)\) and \(H(r_1)/H(r_1/N)\le H(\min(N,r_1))\) by the definition of H. For the second bound use \(Nb=B N^{1-1/p}\) with negative exponent. If \(r_1\le\sqrt N\), then \(B\log H(\min(N,r_1))\le CNu\), since \(Nu=B\sqrt{N/r_1}\). Consequently even full spatial passes on every fine reset are affordable in this case. Equations (6)–(17) apply with this a and \(d_f\) in place of \(d_N\) in (17), paid by (18).

### Two kinds of reset for \(r_1>\sqrt N\)

Hold a coarse mask \(\mathcal C\) fixed between coarse resets. Build it independently from the entire cloud to target
\[
                      c=B N^{-1/8},\qquad
          j_c=\max\{j:a_j\ge c\}.
\]
Here \(a\le c\) since \(u=B/\sqrt{Nr_1}\). Coarse reset indices are 1, \(2^{\lceil\log_2\max(4,r_1)\rceil}\), and then the same \(9/8\)-power recurrence as in section 4. At zero noise only 1 occurs. Their count is \(O(1+d_1)\). Use the **union** of coarse and fine reset indices for rebuilding the fine mask and for the forced unit rule in the tournament. The gaps between these combined resets satisfy every upper bound used for cache age or mask error in sections 4 and 6. In particular the first scheduled fine reset occurs no later than the first scheduled coarse reset after 1.

At a coarse reset t use section 2 with \(g=c,\ t_j=1,\ L_j=t M_j\) through \(j_c\), retaining \(\mathcal C\) and a reference. Its length is \(O(Nt)\) and the probe cost is \(O(B)\) per coarse reset. At \(t=1\) use preceding spatial references as fillers, also costing \(O(B)\). At later t fill with the preceding finite winner and ignore its observations. The accuracy factor can be taken as \(\theta_c=r_1^{-1/4}t^{-1/2}\) since
\[
      \sigma_j/a_j\le (\sqrt Q/c)t^{-1/2}(c/a_j)
                 \le r_1^{-1/4} t^{-1/2}(c/a_j).
\]
For any dyadic n through the next coarse reset, \(\theta_c\le C n^{-1/4}\). Hence for \(\delta_c=\min_{i\in\mathcal C}\Delta_i\),
\[
        \|\delta_c\|_P\le C a n^{-3R/(16P)},\qquad
        \Pr(i\notin\mathcal C)\le Cn^{-320}\quad(\Delta_i\le c).     \tag{19}
\]
For the first bound use (2) with \(c/a\le N< r_1^2\). One quarter of the power \(\theta_c^{R/P}\) absorbs \(r_1^2\), since \(\theta_c^{R/(4P)}\le r_1^{-R/(16P)}\). The remaining three quarters give the n decay. At zero noise these errors are zero.

At each combined reset s rebuild a fine mask \(\mathcal A\) using only \(\mathcal C\) as its initial set. Start at depth \(j_c\) itself and continue through \(J(g_s)\), where \(g_s\le a\le c\). Use the fine parameters already described, using the following fillers. At \(s=1\), fill only the first fine level \(j_c\) with the coarse reference, then fill each subsequent fine level with the preceding fine level's reference. These fillers cost \(O(a_j)\) per slot in expectation by (4) relative to \(\mathcal C\) and (19). At all later resets fill every fine level with the old finite winner. No fine probe depends on a filler observation or on the coarse reference. The fine batches occupy deterministic time intervals and use fresh randomness.

Conditional on \(\mathcal C\), the optimum for the fine filter is the best site of \(\mathcal C\). The proof of (2) gives all the loss and exclusion bounds relative to this optimum, since it uses only the fit errors and comparisons. In particular a fixed \(i\in\mathcal C\) of global gap at most \(g_s\) has conditional exclusion probability at most \(C n^{-320}\) through the next combined reset, uniformly in \(\mathcal C\). This follows also when \(s=1\), since \(u/a\le C n^{-1/2}\) up to that reset. Combining with (19) gives the first two bounds of (6) for the fine mask. For its last bound, a global gap greater than \(2C_2 g_s\) leaves a relative gap greater than \(C_2 g_s\) unless \(\delta_c>C_2g_s\). Since \(g_s\ge a n^{-1/8}\), (19) and Markov bound that probability by \(O(n^{-3R/16+P/8})=O(n^{-320})\). Increase \(C_2\) accordingly in the survival argument. Also \(\|\Delta_i{\bf1}_{i\in\mathcal A}\|_P\le Cg_s\) by the relative bound and (19).

For the fine probe regret, the initial occupied cells at depth \(j_c\) have maximum active gap with unconditional P-norm \(O(c)\) by (4) in the coarse pass, cell by cell. This replaces the root oscillation bound in (3). At later depths use (4) in the fine pass and add \(\delta_c\), of P-norm at most \(C g_s\). Therefore every later fine reset has probe cost at most
\[
                 C\sum_{j\ge j_c}M_j a_j
                       \le C_p B N^{-(1-p)/8}.
\]
The number of these resets is \(O(1+d_f+d_1)\), so (18) absorbs them into \(O_p(B(1+d_1))\). The initial fine pass still costs \(O(Na)\) by the geometric square-root sum and \(\sum M_j a_j=O(B)\). The forced finite-tournament probes use (17) over the combined schedule and are covered by (18).

### Conditioning when consecutive fine masks share the same coarse mask

In section 6 condition on the **pair** \((\mathcal C,\mathcal A)\) in place of the single mask, taking \(\overline A_n\) over the pair. All ordinary epochs and resets with a fresh coarse mask obey the preceding proof verbatim. At a fine-only reset the new fine mask is independent of all earlier tournament data and the old fine mask **conditional on** \(\mathcal C\). This follows from deterministic slot boundaries, independent time vectors and discarded filler observations. In the definition of \(C_{\rm old}\) use in this case
\[
      \left(\mathbb E\!\left[
         ( A_{n/2}(\mathcal C,\mathcal A_{\rm old})
           +d_{n/2}(\mathcal A_{\rm old}) )^P
                         \,\middle|\,\mathcal C\right]\right)^{1/P}.
\]
Its P-norm has the same bound by iterated expectation. For (11) any newly active i necessarily belongs to the shared \(\mathcal C\). If \(x_i<n^{7/8}\), it was eligible for the *old* fine filter's conditional small-gap guarantee, so its conditional probability of previous inactivity is at most \(C n^{-320}\), even given the new pair and priorities. This is the only place where unconditional single-site exclusion estimates would not suffice. All remaining estimates (7)–(16) are unchanged. Total epoch lengths are still \(O(Kn)\), so (16) pays for all later filler calls across both kinds of reset. This proves the smooth-regime bound.
