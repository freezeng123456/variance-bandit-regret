# Best-first local interpolation under random observation noise

## Claim

Let X be a nonempty cloud of N distinct sites in a fixed compact smooth embedded m-manifold M in a bounded box in dimension D. The benchmark in this section is the best site of X. Let f have restricted Matérn norm at most B, with ambient Sobolev order \(\nu+D/2\), \(\nu>0\). Set \(p=m/\nu\), \(H=\min(N,T)\), and \(g(x)=\max_X f-f(x)\). Fix the horizon \(T\ge1\). Observations are f plus centered independent \(\sigma\)-sub-Gaussian errors. A conditional sub-Gaussian bound given the past and current choice also suffices. The policy uses \(B>0,\nu>0,\sigma\ge0\) and the ambient box. The intrinsic dimension \(m\ge1\) can be unknown. Geometry and kernel normalization are fixed.

Define the per-query stochastic scale
\[
 w(v)=\min\left\{B,\ v\sqrt{N/T},\ B^{p/(p+2)}(v^2/T)^{1/(p+2)}\right\}.
\]
There is a policy with
\[
 \boxed{\displaystyle
 \mathbb E\sum_{t=1}^T g(x_t)
 \le C\left[B H^{(1-1/p)_+}+T w(\sigma)\right].}                 \tag{1}
\]
For any \(0<\delta<1\), the confidence-tuned version satisfies the same inequality with probability at least \(1-\delta\), replacing \(\sigma\) on the right by \(\sigma\sqrt{1+\log(1/\delta)}\) and dropping the expectation. Constants are independent of X, B, \(\sigma\), T and \(\delta\). For comparison with the maximum over M, add exactly \(T(\max_M f-\max_X f)\) to the bound. For continuous optimization on the unit m-box take \(N=\infty\) and omit the finite-cloud branch of w. A finite reduction is given below.

In particular the stochastic term away from the finite-cloud and trivial caps is
\[
 B^{m/(m+2\nu)}\sigma^{2\nu/(m+2\nu)}T^{(m+\nu)/(m+2\nu)}.
\]
At \(\nu=m\), the deterministic term is bounded even as \(\sigma\) tends to zero arbitrarily quickly. The proof controls mistaken eliminations along one evolving path. It never requires every fit in the tree to be simultaneously accurate.

## Local design and approximation

Scale the ambient box to the unit cube and break dyadic boundary ties consistently. For a nonempty subset G of a side-h cell, choose an integer \(L>\nu\) and the monomials of degree below L. There are \(a=\binom{D+L-1}{D}\). The row rank on G may be smaller. Determine the rank b and select b interpolation sites as follows. At each step find a polynomial vanishing on previously selected sites but nonzero somewhere in G, by testing a basis of the null space. Choose its absolute maximizer on G and rescale the polynomial to equal one there. Its absolute value on G is at most one. The resulting matrix of the b polynomial evaluations on b chosen sites is unit lower triangular. These polynomials span restrictions to G of all the specified monomials. Forward substitution bounds the interpolant in supremum norm on G by \(\Lambda=2^a-1\) times the largest absolute input datum. This proves stability in the data even for thin, irregular groups, in exact arithmetic.

There is a polynomial P of the indicated degree with \(\sup_G|f-P|\le C B h^\nu\). Indeed, take an ambient extension of norm at most B, cut off frequencies above \(1/h\), and Taylor expand the low frequencies about the cell center. By Fourier Cauchy–Schwarz the high-frequency tail is bounded by
\[
 B\left(\int_{|\omega|>1/h}(1+4\pi^2|\omega|^2)^{-\nu-D/2}\,d\omega\right)^{1/2}\le CB h^\nu.
\]
The same calculation with a factor \(|\omega|^{2L}\) inside the low-frequency integral bounds derivatives of order L by \(CBh^{\nu-L}\). Taylor's theorem proves the assertion, including integral smoothness. Polynomial reproduction and the stability bound therefore give, for the interpolant S of fresh averages at the b pivots,
\[
 D_G=\sup_G|S-f|\le A B h^\nu+\Lambda\max_{i\le b}|\bar\xi_i|,         \tag{2}
\]
where \(\bar\xi_i\) are the noise averages and A is known up to a conservative upper bound depending only on ambient kernel parameters and the box.

