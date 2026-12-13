# Expected predictive variance on a Matérn cloud when p > 1

**Claim.** In the model of [CLOUD_LOWER](../CLOUD_LOWER.md), keep the stationary means, known cloud of \(2\le K=N\le T\) sites and \(p=m/\nu>1\). Minimize losses via \(1-Y\). Replace exogenous independent vectors by a public-history law sampled before the fresh action, with fixed conditional means and \(\mathbb E\sum_t v_t\le Q\) supplied, \(v_t\) the maximum predictive coordinate variance. Only the budget along the actual policy is needed. Private past randomness must leave the current kernel unchanged conditional on public history.

Put \(H(x)=1+\log_+ x\), and write
\[
 b=B K^{-1/p},\quad L=H(T/K),\quad q=Q/(K b^2),\quad
 D=H(Tb/\sqrt{KQ}),\qquad e_\infty=B^{p/(p+2)}(Q/T^2)^{1/(p+2)}.
\]
For \(e_\infty< b\), there is a policy with expected regret at most a constant times
\[
 \min\left\{Tb,\;
 Kb\left(1+\frac{L}{\log(e+L/q)}\right)+\sqrt{KQ}
 +\min\{\sqrt{KQD},\; K H(Tb/K)\}\right\}.                     \tag{1}
\]
Use zero noise terms and zero fraction at \(Q=0\). For \(e_\infty\ge b\) the bound is \(O(T\min(B,e_\infty))\). Thus in all cases this achieves the requested maximum of the finite-width rates over \(2\le M\le K, b_M=B M^{-1/p}\). In the first case just take \(M=K\). In the second, round \((B/e_\infty)^p\) up with a minimum of two and use \(\sqrt{MQ}\) capped at \(T b_M\) there. This proof is an upper bound. Constants can depend on p and fixed geometry.

The argument uses the regularizer inequalities and tuning of [WIDTH](WIDTH.md), the deterministic approximation of [CLOUD_UPPER §1](../CLOUD_UPPER.md), and spatial elimination as in [CLOUD_ADAPT §2](../CLOUD_ADAPT.md). The finite-width regret statement alone would not justify using a random mask. An unlucky outlying site can survive and then be selected adaptively. Sections 3–5 give the required policy extension, keeping only first-moment estimates for each fixed site.

## 1. Randomized probes with a bound for each position

A stage takes M list positions, a time scale \(W\ge Mn\) and integer \(n\ge1\), all fixed on entry. Positions may repeat a site. Use fresh private coins. Filler plays may run another policy. Ignore their measurements for the stage. To analyze interrupted procedures, append deterministic mean vectors after the horizon and perform the rest of any started pass for accounting.

At substage h, initially at most \(\lfloor M/16^h\rfloor\) positions are unresolved. Give each such position a fresh group of size \(m=n2^h\). While more than \(\lfloor M/16^{h+1}\rfloor\) remain unresolved, draw each unresolved position with probability \(m^2/(Wn)\) per slot, filling spare probability with the filler. Return the sample average of each completed group and remove it immediately. At substage end discard partial groups and repeat with the unresolved positions.

Total probe probability is at most one. While the substage runs, probe probability is at least \((M/16^{h+1})m^2/(Wn)\). Total probes are at most \((M/16^h)m\), giving conditional expected duration \(O(W2^{-h})\) by summing over slots. The expected duration of the full stage is \(O(W)\) given entry. Symmetry of the fresh assignment mechanism gives each position probability at most \(16^{-h}\) to reach h, so its expected probe count given entry is \(O(n)\).

For any position i fixed on entry (including a measurable choice from the list), with estimate error \(E_i\), one has
\[
   \mathbb E E_i^2\le Q_{\rm stage}/(Wn),\qquad
   Q_{\rm stage}=\mathbb E\sum_{t\in\rm stage}v_t .              \tag{2}
\]
The same holds conditionally on entry with conditional expected spend. At each h drop the indicator of group completion when bounding that substage's contribution by the square of the stopped partial centered sum divided by \(m^2\). The martingale isometry charges each running slot at most \(v_t/m^2\) times its conditional probability of selecting i, at most \(m^2/(Wn)\). Sum over h. All random starts can be accounted for by indicators before their slots. One could restrict the spend in (2) to slots in running substages, including their fillers. With several interleaved procedures we only sum this bound over disjoint estimation stages.

