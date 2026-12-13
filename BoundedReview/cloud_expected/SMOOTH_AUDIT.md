# Referee check of synchronized spatial sweeps

**Working brief.** Does [cloud_smooth](SMOOTH.md) attain [LOWER (2)–(3)](LOWER.md) for every fixed \(0<p<1\)? I find the order bound valid under the stated public-history model, with the interpolation lemma and the full-range [CLOUD_ADAPT](../CLOUD_ADAPT.md) result as inputs. Its nontrivial interface with [SPATIAL §§3–6](SPATIAL.md) needs a short proof. In particular the unweighted fixed-label estimate is \(O(a)\), whereas SPATIAL proves \(O(b)\) for its own masks. The weaker estimate suffices for every unguarded admission. The lifetime-weighted label errors enter only through the smoothed nonstar comparator. I checked delayed refreshes, seeding, guard exposure, terminal overshoot and the dense transition below. No leading constant, practical performance or uniformity as \(p\uparrow1\) follows. The proof needs the current public kernel to be unchanged when conditioning on past learner coins. A model allowing the environment to see the hidden probe assignment before choosing its law would require a new argument.

## The finite-policy bridge

Use SPATIAL's policy with the horizon and width parameters fixed throughout. Count **only actual finite slots through T** in its potential and comparator sums. A slot is designated as finite before drawing its action and admission coins, and the pre-observation kernel remains the public-history kernel under that conditioning. For mask \(k\), let \(N_k\) be this slot count and let \(d_k\) be a deterministic upper bound on its conditional expectation at completion. Set
\[
 X=\sum_k d_k\mathbb E G_k,\quad
 Y_i=\sum_k d_k\mathbb E Z_{ik},\quad
 U_0=\max_i\sum_k\mathbb E(G_k+Z_{ik}),\quad
 m_0=1+L_a/\log\rho .
\]
The charges are measurable at completion. By the tower property, \(\mathbb E\sum_k N_kG_k\le X\) and likewise for each \(Y_i\). One may include extra nonnegative charges from the extended spatial schedule. This does not extend the finite horizon.

The conditions in [cloud_interface](INTERFACE.md) imply
\[
 \mathbb E R_{\rm finite}\lesssim
 K(a+b+U_0)m_0+cK L_a+Q/a+\rho Q/c+X+f\sum_{i\ne *}Y_i.       \tag{A}
\]
Here \(B_{ti}=\mathbb E[\widehat\ell_{ti}\mid\text{history before finite draw}]-\mu_*\) as in SPATIAL. The details that differ from citing its conclusions directly are as follows.