## Policy

Write \(\lambda=2^\nu\), \(a_j=B\lambda^{-j}\). Let \(L_j\) count the occupied side-\(2^{-j}\) ambient cells of the full cloud before any filtering. This count is nondecreasing. Use \(k=1\) for expectation or \(k=1+\log(1/\delta)\) for confidence. Set \(v=\sigma\sqrt k\). Choose
\[
 J_{\rm cap}=\left\lceil\max(1,1/\nu)\log_2 T\right\rceil,\qquad
 J=\max\{0\le j\le J_{\rm cap}: v^2 L_j\le T a_j^2\},\qquad
 \epsilon=a_J .
\]
If no such j exists, \(v>B\sqrt T\), so \(w(v)=B\) and any policy suffices by the uniform oscillation bound. The depth choice uses no intrinsic dimension. To see what it guarantees, take a finite covering of M by smooth unit m-cube charts with a margin. Every chart cube of side h has image diameter \(O(h)\), hence intersects at most a constant number of ambient side-h cells. Thus
\[
 L_j\le C\min\{N,(B/a_j)^p\}.
\]
At the depth cap, \(\epsilon\le BT^{-\max(1,\nu)}\). Otherwise
\(T(\epsilon/\lambda)^2<v^2 L_{J+1}\), so the counting bound yields \(\epsilon\le C w(v)\), using also \(\epsilon\le B\). In either case
\[
 T\epsilon\le C[B+T w(v)].
\]

For \(0\le j\le J\), put
\[
 n_j=1+\left\lfloor \frac{v^2}{a_j^2}\left(1+\log(a_j/\epsilon)\right)\right\rfloor .
                                                                    \tag{3}
\]
Thus \(n_j\le n_{j+1}\le (1+\lambda^2)n_j\) for \(j<J\), since \(u^{-2}(1+\log(u/\epsilon))\) is decreasing on \([\epsilon,\infty)\). At J use a further counter \(l=0,1,\ldots\) and \(n_{J,l}=2^l n_J\). At other levels write \(l=0\) and \(n_{j,0}=n_j\). The margin is \(d_j=K a_j\) for a sufficiently large fixed K.

Keep a priority queue of disjoint nonempty groups. Initialize it with X at \((j,l)=(0,0)\) and infinite priority. Each expansion does the following.

1. Pop the largest priority U. Choose interpolating pivots using only this group's geometry. Query each pivot \(n_{j,l}\) times with fresh noise. If the horizon interrupts the batch, stop immediately.
2. Interpolate the pivot averages to score the group G. Keep exactly those \(x\in G\) with \(S(x)\ge\max_G S-2d_j\).
3. If \(j<J\), partition these survivors by their children at depth \(j+1\). If \(j=J\), use a single successor with the same spatial cell and counter \(l+1\). Push each nonempty successor F with priority
\[
                         U_F=\max_F S+d_j .
\]
Only the selected group is changed. There is always a survivor. Decisions to retain sites compare scores **within the selected group**. The queue compares groups globally using priorities. Increasing the repetitions at the final spatial scale allows many attempts to revisit an apparently promising group.

Precounting occupied cells layer by layer by dyadic partitioning takes \(O(N\log(eT))\) work and \(O(N)\) storage. At fixed D and L, pivoting, fitting, filtering and splitting are linear in the size of a selected group. A site participates at most once at each spatial level, then at most \(O(\log(eT))\) times at the last level. Since \(J=O(\log(eT))\), total real operations, including a binary heap, are \(O((N+T)\log(eT))\) and storage is \(O(N)\) when recording only the queue and current batch sums. If the next batch does not fit, execute only its affordable prefix and do not use a fit from that batch. These bounds assume fixed-dimensional exact arithmetic and standard scalar parameter calculations.

## Handling errors without a union bound