## 2. One pass

Write \(\mu_*=\min_i\mu_i\), \(\Delta_i=\mu_i-\mu_*\) and fix an optimal star. Let \(0<g\le B, M=(B/g)^p\), integer \(n_0\ge1\), and \(W\ge M n_0\). Denote by \(Q_{\rm pass}\) the expected variance spend, including fillers. Assume \(Q/(Wn_0)\le g^2\). The following pass has conditional expected length \(O(W)\) on entry and expected regret on **probes** at most \(C M n_0 g\), unconditionally. If its fillers play the previous level's reference, arbitrary at the root, total expected cost is \(O(Wg)\). The output is an active set A, a reference y and estimated loss F. There exist nonnegative analytical charges G and \(Z_i\) with
\[
 |F-\mu_*|+\Delta_y\le C_0g+G,\qquad
 g\mathbf1_{*\notin A}\le G,\qquad
 \Delta_i\mathbf1_{i\in A}\le C_0g+G+Z_i,\qquad
 \mathbb E(G+Z_i)\lesssim Q_{\rm pass}/(W n_0 g)                 \tag{3}
\]
for each fixed i. Use zero costs, charges and spend for absent passes. No conditional bound \(Q\) at entry is asserted.

Use levels \(\alpha=B2^{-j\nu}\ge g\), ratio \(x=\alpha/g\) and \(s=(p-1)/4\). A fixed power of two \(M_j\asymp M x^{-p}\) bounds the occupied cells. At that level use
\[
              W_j\asymp W x^{-1-s},\qquad n_j=\lceil n_0 x^s\rceil.
\]
Take the constants large enough for the list sizes including padding. This is possible because \(1+2s\le p\). In particular \(W_j n_j\alpha\gtrsim Wn_0g\).

