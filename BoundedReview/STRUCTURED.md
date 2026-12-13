# Sharp exploration on a fixed structured candidate set

[Working brief](STRUCTURED_BRIEF.md) · [Deterministic scheduling lemma](SCHEDULE.md)

The cost of a revisit depends on both **where** the learner measures and **when**. A misleading observation can persist across many calendar dates. A measurement at time \(u\) supplies asymptotically a fraction \(\log u/\log t\) of the evidence needed by time \(t\). This leads to a scheduling problem with an exponential discount even though cumulative regret itself has no discount.

## Claim and scope

Fix \(K\ge2\), \(0<Q<\infty\), and a known compact convex \(\mathcal M\subset[0,1]^K\) containing \(c\mathbf1\) in its relative interior. At each time the learner observes only the chosen coordinate of an exogenous vector in \([0,1]^K\). Vectors are independent over time, have common mean \(\mu\in\mathcal M\), and satisfy
\[
 \sum_{t=1}^T\max_i\operatorname{Var}(Y_{ti})\le Q .
\]
The horizon and cap are supplied. Dependence within each vector is arbitrary. Write \(\mu_*=\max_i\mu_i\), \(\Delta_i=\mu_*-\mu_i\), \(Z=\{i:\Delta_i=0\}\). Form the family
\[
 \mathcal E(\mu)=\left\{\{i:\nu_i\ne\mu_i\}:
 \nu\in\mathcal M,\quad \nu_Z=\mu_Z,\quad
 \exists j\notin Z\ \text{with }\nu_j\ge\mu_* \right\}.
\]
Supersets of another member may be deleted. Ties in the alternative are deliberate.

Let \(R(w,\mathcal D)\) be the infimum cost per unit time of a periodic list of events \((s_\ell,i_\ell)\) on the real line. An event costs \(w_{i_\ell}\). For every \(D\in\mathcal D\) require
\[
       \sum_{\ell:s_\ell\le x,\ i_\ell\in D} e^{s_\ell-x}\ge1
                      \quad\text{for all real }x .                  \tag{1}
\]
Include all previous periods. Left limits must also be at least one. Empty families have cost zero. Zero-weight labels can be refreshed for free. When combining periodic lists, repeat a desired list many times and use a uniform grid of step at most \(\log 2\) on the free labels over that same period.

With \(\mathcal R_T\) the infimum of worst expected cumulative gap over all policies, the proposed result is
\[
 \boxed{\displaystyle
 \lim_{T\to\infty}\frac{\mathcal R_T}{\log\log T}
       = C_*:=\sup_{\mu\in\mathcal M}R(\Delta(\mu),\mathcal E(\mu)).}       \tag{2}
\]
For the full cube it gives \((K-1)/\log2\) by considering one top near one and all other means zero. A centered RKHS ball on fixed distinct sites with positive definite Gram matrix gives a full-dimensional ellipsoid, which may also be intersected with the cube. A lower-dimensional affine hull is allowed. K stays fixed. See the [independent audit](STRUCTURED_AUDIT.md) for the relative-interior extension and a shorter fixed-K policy. [Kernel examples](KERNEL.md) separate the two static estimates, even at the global supremum. The [prior-work check](STRUCTURED_SOURCES.md) also gives a spectral description of the schedule.

**Finite problem.** On an interval \([0,L]\), buy initial loads \(z_i\ge0\) at price \(w_i z_i\), decaying as \(z_i e^{-x}\), then ordinary events. Let \(A_L\) be the minimum cost ensuring (1) on this interval with these initial loads. The [scheduling lemma](SCHEDULE.md) gives
\[
             LR-\sum_i w_i\le A_L\le (L+1)R.                         \tag{3}
\]
It also applies with zero weights. One can cap each initial load at \(e^L\) and keep at most \(\lceil e^L\rceil\) events of each label. Once this many have occurred their unscaled mass is already at least \(e^L\), enough through the end. The same argument handles initial loads. Thus the finite list of linear programs defining \(A_L\) is bounded in size uniformly in the weights.

## Lower bound from a simultaneous test

