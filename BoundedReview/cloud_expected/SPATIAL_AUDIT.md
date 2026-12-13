# Independent referee check of the spatial upper bound

I tried to construct a counterexample to [SPATIAL §§3–6](SPATIAL.md). I found no rate gap for fixed \(p>1\), or in the [critical pass](CRITICAL.md) for \(p=1\). This is an expected-regret upper bound with known \(Q\). Constants may depend on geometry and smoothness. I did not investigate priority, leading constants or numerical performance.

## Conditioning

Let \(\mathcal H_t\) include past private state before the slot's fresh randomization, and let \(\mathcal D_t\) additionally reveal the spatial probe or filler designation. On a finite slot set the virtual label probabilities using \(\mathcal D_t\), then draw the virtual label and admission coin. For the argument it suffices that coordinate means and variance envelopes remain valid after all these fresh coins. A public-history kernel sampled independently of the whole private randomization at the slot, with the stated private-past assumption, does this. Independence only from the final physical label would be ambiguous when several paths lead to the same label. I would explicitly include designation, virtual selection and admission in the model's fresh coins. All accounting below uses the on-policy expected spend. No suffix is assumed to have conditional budget \(Q\).

The probe at a position unresolved in substage \(h\) has predictable probability \(m^2/(Wn)\). Dropping its completion indicator from the nonnegative squared stopped error and using martingale isometry costs at most the expected running spend divided by \(Wn\). Completion times depend only on the probe assignments. Extending the last pass with deterministic means resolves all groups without additional spend. The symmetry calculation concerns list positions before their fresh assignments. In §2 take \(E_i\) to be the **absolute** estimate error. The true best entrant and its cell are fixed before each stage. The surviving reference is always active, so padding cannot break the comparison to the true best entrant. The shared charge is incurred at an actual loss of the best entrant and can be enlarged by all nonnegative increments. A surviving reference has its own shared bound even if it fails the fitted threshold.

## Why rare distant survivors do not break the bound

For a completed mask \(j\) let \(N_j\) count its finite slots. By the conditional duration estimate, for any nonnegative completion-measurable \(C_j\),
\[
 \mathbb E[N_j C_j]\le C W_{j+1}\mathbb E C_j .
\]
This works even if the mask's errors predict unusually noisy future slots. With \(C_j=G_j+Z_{ij}\), summation gives \(O(\rho Q/a)\). Separately the unweighted sum is \(O(Q/(W_0 n_0 b))=O(b)\). If an interface allows a **random** duration bound, it must remain inside the expectation with the charge.

Put \(D_i=\max_{j\text{ complete}}\Delta_i\mathbf1_{\{i\in A_j\}}\), zero if absent. Initial low-interval admissions and seeding high interval zero together incur pathwise at most
\[
  \left(1+\left\lceil\log(1/(Kf))/\log\rho\right\rceil\right)\sum_i D_i .
\]
This uses persistent storage across mask changes. Taking the expectation now costs \(O(Kb[1+L_a/\log\rho])\) because each fixed \(\mathbb E D_i=O(b)\). No expectation of the largest error across all sites is used. A rejected high-zero seed costs only its reference play.

## Real and virtual losses

Write \(A_t=G_t+v_t/a\), \(z=|Z-\mu_i|\), and abbreviate \(B_{ti}\) by \(B_i\). For ordinary observations, monotonicity allows shifting the center to \(\mu_*+\min(\Delta_i,a)\) using the same noise. At \(G_t\le a\) the shifted center has margin at least \(a\) in the projection interval. The expected adverse clipping error is at most \(v_t/a\). At \(G_t>a\) use the lower endpoint and absorb the entire error in \(O(G_t)\). Thus \(B_i+C A_t\ge\min(\Delta_i,a)\). Synthetic active and inactive values similarly give lower bounds \(a\) and \(b\), respectively, after this same nonnegative adjustment. This makes the common multiplicative constant in (7) valid even for negative \(B_i\).

On populated ordinary slots,
\(\Delta_i\le C\min(\Delta_i,a)+G_t+C z^2/a\).
For a guarded synthetic choice with conditional admission chance \(w\le\lambda\),
\(w\Delta_i\le C a+G_t+Cw z^2/a\).
These follow from \(\Delta_i\le(Z-F)_++C_0 b+G_t+z\), with \(w(Z-F)_+\le U\) in the second case. Rejection and inactive choices incur at most \(C_0 b+G_t\). Multiplication by \(p_i\) leaves the error terms weighted by their actual admission probabilities. Unguarded plays were paid above.

## Source reuse, comparison and floor