Start with all sites active. In each nonempty active cell choose a bounded number of polynomial pivots on the active subset before sampling. Estimate all pivots in a single stage (2) with \(W_j,n_j\), padding by the prior reference. The fit P has error on cell U at most \(A'\alpha+Z_U\), where \(Z_U=C\sum(E_i-\alpha)_+\) over its pivots, zero for empty cells. This follows from stable interpolation and deterministic approximation. Choose one fitted minimum per occupied active cell. Pad by the previous reference to \(M_j\) labels, using an arbitrary root site at initialization. Run a halving tournament retaining the lower half of fresh estimates. With \(k=M_j2^{-\ell}\) survivors, including k = 1, estimate them using
\[
 W_{j\ell}\asymp W_j2^{-\ell/4},\qquad
 n_{j\ell}=\lceil n_j2^{\ell/2}\rceil,\qquad
 u_\ell=\alpha2^{-\ell/8}.
\]
The last label and score are the reference y and F. Keep it and every active i with \(P(i)\le F+C_1\alpha\) for a sufficiently large fixed constant. Iterate the levels.

Here are the detailed charges. For a true best entrant h (favoring the fixed star), the candidate from its cell loses at most \(2A'\alpha+2Z_{U_h}\). At any halving step the drop from the best remaining label r is at most \(E_r+2k^{-1}\sum_i E_i\) by comparing to a retained label with error no larger than the retained average. Include the final score error. Hence the total tournament drop plus final absolute score error is at most \(C\alpha+U_j\), where
\[
 U_j=\sum_{\ell}\left[(E_r-u_\ell)_++2k^{-1}\sum_i(E_i-u_\ell)_+\right].
\]
By (2) and \((z-u)_+\le z^2/u\),
\[
 \mathbb E(Z_{U_h}+Z_U+U_j)\lesssim Q_j/(W n_0 g)
\]
for each fixed cell U, where \(Q_j\) is expected level spend. Indeed each r and the cell of h are fixed when needed, and \(W_{j\ell} n_{j\ell}u_\ell\gtrsim Wn_0g\). No maximum over cells is used.

If h is removed, \(Z_{U_h}+U_j\ge\alpha\) since \(F\ge\mu_h-\alpha-U_j\) and \(C_1>A'+2\). Charge an increment \(C'(Z_{U_h}+U_j)\) at this level. Their sum so far bounds the current best surviving gap, and also \(g\mathbf1_{*\text{ removed so far}}\), by increasing \(C'\). The upper bound on F from the candidate in h's cell now gives \(|F-\mu_*|+\Delta_y\le C\alpha+G\) and every survivor in U has \(\Delta_i\le C\alpha+G+Z_U\) with G the accumulated charges, enlarged by an absolute factor. At the last level \(\alpha\asymp g\), proving (3).

The expected maximum entrant gap of each fixed cell is \(O(\alpha)\) by its fixed parent's bound and \(Q/(Wn_0g)\le g\), with oscillation at the root. Thus expected average gap of each initial list is \(O(\alpha)\). This persists through halving. Pair each retained label with a discarded label. By score order the retained label's gap is at most its partner's plus their two errors. Thus the new average gap is bounded by the old plus the old average absolute error. By (2) the expected increase at step \(\ell\) is \(O(\alpha2^{-\ell/8})\), summable. Conditional expected probes per position from §1 then give expected level probe cost \(O(M_j n_j\alpha)\), since \(k n_{j\ell}\lesssim M_j n_j2^{-\ell/2}\). Summing uses \(1+s-p<0\). Durations sum to \(O(W)\) given pass entry, and preceding-reference fillers cost \(O(\sum_j W_j\alpha)=O(Wg)\) in expectation, since the reference is fixed before each level. The same estimates hold on started passes by charging their affordable prefixes to extended passes.

**Single pass cap.** For \(g=\max(b,e_\infty)\le B\), take \(W\asymp T\), \(n_0=\lceil T/M\rceil\). Then \(M\le K\le T\) and \(Q/(W n_0)\le g^2\). Use preceding-reference fillers and commit to y. The expected cost is \(O(Tg)\), by (3). For \(e_\infty>B\) oscillation suffices. For \(Q=0\), instead take \(g=b,n_0=1,W=K\), then sample all surviving sites once and commit to their best. The star survives and all such gaps are \(O(b)\), so the total cost is \(O(Kb)\).

## 3. Sparse rebuilds and finite-policy interface

Assume \(0<Q\), \(e_\infty<b\). The full-range option \(O(K H(Tb/K)+\sqrt{KQ})\) follows already from [CLOUD_ADAPT](../CLOUD_ADAPT.md) if \(Tb\ge K\), since then its S is K. Otherwise the single pass cap covers this option. For the remaining bounds use settings \(b\le a\le1\), \(0<c\le a\), \(\rho\ge\sqrt e\) as in WIDTH, with \(f=a/(Tb)<1/K\) and \(L_a=H(Tb/(Ka))\). We will obtain
\[
 O\left(Ka[1+L_a/\log\rho]+cK L_a+Q/a+\rho Q/c\right).          \tag{4}
\]
Use \(g=b\), \(n_0=\lceil a/b\rceil\), \(W_0=K n_0+Q/(n_0 b^2)\), \(W_j=W_0\rho^j\), now indexing passes by j. Run pass 0 with preceding-reference fillers. After completing pass j, run \(\lceil W_j\rceil\) dedicated slots of the finite policy using that pass's output. Then build pass \(j+1\), using the same finite policy with the old output in all filler slots. Keep the finite policy state across all pass changes. Each filler designation precedes the fresh finite-policy action coin. Only one observation is made per round. The preceding level's reference remains a padding label inside every pass, regardless of what the fillers do.

The number of started passes is \(O(1+L_a/\log\rho)\), since \(W_0\ge Ka/b\). Cost outside finite slots is \(O(W_0 b+Ka[1+L_a/\log\rho])\), covered by (4). For each completed mask j the conditional expected number of finite slots using it is at most \(C W_{j+1}\) given its completion history. Set charges to zero on uncompleted masks. From (3) and disjointness of the passes,
\[
 \mathbb E\sum_{t\text{ finite}} (G_t+Z_{it})\lesssim \rho Q/a,
 \qquad
 \sum_j \mathbb E(G_j+Z_{ij})\lesssim Q/(W_0 n_0 b)\le b,          \tag{5}
\]
where slot subscripts refer to the current mask's charges, and i is any fixed label. The first inequality uses conditional duration, the second counts each mask only once. In particular
\[
   \mathbb E\max_j\big\{\Delta_i\mathbf1_{i\in A_j}\big\}\lesssim b
                                                                  \tag{6}
\]
for each i. All charges are measurable at the relevant completion for analysis.

## 4. Finite policy with protected real plays

Use the optimism and regularizer of WIDTH,
\[
 R(p)=2\beta(\sqrt K-\textstyle\sum_i\sqrt{p_i})-2c\sum_i\log(Kp_i),
 \qquad \beta=8H_0a\sqrt K,
\]
on the simplex \(p_i\ge f\). Here \(H_0>4(C_0+2)\) is a fixed large constant from (3). Write \(U=H_0a\), \(J=[F-U,F+U]\). As in WIDTH, compute the unhinted minimizer z using cumulative estimated losses. Assign its coordinates to probability intervals of ratio \(\rho\) anchored at \(1/K\). High interval j has lower endpoint \(r_j=\rho^j/K\), j nonnegative. Low intervals below \(1/K\) are intersected with the floor. Maintain one raw reading per populated label-interval, with high intervals for each label populated in increasing order. Do not clear storage on mask changes.

Calculate hints m by the rules below, then compute the hinted minimizer p and draw a virtual label \(I\sim p\). The width of the hints is at most \(2U\), so \(e^{-1}z_i\le p_i\le e z_i\) by the multiplier argument in WIDTH. In a slot with a synthetic value X the hint equals X and the estimated loss update uses zero residual, even if a real observation is stored. All admissions and reference substitutions are decided with independent fresh coins before the current observation.

* **Inactive i.** Use \(m_i=X=F+H_0 b\). If chosen play y, ignoring the reading.
* **Active i in an empty high interval j.** Set \(m_i=X=F+U\). Let h be the lowest empty high interval for i, so \(h\le j\). If h is zero put \(\lambda=1\). Otherwise take Z from interval \(h-1\) and use \(\lambda=\min\{1,U/(Z-F)_+\}\), with the usual convention at zero. If chosen, admit i with probability \(r_h\lambda/(e p_i)\le1\), storing its raw reading in interval h. On rejection play y. Thus a missing high interval is filled sequentially, with unconditional admission probability \(r_h\lambda/e\).
* **Active i in an empty low interval.** Use \(m_i=F-U\). If chosen, play i, store its raw loss Y in the interval and take \(X=\operatorname{proj}_J Y\).
* **Active i in a populated interval.** Let Z be its raw reading and use \(m_i=\operatorname{proj}_J Z\). When \(Z-F>U\), use \(X=m_i=F+U\), admitting i with probability \(\lambda=U/(Z-F)\) conditional on selection. On admission store the new raw loss, otherwise play y. When \(Z-F\le U\), always play i on selection, replace the stored raw reading, and use \(X=\operatorname{proj}_J Y\).

Use \(d=\max\{X-m_I,-c\}\), \(\widehat\ell=m+e_I d/p_I\). All prescriptions use only current mask data and policy state. Synthetic losses and projections may lie outside \([0,1]\) because the regularizer argument uses only their differences.

### Regularizer details

Concretely, \(z_t\) minimizes \(R+\langle\sum_{s<t}\widehat\ell_s,\cdot\rangle\) on the restricted simplex, and \(p_t\) minimizes the same objective plus \(\langle m_t,\cdot\rangle\). Indices here are successive finite slots. Since the coordinate minimizers are monotone in the simplex multiplier and clamped at f, the compensating multiplier shift lies between \(-\max_i m_i\) and \(-\min_i m_i\). The separable derivative in log coordinates satisfies \(xR_i''(x)\ge\beta/2\). Thus the log-coordinate changes are at most \(4U/\beta<1\).

Write \(D_R\) for Bregman divergence. At every prefix, telescoping the minimized unhinted objectives yields
\[
 \sum_t\langle p_t-u,\widehat\ell_t\rangle\le R(u)-R(z_1)
 +\sum_t\big[\langle p_t-z_{t+1},\widehat\ell_t-m_t\rangle
 -D_R(z_{t+1},p_t)-D_R(p_t,z_t)\big].
\]
Indeed compare the prior objective at \(p_t\) to its minimum and the hinted objective at \(z_{t+1}\) to its minimum, using first-order optimality on the floor simplex in each comparison. Keeping just the log barrier divergence at I bounds the bracket by
\[
 \sup_{r>0}\{d(1-r)-2c(r-1-\log r)\}
 =d-2c\log(1+d/(2c))\le d^2/(2c)
\]
since \(d\ge-c\). When \(d\ge0\), it is also bounded by d. In particular neither a fixed action set mapping nor a fixed hint interval is assumed in the potential argument.

### Two accounting identities for raw sources

A source is an admitted reading stored in one interval. It may be used as a guard on a subsequent admission into that same interval, or to seed the next high interval. Counting all such subsequent admissions it is used at most twice, since each replacement ends its use and the next high interval can be seeded only once. Its squared raw error \((Z-\mu_i)^2\) summed over those subsequent admissions therefore has expectation \(O(Q)\) over all labels. In particular we can charge any predictable term multiplied by its admission probability by taking expectations at the actual admission.

For a fixed label i, a prospective source s in interval j has admission probability \(P_s\le e\rho r_j\) where \(r_j\) is the interval lower endpoint (clamp low endpoints at f). On a subsequent admission t using it, if the actual admission probability is P, a predictable charge u at t can be summed in expectation by charging \(u/P\) only on actual admissions. If \(u/P\lesssim (Z-\mu_i)^2/(c r_j)\), the sum is \(O(\rho Q/c)\). Indeed drop the requirement that the source be used later and sum over actual sources, whose expected squared error conditional on the history and admission coin is at most \(v_s\). Each slot produces at most one source for i. This argument uses conditional independence of the action coin and current loss, and does not condition on future returns.

## 5. Verification of (4)

Write \(B_{ti}=\mathbb E[\widehat\ell_i\mid\text{past, finite slot}]-\mu_*\), conditioning just before the finite action coin. In this section all sums over time use finite slots. The policy's current law has variance bound \(v_t\) at the enlarged history by assumption.

**True cost against the virtual losses.** We claim
\[
 \mathbb E R_{\rm finite}
 \le C\,\mathbb E\sum_t \langle p_t,B_t\rangle
      +O\big(Ka[1+L_a/\log\rho]+\rho Q/a\big).                    \tag{7}
\]
Here and below multiplicative constants on lower bounds can be chosen uniformly over the cases by using the stated error allowances. Inactive labels have \(B_{ti}\ge (H_0-C_0)b-G_t\), enough for their reference cost. Every other synthetic high value has \(B_{ti}\ge (H_0-C_0)a-G_t\). For an ordinary projected observation, residual truncation only increases the conditional mean. Monotonicity of projection allows us to replace its raw mean by \(\mu_*+\min(\Delta_i,a)\) while keeping its centered noise. If \(G_t\le a\) this new center lies at distance at least a from both ends of J, so clipping bias is at most \(v_t/a\). For \(G_t>a\), the lower endpoint alone gives the following bound with a larger constant,
\[
             B_{ti}\ge \min(\Delta_i,a)-C(v_t/a+G_t).
\]

For a populated interval put \(z=|Z-\mu_i|\). Then \(\Delta_i\le (Z-F)_++C_0 b+G_t+z\). In the ordinary populated case \((Z-F)_+\le U\), whence
\[
         \Delta_i\le C\min(\Delta_i,a)+G_t+C z^2/a .
\]
In the synthetic case with a guard (including seeding any \(h\ge1\)), conditional admission probability \(w\le\lambda\) gives \(w\Delta_i\le Ca+G_t+C w z^2/a\). The reference costs at most \(C_0 b+G_t\). The z terms are charged through actual admissions by the first accounting identity. The only unguarded admissions are the first low visits and seeding high interval zero, at most \(O(1+L_a/\log\rho)\) per label. Their entire expected true cost is covered by (6). These estimates, (5) and \(\mathbb E\sum v_t\le Q\) give (7).

**Fixed comparator cost.** For every fixed i,
\[
  \mathbb E\sum_t B_{ti}
  \lesssim Ka+\rho Q/c+Tb\,\mathbf1_{i\ne *}.                    \tag{8}
\]
Always \(B_{ti}\le F+U-\mu_*\) since \(m_i+d\) is at most the upper endpoint. When \(G_t>a\), charge \(O(G_t)\). Inactive star slots cost \(O(G_t)\) by (3), and other inactive labels cost \(O(b+G_t)\). Active labels with \(\Delta_i\ge a\) cost \(O(\Delta_i+G_t)\), paid by (3) and (5) for a nonstar.

It remains to handle active \(\Delta_i<a, G_t\le a\). The mean lies at distance at least a from both endpoints. Ordinary projections add at most \(v_t/a\) to \(\Delta_i\), and residual truncation adds nothing on empty low intervals. On a populated ordinary slot it adds at most \(((Z-\mu_i)^2+v_t)/(4c)\), by nonexpansiveness of projection and \((x-c)_+\le x^2/(4c)\). The term involving Z meets the second accounting identity because admission probability is \(p_i\ge r_j/e\).

On a populated synthetic high slot the guard satisfies \(Z-F>U\), hence \(z=|Z-\mu_i|\gtrsim a\) and \(a/\lambda\lesssim z^2/a\). Its cost \(O(a)\) likewise meets the second accounting identity, using admission probability \(p_i\lambda\). For a missing high interval the admission probability is \(r_h\lambda/e\), and the cost divided by this probability is bounded by
\[
                   C a/r_h+C z^2/(a r_h)
\]
with the second term absent at h = 0. Each h is seeded once so the first terms sum to \(O(Ka)\). For the second use the source in interval \(h-1\) and the same identity. Finally \(\Delta_i\mathbf1_{i\in A}\) costs \(O(Tb+\rho Q/a)\) for nonstars by (3) and (5), and is zero for the star. This proves (8). Sequential seeding avoids a possible \(\log K\) factor in unguarded high admissions.

**Regret on estimated losses.** Smooth the star by using \(u=(1-Kf)e_{\star}+f\mathbf1\), where the basis vector denotes the star. By (8), \(\mathbb E\sum_t\langle u,B_t\rangle\lesssim Ka+\rho Q/c\). The pathwise optimistic potential inequality in WIDTH applies unchanged. Its regularizer term is \(O(Ka+c K L_a)\). All synthetic residuals vanish. An ordinary first low play has \(0\le d\le2U\) and costs at most \(2U\) in stability, giving \(O(Ka[1+L_a/\log\rho])\). On populated ordinary plays \(d^2\le(Y-Z)^2\), so the stability bound \(O(d^2/c)\) costs \(O(Q/c)\) in expectation via the first identity and the current squared errors. The potential inequality holds at every actual prefix, and taking expectations replaces the estimates by the B terms in the difference with u. This bounds \(\mathbb E\sum_t\langle p_t,B_t\rangle\). Substitution in (7) and addition of the passes prove (4).

## 6. Tuning

For \(0<q<L\) take \(a=b, J_0=\log(e+L/q), \rho=e^{J_0/2}, c=b/J_0\). If the floor equals \(1/K\), use the single pass cap. Otherwise (4) is \(O(Kb[1+L/J_0])\), since \(\sqrt{e+x}\log^2(e+x)/x\) is bounded on \(x\ge1\).

For \(q\ge L\), \(D\le L\) and \(a=\sqrt{Q/(KD)}\ge b\). If \(a\le1\), then \(f<1/K\) because \(\sqrt{KQ}<Tb\). Set \(c=a,\rho=e\). Since \(L_a=D+\tfrac12\log D\), (4) is \(O(\sqrt{KQD})\). Also retain the full-range option in §3. If \(a>1\), then \(Q>KD\), and \(H(Tb/K)=D+\tfrac12\log(Q/K)\lesssim\sqrt{(Q/K)D}\), so the full-range option suffices. These branches together with the single pass cap prove (1).