It suffices to treat policies of worst risk \(O(d)\), \(d=\log\log T\), by the [finite-arm upper bound](../BanditLab/bounded/TOURNAMENT.md). Fix a mean with nonempty family and choose one witness per edge. Replace the mean and every witness by their mixtures with \(c\mathbf1\) of the same small weight \(\epsilon>0\). All points are now in the relative interior, each difference support is preserved, and the null gaps become \(w=(1-\epsilon)\Delta\). For the resulting null \(\theta\) and witness \(v\), take \(v+\delta(v-\theta)\) for sufficiently small \(\delta>0\). This stays in the relative interior, preserves the support, and strictly increases an outside coordinate already reaching the top. Every relative-interior point has coordinates strictly inside the unit interval since an active cube equality there would hold at the constant vector too. Here \(0<c<1\), since a relative-interior constant at a cube vertex would force a singleton class. Every member of \(Z\) now incurs strictly positive gap under each witness. Use \(\theta\) for the modified null, \(\xi^D\) for a modified witness and \(g>0\) for the smallest such advantage.

Make null observations deterministic. In alternative \(D\), leave unchanged arms alone. On each changed arm return \(\theta_i\) with probability
\[
 p_u=\frac{b}{(1+u)(1+\log(1+u))^2}
\]
and \((\xi_i^D-p_u\theta_i)/(1-p_u)\) otherwise. A sufficiently small fixed \(b>0\) ensures bounded rewards and the cap, by interiority and summability. For null actions \(I_u\) put \(L_D(t)=\sum_{u\le t:I_u\in D}\log(1/p_u)\) and let \(N_Z(t)\) count top pulls. Coupling on the private tape and following the identical observation prefix gives
\[
     O(d)\ \ge\ g\,\mathbb E_0[N_Z(t)e^{-L_D(t)}].                   \tag{4}
\]
This uses only the observed coordinate at each time.

Fix \(0<h<1/30\). Take checkpoints \(x_j=\sqrt d+jh\le d\) and \(t_j=\lfloor\exp(\exp x_j)\rfloor\). On a set of null paths of probability \(1-o(1)\), total off-top pulls are at most \(d^2\) by Markov's inequality and the smallest positive null gap. Also for every edge and every checkpoint
\[
                        L_D(t_j)\ge(1-h)\log t_j .
\]
Indeed when \(N_Z(t_j)\ge t_j/2\), (4) bounds failure probability by \(O(d\,t_j^{-h})\), summable over the finite family and \(O_h(d)\) checkpoints. The count bound implies this condition at all checkpoints for large T.

Give each off-top pull \(u\ge t_0\) an event at \(s=\log\log u\). Earlier pulls contribute \(O(d^2 e^{\sqrt d})\) to each \(L_D\), and each retained term is at most \((1+o(1))\log u\), uniformly. At any
\(x\in[\sqrt d+4\log d,d]\), the last checkpoint gives load at least \(1-3h\), since \(e^{x_j-x}\ge e^{-h}\) and flooring has vanishing effect. The same follows in left limits away from the initial endpoint.

**Removing the deficit.** Put \(\beta=3h\), \(x_b=\sqrt d+8\log d\). For every \(x\in[x_b,d]\), the most recent event of each edge occurred strictly after \(\sqrt d+4\log d\), since even \(d^2\) older events would have negligible load. At that event the load just after the jump was at least \(2-\beta\). Thus each summand in the present load \(S\) is at most \(S/(2-\beta)\). Compress all clock positions, including the evaluation time, by \(a=1-3\beta\). Then
\[
       \sum r_\ell^a\ \ge\ S^a(2-\beta)^{1-a}
             \ \ge\ (1-\beta)^a(2-\beta)^{1-a}\ \ge1 ,
\]
where \(r_\ell\) are the original summands. The last inequality follows from \(\log(1-\beta)\ge-\beta/(1-\beta)\) and \(0<\beta<1/10\). The argument holds also just before jumps.

Use all compressed events through \(a x_b\) as initial loads at that time. Each contributes at most its paid price. Later events cover through \(ad\). By (3), null cost on these paths is at least \(a(d-x_b)R(w,\mathcal E)-\sum_i w_i\). Take expectations, then send \(T\to\infty\), \(h,\epsilon\downarrow0\), and take the supremum over the original means.

At a fixed relative-interior mean, first mix each strict witness slightly toward that mean to ensure it too is in the relative interior. This preserves the strict improvement and the support. The same proof gives a pointwise lower bound for all edges with **strict** witnesses, for every policy sequence with uniform \(O(d)\) risk. At a boundary tie the minimax argument uses nearby nulls.


## Upper bound with learned change sets