* The first low admission for each label-interval and the first high seed at index zero are the only unguarded admissions. Their number per label is at most \(C m_0\) pathwise, because storage is never reset. Their total cost is bounded by \(C m_0\sum_i\sup_k\Delta_i\mathbf1_{i\in A_k}\). For each fixed i the expectation of the supremum is at most \(C b+U_0\) by dropping the maximum in favor of the sum of the nonnegative excesses. This gives \(O(Km_0(b+U_0))\), with no extra high-interval count and no maximum over i in expectation.
* On ordinary slots, the virtual loss obeys \(B_{ti}\ge\min(\Delta_i,a)-C(G_k+v_t/a)\) by projection monotonicity and the clipping argument of SPATIAL §5. On populated ordinary slots, \(\Delta_i\le C\min(\Delta_i,a)+G_k+C|Z-\mu_i|^2/a\) for the stored raw Z. On guarded synthetic slots, the conditional-on-selection admission probability \(w\le\lambda\) gives \(w\Delta_i\le Ca+G_k+Cw|Z-\mu_i|^2/a\). The synthetic virtual value covers the \(a\) term up to \(G_k\), and an inactive label's virtual value covers the reference up to \(G_k\). Each raw reading can precede at most one replacement and one seeding of the next high interval. Multiplying by actual admission probabilities charges the raw squares by \(2Q\) in expectation. Thus the right side in SPATIAL (7) becomes \(C\mathbb E\sum_t\langle p_t,B_t\rangle+O(Km_0(b+U_0)+Q/a+X)\).
* For a fixed comparator label i, the replacement for SPATIAL (8) is
\[
 \mathbb E\sum_t B_{ti}
 \lesssim Ka+\rho Q/c+ X + \mathbf1_{i\ne *}(Tb+Y_i).             \tag{B}
\]
Indeed an absent star costs \(O(G_k)\) since \(b\mathbf1_{*\notin A_k}\le G_k\). Always \(B_{ti}\le F+H_0a-\mu_*\), so a large \(G_k>a\) costs \(O(G_k)\). An active large-gap label has \(a\le\Delta_i\) and is a nonstar. Its cost is at most \(C(b+G_k+Z_{ik})\). The same allowance covers inactive nonstars and the true gap for active small-gap nonstars. On small-gap, small-\(G_k\) slots the projection and truncation terms use the raw-source argument below. Smoothing (B) by \(u=(1-Kf)e_*+f\mathbf1\) pays \(fKTb=Ka\), \(X\) once and \(f\sum_{i\ne *}Y_i\).
* For an interval of lower endpoint \(r\) (clamped at f), the source admission probability is at most \(e\rho r\), including high seeding into a lower empty interval than the one currently visited. Write \(z=|Z-\mu_i|\). On ordinary returns the truncation bias is at most \((z^2+v_t)/(4c)\). Divide the predictable source term by the current admission probability \(P\ge r/e\) and pay only on admissions. On guarded populated synthetic slots with small gap and small \(G_k\), \(z\gtrsim a\), \(a/\lambda\lesssim z^2/a\), and \(P\ge r\lambda/e\). For an empty high interval with lowest missing index h, \(P=r_h\lambda/e\). Its cost divided by P is \(O(a/r_h+z^2/(a r_h))\), omitting the second term at zero. The geometric sum of the first terms over seeds is \(O(Ka)\) per fixed label. For the second term \(r_h\ge r_{h-1}\), the source's endpoint. Every source term after division is at most \(Cz^2/(cr)\). Drop future-use indicators after counting at most two uses per admitted source. Conditional expectation at each source slot then bounds total exposure for fixed i by \(C\rho Q/c\). This works across arbitrarily many masks because the reading remains raw, and the guard uses the current F.
* The pathwise optimistic potential holds along the entire actual finite prefix. The regularizer costs \(O(Ka+cK L_a)\). Empty low residuals are nonnegative and cost \(O(Ka m_0)\) in stability. All synthetic residuals vanish, and populated ordinary squares cost \(O(Q/c)\) via actual readings and their sources. Taking expectations after designation of each slot and applying (B) proves (A). The comparison uses no conditional budget at an adaptively chosen return.

Consequently \(U_0\lesssim a\), \(X\lesssim R\), \(fK\max_iY_i\lesssim R\) suffice when the WIDTH tuning costs \(O(R)\). It would be unjustified to simply substitute \(O(b)\) for \(U_0\) or \(O(\rho Q/a)\) for X in the smooth construction.

## Spatial errors and reuse

The hidden-probe calculation in SPATIAL §1 applies to every padded position. For substage group size m the conditional squared increment divided by \(m^2\) is bounded by \(v_t/(W n)\) before the assignment coin. Keep each signed increment inside its stopped sum and drop completion indicators only after squaring. Dummy assignments and ordinary fillers may run the finite policy after designation. They still count in the spatial spend. The disjoint update spends thus sum to at most Q, and finite slots have a separate total at most Q. Any overlap adds at most a constant factor. Extending by deterministic true means after T keeps this fact true and makes all parent indices deterministic.

For each tournament stage h, \(k_h\lceil n_j2^{h/4}\rceil\lesssim M_jn_j2^{-3h/4}\), so the prescribed time scale fits. Its product with nominal sample size is at least a constant times \(W n_j2^{h/8}\). Following the best entrant and taking the average of absolute errors over survivors yields squared loss bounded in expectation by \(C2^{-h/8} Q_{js}/(Wn_j)\) after averaging over entry. Minkowski sums the second norms. Pivot estimates in the best entrant's cell and any fixed cell use only entry-measurable positions. This proves smooth (5), hence (7) by truncation and the bound \(W n_jg_j^2\gtrsim Q\).

A parent threshold can exclude the star or raise the best surviving gap. Each such increase is bounded by the new common charge because failure of the best entrant's cut implies a combined error at least \(g_j\). Otherwise the best gap does not increase. The parent's site-specific fit error need not be summed along the chain. For each fixed child cell its maximum adjusted entering gap is bounded by \(C g_{j-1}+Z_{\rm parent}\) from the latest scheduled parent, hence has second norm \(O(g_j)\). This bound is unconditional and holds on every scheduled reuse. Any adaptive subset of k initial candidates costs at most \(\sqrt{k}\) times the initial Euclidean norm of adjusted gaps. The factor \(2^{-h/2}2^{h/4}\) is summable. Accounting for those probes at each scheduled update gives smooth (8), without conditioning on a favorable threshold or taking the worst cell error.

