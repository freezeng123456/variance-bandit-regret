# Independent endpoint audit

## Working brief

**Question.** Do continuously shrinking proxy signals, clustered inspections, or repeated use of a variance allowance invalidate the price in [expected_profile.md](EXPECTED_PROFILE.md)?

**Assumptions.** I used the version with SHA-256 prefix d4523438d9a5, the public-history kernel with independent fresh policy randomization, fixed positive \(Q\), fixed \(K\), and the cap-independent \(r=1\) policy of [MOMENTS](MOMENTS.md).

**Verdict.** I found no failing regime in this model. The triangle calculation is correct. The ratio to fixed-alternative hitting can be arbitrarily large even over convex three-label polytopes.

**Obstacle.** The definition of the price quantifies over real phases, arbitrary periods, and a continuum of limit profiles. Testing only fixed alternatives drops a binding constraint.

**Decisive test.** I derive a finite vertex-pair test for polytopes and a finite graph with certified upper and lower price bounds for any effectively specified compact semialgebraic class. The graph only needs rational age vectors. Cost of solving the graph can be large.

## Proof checks

### Scaling and continuously varying truths

Real \(L\) permits the exact substitution \(L\mapsto L^{1/c}\), including zero and infinite exponents. In the converse one must dilate the *unclipped* profile by \(1+\delta\) before dividing the approximate age inequality by \(1+\delta\). A desired \(\gamma\le A\) stays below \(2A\). The net clip \(B=2A+3\) cannot bind on any witnessing label since \(2\bar\beta_i\le1+2A+6\eta\), with room for another \(\eta\) in the exponent. For \(\gamma>A\) a grid of spacing at most \(A\) works by a zero-exponent label. In the upper direction, compressing a list by \(c<1\) uses the profile divided by \(c\) and gives right side \(c+\gamma\). Both operations preserve strict-before ages at event times.

For (3), rational exponents strictly inside the slack suffice even when the limit exponent is infinite. At a trivial upper bound \(h_i\le1\) omit the condition. An unbounded semialgebraic subset of the real line contains a tail. This justifies witnesses at *every* sufficiently large horizon for a fixed finite net.

In (4), after dividing out powers of \(z\), use \(z>0\) first and then \(f(z)\to0\) to conclude \(P(0,0)=0\). Thus \(H\le C_1\log n/n\), \(n\ge e^{d^2}\), permits projection to \(H=0\) with error \(O((d^2 e^{-d^2})^\lambda)=o(L^{-p})\) for every fixed \(p\). With \(\gamma_n\le P\) this preserves positivity of \(g\) and all limiting exponents. The limit profile is tested at each original phase \(x_n\). Taking the limit of the phases first could lose the bound at jumps. A finite-exponent witnessing label recurs on a subsequence, so the positive margin proves (8) at the original phases. For \(\gamma_n>P\) the winning outsider has \(h_i\ge w_{\min}\) and age at most \(P\).

### Likelihood and clusters

The matching law fixes its variance allowance before the action. On the matching prefix the actual maximum variance is bounded by the common allowance. Multiplication by \(P_{u-1}\) cancels its reciprocal under the reference tape identity. Each unit bin of \(\log(t/u)\) has harmonic mass at most two, giving at most \(2c\sum_{\ell\ge1}\ell^{-2}<4c\). For a changed label the exact recursion is
\[
 e^{S_{\rm new}}=(1+h/m_0)e^S+c^{-1}h^2 u(1+\log(t/u))^2 .
\]
This gives (5) with a single constant, also valid on unchanged outsiders. A failed start on a low-cost tape contributes at least a constant times \(L^{1+\eta}\) to \(gN_Z(t)e^{-S_t}\) since \(t\asymp L^x\) and \(N_Z(t)\ge t/2\). Its probability is \(O(L^{-\eta}/d)\). The different checkpoint laws need no common coupling beyond the reference tape.

The rightmost-first intervals really are disjoint. After removing the marked points in \([y,x]\), every remaining marked endpoint is strictly below \(y\). A selected interval removes at most \(1+(x-y)/\eta\) starts, bounded by \(C_0 N[y,x]/(\eta^2 d)\). Thus \(O_\eta(M/d)\) marked starts suffice pathwise. In unrolling (5), the suffix charge includes the event that creates the branch. The age bound \(x-s\le4(A+1)\) makes the total relaxation, including net and mesh errors, at most \((6+8(A+1)+4)\eta<\delta\). Coverage is on \((x,x+\eta]\), so the previous interval handles a disputed left endpoint. Dropping the event at \(M\) leaves that endpoint unchanged. Moving earlier events to \(x_0\) only improves later coverage, and the preceding copy covers the periodic seam.

### Joint variance and restart

Plan all probe intervals deterministically, including those that are never used. Before a fresh mark the probability of probing its label is at most \(C_{\rm list}d/k\). A pass with \(h_i>2d/\sqrt{k}\) requires squared error at least \(h_i^2/4\). Multiplying by the marking probability before taking expectation proves (10) with the unconditional actual-law \(q_j\). No conditional budget after survival is used. At the target, the squared-error threshold \(d^2/k\) instead yields total false-reading probability \(O_{\rm list}(Q/d)\).