For a completed batch G define \(z_G=(D_G-d_j)_+\). Conditional on the pre-batch history all pivots and counts are fixed. For \(\sigma>0\), (2) gives
\[
 \Pr(z_G>u\mid\text{past})\le
 2a\exp\!\left[-\frac{n_{j,l}((K-A)a_j+u)^2}{2\Lambda^2\sigma^2}\right],\qquad u\ge0.
\]
Take \(K>A\) large enough. Using \(n_{j,l} a_j^2/\sigma^2\ge 2^l k(1+\log(a_j/\epsilon))\), integration of this tail gives
\[
 \mathbb E[z_G\mid\text{past}]\le
 C e^{-k}\epsilon(\epsilon/a_j)^2 e^{-2^l}.                          \tag{4}
\]
For example, split the square into \((K-A)^2a_j^2+u^2\), integrate the Gaussian in u, and take \((K-A)^2/(2\Lambda^2)\ge 5\). For \(\sigma=0\) every excess vanishes.

**One path controls the best value lost.** Mark the root for analysis. Whenever the marked group is expanded, mark the successor containing a true maximizer among its survivors, with fixed ties. Otherwise leave the mark alone. The indicator that the next expansion is marked is measurable before its fresh noise, for the fixed f. The best true value within the mark falls by at most \(2z_G\) on that expansion. Indeed if its previous maximizer x is discarded, a fitted maximizer y satisfies \(S(y)>S(x)+2d_j\) and hence \(f(y)>f(x)-2z_G\). If x survives there is no loss. The new marked priority is at least its best true value minus \(z_G\), directly from (2) and the definition of excess.

Let Z sum \(z_G\) over all completed marked expansions through the horizon. At every selection the largest queue priority is therefore at least \(\max_X f-3Z\). There is at most one marked expansion per pair \((j,l)\). Summing the conditional estimates (4) over this path gives
\[
                            \mathbb E Z\le C e^{-k}\epsilon.          \tag{5}
\]
The dyadic sum in j converges by \(\epsilon\le a_J\), and \(\sum_{l\ge0}e^{-2^l}\) is finite. The mark is never computed by the algorithm.

**All overly optimistic parents are affordable.** Every member x of a selected nonroot group F survived its parent's filter. For parent G at scale i,
\[
 U_F\le S(x)+3d_i\le f(x)+4d_i+z_G .
\]
Thus every query at level j, even in an interrupted batch, has
\[
       g(x)\le C_0 a_j+3Z+z_{\mathrm{parent}},                        \tag{6}
\]
where the parent term is zero at the root and \(C_0\) also covers the root oscillation. This uses \(a_i\le\lambda a_j\) and remains valid at the continuing terminal scale.

Each completed parent has at most \(2^D\) immediate children, each with at most a pivots and at most \(\max(2,1+\lambda^2)\) times the parent's repetitions per pivot. Consequently, pathwise,
\[
 \sum_{t=1}^T z_{\mathrm{parent}(t)}
 \le C\sum_{G\ \mathrm{completed}} n_{j,l} z_G.
\]
Whether a selected batch will complete is known before the batch starts. Also \(\sum_{G\ \mathrm{completed}} n_{j,l}\le T\). Conditional expectation and (4) show
\[
                \mathbb E\sum_{t=1}^T z_{\mathrm{parent}(t)}
                      \le C T e^{-k}\epsilon.                         \tag{7}
\]
This step avoids estimating the maximum noise among a large collection of scores. In particular it covers choosing the winner adaptively and spending part of the budget on its children.

Call a query good if \(g(x)\le 2C_0 a_j\). On every other query (6) bounds the gap by \(6Z+2z_{\mathrm{parent}}\). By (5) and (7) their expected total is at most \(C T e^{-k}\epsilon\). Markov's inequality gives \(C'T\epsilon\) at failure probability at most \(\delta\) for the confidence-tuned policy. All remaining estimates are deterministic.

## Deterministic cost of the good queries