Fix \(L\ge1\) and send T to infinity first. Constants with subscript L may be very large. Put \(\alpha=d^{-2}\), \(\tau=\alpha/8\). The following construction uses merely finite menus for each T, with offline knowledge of the class. A feasibility oracle or a precomputed table may be expensive.

### From a pilot to a schedule

Use one random observation per label as a pilot. Round the vector to its nearest point \(v\) in a fixed finite sup-norm \(\tau/32\)-net in \(\mathcal M\), with deterministic ties. Write \(\widehat\Delta_i=v_*-v_i\) and \(U=\{i:\widehat\Delta_i\le\alpha\}\). Build the family \(\mathcal D(v)\) of

* a singleton for every member of U,
* every set D for which there is a \(\nu\in\mathcal M\) with some maximizer \(j\notin U\) and \(|\nu_i-v_i|\le\tau\) for all \(i\notin D\).

All sets are nonempty. These are finite feasibility tests, convex for each specified j. They need only be made for the pilot net. The key bound is
\[
                 \sup_v R(\widehat\Delta,\mathcal D(v))
                       \le C_*+o(1).                               \tag{5}
\]
To see this, take any converging subsequence of pilot values with limit \(\bar\mu\), fixing U, a pilot maximizer k and the family along a further subsequence. Every singleton from U is free in the limit. A D disjoint from \(Z(\bar\mu)\) has witnesses converging along a subsequence, with a fixed maximizing j. This j must belong to D. Otherwise k and j would both be within \(\tau\) of their pilot values in the witness, contradicting \(\widehat\Delta_j>\alpha\). Hence j is outside the limiting top. The limiting witness agrees with \(\bar\mu\) outside D and makes j optimal. Consequently D contains an edge of \(\mathcal E(\bar\mu)\). A fixed nearly optimal periodic list for that family, augmented with free top refreshes, covers the entire subsequence family. Its cost converges by linearity in the weights, proving (5). The same reasoning bounds the limit by the local \(R(\Delta(\mu),\mathcal E(\mu))\) if \(v\to\mu\) at a fixed truth.

Plan a length L interval using the optimum in (3) for \(\widehat\Delta,\mathcal D(v)\). Round initial loads up to integral events at zero and add **one extra event per label at zero**. The loads now stay at least \(1+e^{-L}\) throughout. Drop events at L, since coverage already holds on the left. Move every other event down to the preceding point of a fixed mesh \(0,\omega,\ldots,L-\omega\) with \(L/\omega\) integral. Choose it fine enough that
\[
                  e^{-\omega}(1+e^{-L})>1+\rho_L
\]
for some \(\rho_L>0\). Moving earlier preserves this last lower bound on all loads including the old left limits after time zero. The event count is bounded by a constant \(M_L\) depending only on K and L. This plan has weight at most
\[
                     (L+1)(C_*+o(1))+2K.                           \tag{6}
\]
The pilot is separate and does not supply any of the events in the plan.

### Calendar, checks and decisions

Start at clock \(x_0=\sqrt d\), use cycles \([x_0+nL,x_0+(n+1)L)\) with the above mesh. For a mesh point x let
\(t_x=\lfloor\exp(\exp x)\rfloor\). Use three consecutive disjoint calendar blocks of length \(t_x\) beginning at time \(t_x\). For fixed L their union ends before \(t_{x+\omega}\) for all sufficiently large T. The calendar may be truncated at T. For the analysis complete a partial cycle and any needed boundary block by independent deterministic vectors of the correct means.

1. At the first mesh point of each cycle, use block one for the pilot. Block two at every mesh point is reserved for the planned checks at that point, provided no earlier conflict in this cycle has occurred. Every probe of label i checks whether the response differs from \(v_i\) by more than \(\tau/2\).
2. At the first mesh point with any conflict, use block three to estimate **all** labels afresh. For each take the median of \(2r-1\) observations where \(r>3e^L\) is integral. Use the resulting vector in place of v, recompute U with the same threshold, and omit all further checks until the next cycle.
3. In each block used for one of these purposes, divide it into as many disjoint subintervals of nearly equal size as there are requested observations. Draw one time independently uniformly in each subinterval. All decisions in this protocol ignore observations on slots left over for ordinary play. Decide whether a whole block is needed before sampling it.
4. On those remaining slots, switch to a new record and its active set U only at the **end of block three** at a cycle start or a conflict. Thus during every diagnostic window the previous decision covers any ordinary play. Before the very first switch use the original finite-arm policy on all K labels. Afterwards run the fine policy below on U, restarting only when a record changes, including each cycle start.