For a fixed truth choose one witness deterministically for each relevant dyadic \(n\). Its nominal time is strictly less than \(n\), so its full epoch is over and passage is necessary to reach \(n\). If the same probe \(j\) in epoch \(k\) is used repeatedly, its total charge is bounded by
\[
 C_{\rm list}d q_j\frac{g}{k h_i^2}\sum_{n\mapsto j}n
 \le 2C_{\rm list}d q_j\frac{g\,\max_{n\mapsto j}n}{k h_i^2}
 \le 4C_{\rm list}d q_j L^{1-\epsilon/2}.
\]
The ratio of the summed bound to \(M\) is \(O_{\rm list}(Qd^2 L^{-\epsilon/2})\). The intervals are disjoint even on paths where an alarm causes the future slots to be used differently. For (9), at most a list-dependent constant of slots in the preceding epoch are probes, so every top label receives a fixed fraction of that epoch. The product has conditional expectation one and its log on passage is at least \(c'nH-3D/4\). Summing \(nH\min(1,e^{CD-c'nH})\) over doubling \(n\) gives \(O(1+D)\).

The restart mixture works because the fresh controller uses the same nominal horizon and ignores the hidden history. All hidden branches, including padding, have the same conditional mean, preventing any between-branch variance term. Conditional on a virtual transcript the fresh controller's action probabilities can be taken to depend only on that transcript. Equivalently, its independent private tape has the same posterior for all compatible hidden branches since the likelihood of the observations given actions is independent of that tape. For fixed \(\epsilon>0\) the resulting cost divided by \(M\) is at most \(C\max(P,\epsilon)+o_{Q/\epsilon}(1)\). Sending \(\epsilon\) to zero after the horizon gives (7). The proof uses the public-history kernel assumption throughout.

## Two labels suffice on each ray

Write \(a(S)=\min_{i\in S}a_i\), with empty minimum infinite. At \(\gamma=0\) it suffices to test the supports of fixed strict alternatives. Indeed, for a zero-\(\gamma\) profile let \(S=\{i:\beta_i>0\}\). Apply (4) with the residual \(\max(H,\max_{i\in S}h_i)\), whose zero set contains \(\mu\). If \(S\) is nonempty, the projection error along the realizing sequence is \(O(L^{-p})\) for some \(p>0\), while \(g=L^{-o(1)}\). A projected fixed strict alternative therefore exists with support contained in \(\{\beta_i=0\}\). The empty \(S\) case is immediate.

For a positive-\(\gamma\) ray normalize to \((1,\alpha)\). Discard infinite ages and exponents. Its constraint for every scale holds if and only if either

* some \(i\) has \(\alpha_i\le1/2\) and \(a_i\le1\), or
* some \(i,j\) with \(\alpha_i<1/2<\alpha_j\) satisfy
\[
 (2\alpha_j-1)a_i+(1-2\alpha_i)a_j\le 2(\alpha_j-\alpha_i).
\]

Indeed, each label covers scales \(z>0\) with \(a_i-1\le(1-2\alpha_i)z\). Unless one label suffices, a half-line extending to infinity must overlap a half-line covering small positive scales. The displayed test is exactly that overlap.

## Finite test for polytopes

Slice \(\mathcal M\cap\{H=0\}\) into closed cells by a maximizing outsider \(\ell\) with \(\nu_\ell\ge b\) and a sign choice for every \(\nu_i-\mu_i\). On each cell \(g,h_i\) are nonnegative affine functions. Use the vertices of the **sliced** cells. For every strict vertex \(v\) require \(a(V)\le1\), where \(V=\{i:h_i(v)>0\}\). For each vertex \(u\) with \(g(u)=0\) in the same cell, write \(U=\{i:h_i(u)>0\}\) and additionally require
\[
                  a(U)\le1\quad\text{or}\quad a(U)+a(V)\le2.
\]
Necessity follows from \(v\) and the segment \((1-L^{-\gamma})u+L^{-\gamma}v\). For \(\gamma>0\) the latter gives exponents zero on \(U\), \(\gamma\) on \(V\setminus U\), and infinity elsewhere. Its test is \(\min(a(U),a(V)+2\gamma)\le1+\gamma\) at every positive scale.

For sufficiency, pass to a subsequence in one cell and express each point as a convex combination of its finitely many vertices. Some strict vertex \(v\) has coefficient at least a constant times \(g\), since \(g\) is affine and bounded by one. Some vertex \(u\) has coefficient bounded away from zero. Fix both along a further subsequence. Then \(\beta_i\le\gamma\) on \(V\) and \(\beta_i=0\) on \(U\). For \(\gamma=0\) the strict vertex alone suffices. For \(\gamma>0\), \(g\to0\) forces \(g(u)=0\), and the pair test gives coverage. This also handles finite unions of polytopes.

## A finite price bracket for semialgebraic classes