At the terminal scale all good queries together cost \(O(T\epsilon)\). Before the terminal scale there is at most one group per cell at every level, so at most \(L_j\) groups. Count the first pull of each pivot separately within each batch. The rest of the good queries before the terminal level contribute at most
\[
 C v^2\sum_{j<J} L_j a_j^{-1}(1+\log(a_j/\epsilon))
 \le C v^2 L_J/\epsilon
 \le C T\epsilon .                                                    \tag{8}
\]
The sum is geometric after indexing backward from J. The last inequality uses the defining test for J.

For \(p<1\), good first queries cost at most \(C B^p\sum_{j\ge0}a_j^{1-p}\le CB\). For \(p>1\), all good first queries with \(a_j\le B H^{-1/p}\) cost at most \(C B H^{1-1/p}\) if \(H=T\) by counting at most T actual pulls. If \(H=N\), the same bound follows by summing \(CN a_j\) over these scales. The coarser good first queries cost at most \(C B^p\sum_{a_j>B H^{-1/p}}a_j^{1-p}\le C B H^{1-1/p}\).

At \(p=1\) the following stronger fact is useful. For **any** p, good first queries before the terminal scale obey
\[
                    \sum_{\text{good first}}g(x)^p\le C B^p.        \tag{9}
\]
Assign each site to one chart. In one such chart let \(G=\max_X f-f\) in those coordinates. This function can be signed off X. Its nonconstant part has Sobolev norm of order \(s=\nu+m/2\) at most \(CB\) by the smooth-manifold Sobolev trace theorem. The only facts needed from that theorem are localization in a smooth chart, bounded smooth coordinate changes at fixed order, and the trace on an m-plane. For the latter, integrate the Fourier transform in the \(D-m\) normal frequencies and use weighted Cauchy–Schwarz. The integral of the inverse ambient weight in those frequencies is \(C(1+|\xi|^2)^{-s}\), giving the asserted tangential bound. Equivalently apply the usual trace theorem after locally flattening M. A smooth map and its inverse on fixed compact coordinate neighborhoods preserve the requisite bounds by the chain rule, change of variables, and for fractional order the double-integral seminorm. The constant term is reproduced by the approximating polynomials.

For side-h dyadic cubes Q in this chart there are polynomials of fixed degree with errors \(E_Q\) satisfying
\[
      \|G-P_Q\|_{\infty,Q}\le E_Q,\qquad
                    \sum_Q E_Q^2\le C B^2 h^{2\nu}.                 \tag{10}
\]
For detail, let \(e_Q\) be the homogeneous order-s Sobolev seminorm. For integral s use the top-order derivative norms in \(L^2\). For \(s=k_0+\theta\), \(0<\theta<1\), use the square root of the sum over \(|\beta|=k_0\) of
\[
 \int_{Q\times Q}\frac{|D^\beta G(u)-D^\beta G(v)|^2}
                           {|u-v|^{m+2\theta}}\,du\,dv.
\]
These squared seminorms add to at most \(C B^2\) over a partition. On the unit cube subtract the unique polynomial of degree at most \(\lceil s\rceil-1\) that sets the means of all derivatives through that degree to zero, solving in descending order. The top zero-mean derivatives are controlled in \(L^2\) by Poincaré's inequality at integral s, or by the variance identity and bounded diameter at fractional s. Repeated Poincaré inequalities control the rest. The unit-cube Sobolev embedding \(H^s\hookrightarrow C^0\) and rescaling give \(E_Q=C h^\nu e_Q\), proving (10).

Each chart cell of side h meets only a bounded number of ambient cells of side h, with at most a first queries in each before the terminal level. Let \(u_Q\) be the largest good first gap in Q, zero if none. Then \(u_Q\le C B h^\nu\). For \(u_Q\le 4E_Q\) the sum of \(u_Q^p\) at this level is at most \(C B^p h^{\min(m,mp/2)}\) by (10) and the finite-sequence norm inequalities. This sums geometrically.