### Cost of using an unreliable active set

For a retained vector v call it safe when U contains at least one optimal label and \(|\mu_i-v_i|\le\tau\) on U. If unsafe before a conflict, there is an entire set \(D\in\mathcal D(v)\) on which \(|\mu_i-v_i|>\tau\). Indeed use a singleton for an inaccurate active site. If U omits every best site, use \(\nu=\mu\) and its actual set of discrepancies above \(\tau\).

A random block observation at mesh point x has probability at most \(C_L Q/(\tau^2 t_x)\) of an error exceeding \(\tau/64\), by averaging Chebyshev over its subinterval. These statements hold independently for tests at distinct planned slots given the pilot, by generating every potential scheduled test in advance. In particular the event that checks continued and passed through x when the pilot was unsafe requires passing all completed probes of that D despite errors of magnitude greater than \(\tau/2\). The full calendar of potential checks is fixed conditional on the pilot.

Write \(y=x+\omega\), including the case where y begins the next cycle. The left-limit load at y from these checks through x is at least \(1+\rho_L\), using only this cycle. For their mesh positions \(u_\ell\) in the absolute clock,
\[
          \sum_{\ell:i_\ell\in D,\ u_\ell\le x}e^{u_\ell}
                               \ge(1+\rho_L)e^y .
\]
Thus conditional on an unsafe pilot, probability of no conflict through x is at most
\[
       (1+C_L Q/\tau^2)^{M_L} 2^{M_L}
                   \exp\{-(1+\rho_L)e^y\}.                         \tag{7}
\]
The associated decision serves at most \(4t_y\) slots up to the end of the next diagnostic window. This includes the window for a possible first conflict and the window at a cycle boundary. For confirmation at x, the probability that any median is inaccurate by more than \(\tau\), conditional on triggering, is at most \(C_L(1+Q/\tau^2)^r t_x^{-r}\). Its entire usage is bounded by \(4\exp(e^L e^x)\) slots. These two estimates summed over \(O_L(d)\) mesh points give \(o(1)\) expected regret from unsafe ordinary play, since even \(e^{x_0}\) dominates every polynomial in d.

At a cycle start z the probability of \(\|v-\mu\|_\infty>\tau/4\) is \(O_L(Q/(\tau^2 t_z))\) by the net and pilot bound. On its complement a conflict requires at least one test error exceeding \(\tau/4\). Consequently expected confirmation cost is \(o(1)\) over all cycles, despite a potentially enormous fixed r. Likewise the expected cost of planned checks is bounded by (6) per cycle plus \(o(1)\). Accurate pilots change gap weights by at most \(\tau/2\) per event, and the exceptional probability is multiplied only by \(M_L\). Skipped checks can only reduce cost. Pilots themselves cost at most K per cycle.

### Ordinary play

Condition on all diagnostic choices and used diagnostic observations. Ordinary slots keep their original independent laws because the protocol ignores them. Each cycle gives at most two runs with fixed records, counting a run through its final diagnostic window. On a safe run all active means are in \([v_*-2\alpha,v_*+2\alpha]\) and an optimal arm is active. Use the [finite-arm policy](../BanditLab/bounded/TOURNAMENT.md) with means normalized to this interval, and supply \(Q/(4\alpha)^2\). For one label simply play it. The [normalization check](CONSTANT.md) allows observations outside the normalized range and a supplied budget exceeding the run length. The algorithm does not require advance knowledge of the final number of ordinary slots. Unsafe slots already have the separate bound above. For actual ordinary slots through T the conditional safe-run cost is at most
\[
                    C_K\{\alpha(1+d)+\sqrt Q\}.
\]
The constant is independent of L. Initial play up to the first switch costs \(O_{K,Q}(1+\sqrt d)\) by the same unscaled policy. Counting at most \(1+d/L\) cycles, taking the upper limit after dividing by d yields
\[
        \limsup_{T\to\infty}\mathcal R_T/d
             \le (1+1/L)C_*+O_{K,Q}(1/L).
\]
Let L increase to prove (2). A slowly increasing choice of L by diagonalization also gives one sequence of horizon-dependent policies. The uniform bounds above depend only on the finite planning and mesh sizes for each L. They allow the local upper coefficient at each fixed mean by the local version of (5).

The proof concerns an asymptotic optimum. Enumeration and confirmation sizes grow rapidly with L. No measured finite-horizon improvement over MOSS is implied.