A source stored at \(s\) may pay for at most one replacement in that interval and one first seeding of the next high interval. It can be consulted arbitrarily often on rejections. To charge a predictable nonnegative term \(u_t\), insert the actual admission indicator divided by its pre-coin probability \(P_t\) in expectation. Across labels, actual admitted errors used this way with no remaining inverse probability cost at most \(2Q\). For **fixed** \(i\), if \(u_t/P_t\le C z_s^2/(c r_s)\), summing and dropping future-use restrictions first gives
\[
 \mathbb E\sum_t u_t
 \le (2C/c)\mathbb E\sum_s
   \mathbf1_{\{s\text{ stores }i\}}z_s^2/r_s
 \le (2Ce\rho/c)\mathbb E\sum_s v_s .
\]
Here \(r_s\) is the effective lower endpoint of the **storage** interval, determined before the action on the event the candidate label is \(i\). Its storage probability is at most \(e\rho r_s\). In a jump across several high intervals, the destination is the lowest empty interval \(h\) with storage probability \(r_h\lambda/e\). Using the virtual selection probability for storage here would spoil the bound.

On near-mean slots with \(G_t\le a\), the upper bias of ordinary projection is at most \(v_t/a\). The additional truncation bias on populated ordinary slots is at most \((z_s^2+v_t)/(4c)\) by projecting both readings to the current interval. A synthetic guard with \(Z-F>U\) implies \(z_s\gtrsim a\) and \(a/\lambda\lesssim z_s^2/a\). The source estimate applies since \(p_i\ge r_s/e\). A missing high interval costs after inversion at most \(C a/r_h+C z_s^2/(a r_h)\), omitting the second term for \(h=0\). The first sums to \(O(Ka)\) per fixed comparator because each \(h\) is seeded once. The second uses \(r_h=\rho r_s\). The inactive star costs \(O(G_t)\) from its exclusion charge. Other comparators can pay \(O(Tb)\) plus the fixed-site mask charges. Smoothing therefore adds at most \(f(K-1)Tb\le Ka\).

The simplex floor permits the multiplier comparison by monotonicity of the clamped coordinate solutions. The barrier stability excess is at most \(d-2c\log(1+d/(2c))\le d^2/(2c)\) for \(d\ge-c\), and at most \(d\) for positive \(d\). Empty low visits cost \(O(U)\) each. Ordinary repeats have \(d^2\le(Y-Z)^2\), paid by current errors and the source reuse bound. Synthetic residuals vanish. The potential holds at every prefix, and the finite designation precedes the fresh coins when expectations replace estimates by conditional means.

## Transitions and critical pass

Let \(n=T/K\). The condition \(e_\infty<b\) is precisely \(q<n^2\). For \(q<L\), \(\rho Q/c\) divided by \(KbL/J_0\) is \(\sqrt{e+x}\log^2(e+x)/x\), \(x=L/q>1\), uniformly bounded. For \(L\le q<n^2\), \(1\le D\le L\), and \(Tb/(Ka)=(n/\sqrt q)\sqrt D>1\) with \(a=\sqrt{Q/(KD)}\). If \(a>1\) then \(Q/K>D\) and the full-range expression is \(O(\sqrt{KQD})\). [CLOUD_ADAPT](../CLOUD_ADAPT.md) explicitly covers expected predictive variance and has \(S=K\) when \(Tb\ge K\). Its restart argument allows conditional spend \(Q/P\) on a restart of probability \(P\). When \(Tb<K\), the single-pass cap suffices. At equality \(q=n^2\) the ordinary term reaches \(Tb\). Above this threshold the rounded crossing packing, or two sites when the crossing falls below two, witnesses the dense rate. At \(Q=0\) all on-policy predictive variances vanish almost surely.

For \(p=1\), nested active sites localize later chart cubes and their marked descendants to volume \(O(f_j)\). In [the chart estimate](../../BanditLab/noisy_upper.md), after the first marked depth, all witnesses charging a point lie in that first marked descendant. Their nonzero gap is comparable to the absolute function gap at the point. This bounds the total density by \(O(B)\). The small-error cubes cost \(O(B\sqrt{f_j/M_j})\le O(B f_j)\) since \(A_j\ge1\). Dyadic grouping of the occupancy fractions thus gives the required \(O(rB)\) weighted good cost. For exceptional children, Cauchy–Schwarz cancels the random occupancy in \(n_j\sqrt{A_j}=O(r\sqrt{M_j})\). The sum of their costs is at most \(C\sqrt{M Q/d}\le C rB\). Conditional halving costs give the additional summable factor \(2^{-3h/8}\). I found no depth factor or conditioning on a future survivor in this transfer.