For each remaining Q write \(V_Q=\sup_Q|G|\ge u_Q\). Its polynomial is within \(V_Q/4\) on the entire cube and has gradient at most \(C V_Q/h\) by finite-dimensional norm equivalence. A dyadic descendant of fixed depth b containing an absolute maximizer thus satisfies \(V_Q/4\le |G|\le V_Q\) throughout. Spread \(u_Q^p\) uniformly over this descendant. At a point receiving charge, ignore null dyadic boundaries and take the first charging cube. For the first b levels each density is at most \(C B^p\), by \(u_Q\le C B h^\nu\). Every later charging cube is inside the first marked descendant, so its witness has \(u_Q\ge |G(x)|/4\). The current mark also yields \(u_Q\le4|G(x)|\). Hence \(h^{-m}\le(C B/|G(x)|)^p\), and summing the densities \(C |G(x)|^p h^{-m}\) up to that limit is geometric with total \(O(B^p)\). Integrate over x and sum over the fixed charts. This proves (9) and, with (5)–(8), completes (1).

## Continuous box and simple recommendation

For a box use a finite grid fine enough that the box maximum exceeds its grid maximum by at most \(CB T^{-1/p}\). Indeed a restricted Sobolev extension has \(|f(x)-f(y)|\le C B |x-y|^\alpha\) for \(\alpha=\min(1,\nu/2)\), by Fourier Cauchy–Schwarz with \(|e^{iu}-1|\le C|u|^\alpha\). Use mesh at most \(T^{-1/(p\alpha)}\). The previous arguments apply with an identity chart and the count \(L_j\le C(B/a_j)^p\). The extra \(CBT^{1-1/p}\) is absorbed in (1) with \(H=T\) and the finite-cloud noise branch omitted. This gives a finite algorithm even when the continuum optimizer is on the boundary. A standard fixed extension bound suffices for the equivalent intrinsic Sobolev norm on a box.

For a recommendation, take the \(\lceil T/2\rceil\) queries with the **smallest** nominal scales \(a_j\), with fixed ties, then choose one uniformly. Only the proof uses
\[
 \epsilon_0=B T^{-1/p}(H/T)^{(1-1/p)_+},\qquad
 \eta=\max\{\epsilon_0,w(v)\}.
\]
Observe \(\epsilon_0\ge BT^{-\max(1,\nu)}\) since \(1/p=\nu/m\le\nu\) and \(H\ge1\). Thus \(\epsilon\le C\eta\). We show that fewer than half of the queries have \(a_j>C_*\eta\) for a sufficiently large fixed \(C_*\). Choose \(C_*\) large enough that \(C_*\eta\ge\epsilon\), so terminal repeats are excluded. Repetitions beyond first visits at these larger scales number at most
\[
 \begin{aligned}
 C v^2 L_J \sum_{j:\,a_j>C_*\eta} a_j^{-2}(1+\log(a_j/\epsilon))
 &\le C T(\epsilon/(C_*\eta))^2 (1+\log(C_*\eta/\epsilon))\\
 &\le C'T(1+\log C_*)/C_*^2 .
 \end{aligned}
\]
Here the last bound uses monotonicity in \(\epsilon/(C_*\eta)\) on \((0,1]\). The number of first visits is at most \(C\sum_{a_j>C_*\eta}\min(N,(B/a_j)^p)\). When \(p\le1\) or \(N\ge T\), this is bounded by \(C T/C_*^p\). In the other case put \(R=T/N>1\) and \(b_N=B N^{-1/p}\), so \(\epsilon_0=b_N/R\). If \(R\le C_*\), the count is at most \(C N(R/C_*)^p\le CT/C_*\). Otherwise it is at most \(C N(1+\log(R/C_*))\le CT/C_*\).