Let a shared charge arise at scale s at depth j. A newly enabled parent cannot have a previously enabled descendant, and on regular refreshes the descendant periods divide its period. Once j refreshes, all enabled descendants are rebuilt, with the previous complete reference or mask retained only through this rebuild. The forced last spatial round erases every earlier charge. Conditional on completion, the remaining spatial work through the replacement round has expected length \(O(r_js)\) by the sum of the scheduled scales. For the finite masks starting at index l with \(s=s_l\), the explicit deterministic lifetime estimate is
\[
 \sum_{k=l}^{l+h'_j-1} d_k
 \le C s\sum_{u=1}^{h'_j}r_J^u\lesssim s r_J^{h'_j}\le s r_j
\]
up to constants, also for a truncated range. In particular there is no extra \(r_J\) for the rebuild using the old mask. The first term in \(\lambda_j\) therefore pays both X and each fixed \(Y_i\) by smooth (9). For the unweighted count, \(h'_j\le 1+\log r_j/\log r_J\), and \(s_0 b\gtrsim Q/(n_J b)\asymp Q/a\). The second term in \(\lambda_j\) gives \(h'_j/(W_j(s)n_jg_j)\lesssim a/Q\). Summing the disjoint spends gives \(U_0\lesssim a\). A terminal site-specific charge lasts one mask, as required.

## Time scales and comparison to LOWER

For every depth \(Tg_j/\sqrt{M_j Q}\ge1\). The three increasing pieces of \(\tau_j\) have positive bounded log slopes as stated in smooth (1)–(2), and \(\tau_J\le M+T\) because \(\sqrt{H(x)}\le x\) for \(x\ge1\). Rounding the periods down to powers of two loses at most a factor two in update counts. The first finite scale past T can add at most one update per level. The last dedicated block can be very long when \(r_J\) is large. Only nonnegative spatial cost bounds and the mask lifetime bounds use that extension. The finite potential in (A) always stops at T.

For \(q_j<L_j\), the first line of smooth (3) is bounded at that depth by \(C M_jg_j(1+L_j/\log(e+L_j/q_j))\). Its sum is \(O_p(B+E_1)\) by the geometric factor \(M_j^{1-1/p}\), even after the linear logarithmic loss in the denominator comparison. For \(q_j\ge L_j\), \(\log_+(T/\tau_j)\le D_j\) and each term costs \(O(\sqrt{M_j QD_j})\). The sum is \(O_p(\sqrt{MQD_J})\). These same bounds at the terminal depth cover the finite WIDTH terms, with \(\rho=\sqrt{e+L/q}\) for small q and \(\rho=e\) otherwise. The refresh ratio \(r_J\) may differ from \(\rho\) by a bounded factor. The second line of (3) follows from \(\log r_j\lesssim_p\log r_J+1+\log(M/M_j)\) and geometric decay of \(g/g_j\). Thus the expected per-round time bounds used above hold conditional on arbitrary entry histories.

At \(Q=0\), exact measurements and a final scan cost \(O(B)\). For \(e_\infty\ge B\), the oscillation cap matches \(F=TB\). For \(b\le e_\infty<B\), \(F=Tg=\sqrt{MQ}\), \(D_J=1\), \(q_J=(T/M)^2\ge L_J\), and \(\tau_J=M+T\). The identity \(T^p=(B^2/Q)(F/B)^{p+2}\) gives \(E_1\lesssim_p B+F\). The terminal testing term is at most \(Tb\le F\). This includes equality at the dense transition and real \(1<M<2\) up to fixed geometry constants.

For \(e_\infty<b\), \(F=\sqrt{KQ}\) and \(\sqrt{KQD}\le Tb\). LOWER (3) is then
\[
 B+E_1+\sqrt{KQ}+\min\{\sqrt{KQD},K H(Tb/K)\}.
\]
When the second term wins the minimum, \(Tb\ge K\) and CLOUD_ADAPT applies with \(S=K\). It also suffices for \(a>1\) since \(Q/K>D\) implies \(H(Tb/K)\lesssim\sqrt{(Q/K)D}\). Otherwise the smooth target matches this expression within constants, and the \(T=K\) exception commits with \(Tb\le B\). Thus the regime choices cover all \(2\le K\le T\) and supplied budgets in the model. The on-policy upper bound and the all-policy lower examples suffice for the same minimax order over clouds.