Choose rational \(0<\Delta<1\) and a positive integer multiple \(B\) of \(\Delta\). Use grid-boundary ages \(a\in\{\Delta,2\Delta,\ldots,B\}^{J}\). Such an age vector violates (2) if and only if
\[
 \forall R>1,\ \forall e>0,\ \exists L>R,\ \exists\nu\in\mathcal M:
 \quad H=0,\quad g\ge L^{-(B+1)},\qquad
 h_i^2 L^{1-a_i}\le e g\quad(i\in J).
\]
This is a first-order real-field test after clearing rational powers using positive roots. A strict violation by a profile forces \(\gamma<B\) by a zero-exponent label and makes every displayed ratio tend to zero along a realizing sequence.

Conversely, minimize \(\max_i h_i^2 L^{1-a_i}/g\) over the compact set of \(\nu\in\mathcal M\) with \(H=0\) and \(g\ge L^{-(B+1)}\) at \(z=1/L\) wherever nonempty. The graph of this minimum \(f(z)\) is semialgebraic. The test gives \(z_j\downarrow0\) with \(f(z_j)\to0\). The graph-polynomial argument of (4), just on this sequence, yields \(f(z_j)\le C z_j^{1/m}\) for some finite positive integer \(m\). Extract limiting exponents of the minimizers using \(\gamma_j\le B+1\). Taking logarithms gives \(a_i+2\beta_i\ge1+\gamma+1/m\) for every label. Thus the strict violation is genuine. Exact implementation by real quantifier elimination is possible, for example, when both class and target have algebraic data.

Keep passing ages as graph states. At a boundary choose a subset of labels to probe, pay their total weight, and reset their next ages to \(\Delta\). Increment other ages by \(\Delta\), disallow overflow, and require a passing next state. Let \(R_{\Delta,B}\) be minimum cycle cost divided by elapsed time and \(W=\sum_i w_i\). Then
\[
 (1-\Delta)(R_{\Delta,B}-W/B)\ \le\ R_{\mu,1}\ \le\ R_{\Delta,B}.
\]
The right bound holds because every cycle extends periodically and checking right endpoints suffices between grid instants. For the other direction, compress a feasible list by \(1-\Delta\), repeat a large number of periods and compress the total length further to the preceding multiple of \(\Delta\). This last relative loss tends to zero. The margin is at least \(\Delta\). Round every event backward to the grid, increasing any witnessing age by at most \(\Delta\), and merge duplicates. A witness strictly before an evaluation time remains strictly earlier. Add all labels every \(B\) at cost \(W/B\), taking a common period. This gives a graph cycle or closed walk and proves the bracket by approximation. For polytopes the vertex-pair test ignores all ages above two, so one overflow state per label representing any age above two, including infinity, removes the \(W/B\) surcharge entirely.

## Separation and its dependence on proxy decay

In the reviewed triangle, a coefficient \(r\) on the target vertex and \(s\) on the last vertex give \(g=(sq-4wr)_+\), \(h_B=sq\). The edge \(r=0\) attains \(h_B=g\). The first three candidate costs in units of \(w\) are \(4,10/3,24/7\). All later costs exceed \(7/2\), confirming the stated \(5/24\).

As an independent arithmetic check I enumerated the overflow graph with step \(1/2\). It has 11 passing states and 37 edges. With cost \(c\) measured in units of \(w\), integer edge weights \(6c-10\) have no negative cycle by repeated distance relaxation from all-zero initial distances. The three-step cycle playing A, nothing, B has weight zero. This checks the grid optimum. The continuous-time conclusion uses the interval proof.

More generally take \(0<w_B<w_A<b<1\), target \((b,b-w_A,b-w_B)\), and add the curve \((b,b+t,b-w_B+t^p)\), \(0\le t\le q\), with rational \(p>0\), \(q<1-b\), \(q^p<w_B\). For \(p\le1/2\) probing B every unit is optimal. For \(p>1/2\), writing \(a,a'\) for the two ages, coverage requires \(a\le1\) or \((2p-1)a+a'\le2p\). Between consecutive A events the initial length one needs no B. A B at elapsed time \(u\) extends the endpoint at most to \(1+u/(2p)\). Taking each B at the previous endpoint attains this recursion. No B before the interval helps beyond one, and omitting A entirely fails at large scales. Therefore
\[
 R_{\mu,1}=\min_{m\ge0}
 \frac{w_A+m w_B}{\sum_{j=0}^m(2p)^{-j}}.
\]
For fixed \(p>1/2\), as \(w_B\downarrow0\) this tends to \(w_A(1-1/(2p))\), by the infinite geometric sum for the lower bound and then fixed arbitrarily large \(m\) for the upper bound. At \(p=1\) the same result holds for the convex hull by the triangle argument with \(4w,w\) replaced by \(w_A,w_B\). Taking \(q=w_B/2\) for sufficiently small \(w_B\) gives convex three-site polytopes with arbitrarily large price relative to the fixed hitting cost \(w_B\). The horizon limit is taken separately for each fixed class.