Thus (6) bounds the recommended gap by \(C\eta+3Z+z_{\mathrm{parent}}\), and conditional uniform sampling bounds the last term's conditional mean by \(2T^{-1}\sum_t z_{\mathrm{parent}(t)}\). Equations (5) and (7) show the recommendation has expected gap at most \(C\eta\) for the expectation policy. Markov's inequality on the excess also yields gap \(C'\eta\) with probability at least \(1-\delta\) for the confidence policy. The guarantee holds for \(p<1\) too. This bounds the best true value ever queried as well. To compare with the manifold maximum add the discretization gap once. The recommendation can be implemented by tracking a count and a uniform sample at each level, taking \(O(\log(eT))\) extra storage. Ties at the threshold can be randomized independently so each query of that level has equal chance.

## Optional finite-cloud improvement for a large budget

When \(T\ge C_1 N\), one can remove the deterministic floor from the expected **recommendation** bound while retaining (1). This variant may depend computationally on the ratio \(B/\sigma\). Assume \(0<w(\sigma)<B\), use \(k=1\), and remove the upper cap on J. The depth is still finite as \(\sigma>0\), and \(\epsilon\le C w(\sigma)\). If a selected group at entry scale j has \(l=0\) and \(n_j=1\), jump before observing anything to the largest depth i from j through J at which the entire group still occupies one dyadic cell and every intervening repetition count is one. Expand and fit there, with the depth-i margin and successor rule. All other expansions are unchanged. Spatial levels skipped this way incur no calls.

Inequality (6) uses the **entry** scale j for the batch's gaps, and (4) uses its actual fitting scale i. The jump is chosen from the pre-batch geometry. A marked path visits each fitting depth at most once before the terminal repeats, and the successor-to-parent batch ratio is still bounded because the jump preserves a count of one. All deterministic first-visit estimates use entry cells, with the same one-group-per-cell property. In (8) repeated visits before J occur only for nonjumping batches, so all earlier bounds persist. A batch jumping to J from a coarser entry is charged as a first visit at that entry.

There are \(O(N)\) batches with repetition count one. Include also the exposed count-one groups still awaiting selection as leaves. This family forms a rooted tree or is empty since (3) is nondecreasing in j. At a vertex with exactly one count-one successor, either at least one label is permanently removed there or the group would have fit entirely into the single successor cell and jumped farther. Each such removal is distinct. The leaves are nonempty disjoint groups, and the number of branching vertices is no greater than the number of leaves. This proves the count. For nonterminal batches with \(n_j\ge2\), the planned size is at most twice the planned number of repetitions beyond the first. Using these planned counts covers an interrupted last batch. The earlier low-scale count argument now leaves at least half the T pulls at \(a_j\le C_*\epsilon\) for large enough \(C_1,C_*\). This yields expected recommended gap \(C w(\sigma)\) with no residual deterministic term. The median-scale recommendation avoids needing a known covering constant. For \(\sigma=0\), the same result follows directly by caching exact pivot values, skipping to the first branching depth in each nonsingleton group, and giving a singleton its exact priority after one observation. Once a previously evaluated exact-priority singleton leads, it is optimal by the marked-path argument and can be repeated. The tree is finite and there are at most N paid distinct visits before this occurs. Returning the best exact observation suffices when \(T\ge N\). Formula (9) and the first-visit bounds are unchanged at the entry scales, with repeated optimal visits costing zero.

## A powered-loss version

With the same expectation policy, write \(w_\infty=B^{p/(p+2)}(\sigma^2/T)^{1/(p+2)}\). For every cloud and on the box,
\[
                  \mathbb E\sum_{t=1}^T g(x_t)^p
                          \le C (B^p+T\min\{B,w_\infty\}^p).
\]
Choose K sufficiently large for all \(p\le D/\nu\). Integration of the same tail as in (4) bounds the conditional p-th moment by \(C\epsilon^p(\epsilon/a_j)^2 e^{-2^l}\). For \(p\le1\) use subadditivity on the marked path. For \(p>1\) use Minkowski over the at most one marked expansion per pair, assigning zero to unused pairs. This gives \(\mathbb E Z^p\le C\epsilon^p\). The immediate-child count proves (7) with p-th powers. Good first visits use (9), and good terminal visits cost \(O(T\epsilon^p)\). Here \(T\epsilon^p\le C(B^p+T w_\infty^p)\).

For good extra visits, assume \(0<w_\infty<B\), since the cases of no noise and the trivial cap need no estimate. For \(\theta=p/(p+2)\) interpolate the two count bounds,
\[
 L_j\le C (B/a_j)^{p\theta}(T\epsilon^2/\sigma^2)^{1-\theta},
 \qquad j\le J .
\]
Thus the extra visits before J cost at most
\[
 C\sigma^2\sum_{j<J} L_j a_j^{p-2}(1+\log(a_j/\epsilon))
 \le C B^{p\theta}(\sigma^2)^\theta T^{1-\theta}
       \epsilon^{p-(p+2)\theta}
 = C T w_\infty^p.
\]
Indeed \(p-2-p\theta=-4/(p+2)<0\), so the sum after substitution is geometric backward from J. For a box include the grid approximation error using \((a+b)^p\le C_p(a^p+b^p)\). The cumulative result (1) uses the direct first-power argument, which is important for \(p<1\).

## Optional extension to unknown Gaussian variance

For independent, identically distributed centered Gaussian noise, its standard deviation need not be supplied for the **expectation** results (1), the ordinary recommendation bound with the deterministic floor, and the powered-loss bound. A short estimation stage can be paid for without adding a logarithm to those rates.

Take \(r=\lceil C_1\log(eT)\rceil\), with \(C_1\) a sufficiently large fixed constant depending on \(\nu\). When \(2r>T/2\) the horizon is bounded by a fixed constant and arbitrary queries and recommendation suffice for these three bounds. Otherwise run the expectation policy for r steps with the provisional proxy
\[
                     \sigma_0=B r^{-1-\nu}.
\]
For each of these steps query its chosen site twice consecutively, feeding only the first response to the policy. Set
\[
 \hat\sigma^2=\frac1{2r}\sum_{i=1}^r (Y_{2i}-Y_{2i-1})^2.
\]
The differences cancel their means even though sites are adaptive. Conditional on the history before each pair, the difference is centered Gaussian of variance \(2\sigma^2\) with a law independent of that history. Hence \(r\hat\sigma^2/\sigma^2\) is chi-squared with r degrees of freedom for \(\sigma>0\). Exponential Markov bounds with moment generating function \((1-2t)^{-r/2}\) give
\[
 \Pr(\sigma\le 2\hat\sigma\le4\sigma)\ge1-2e^{-c r}\ge 1-T^{-\max(1,\nu)}.
\]
The interval holds surely at zero variance. Restart the expectation policy for \(T-2r\ge T/2\) steps using proxy \(2\hat\sigma\), returning its recommendation. Conditional on the pilot, future noise is fresh. On the displayed event the bounds with this proxy match those with the true standard deviation up to constants, since both horizons and both noise levels are comparable. Off the event use the oscillation bound. Its probability absorbs both the cumulative and powered first-visit terms and the ordinary recommendation floor \(\epsilon_0\ge B T^{-\max(1,\nu)}\).

To check the cost of the pairs, first suppose \(\sigma\le\sigma_0\). At horizon r the powered stochastic term before the factor two for duplication is at most
\[
 B^p r^{1-(3+2\nu)p/(p+2)}\le B^p
\]
since \(p=m/\nu\) and \(m\ge1\). The first-power stochastic term is at most \(\sigma_0\sqrt{Nr}\le B\) if \(N\le r\). For \(N>r\) it is at most \(B r^{1-(3+2\nu)/(p+2)}\le B r^{(1-1/p)_+}\), by the same exponent inequality. The deterministic terms are already bounded by the full-horizon terms.

If \(\sigma>\sigma_0\), bound the pilot by \(CBr\) and \(CB^p r\) in the two losses. The full stochastic term in (1) is at least \(B\sqrt{T}r^{-1-\nu}\), because all three branches at \(\sigma_0\) are at least this large. The powered stochastic term is at least \(B^p T^{2/(p+2)}r^{-(2+2\nu)p/(p+2)}\). Both dominate their respective pilot costs up to fixed constants since r grows only logarithmically. This proves the extension.

The arguments use fixed, exact coordinates and fresh random noise. They require no graph eigenvectors, atlas in the policy, or lower bound on cloud separation. The unknown-variance argument uses a common Gaussian law. The general sub-Gaussian result still assumes a valid noise proxy. The smoothness and norm bound remain supplied in both versions.
