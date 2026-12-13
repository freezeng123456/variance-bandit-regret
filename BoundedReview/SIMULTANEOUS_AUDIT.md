# Independent check of simultaneous pointwise and minimax adaptation

**Verdict.** The two upper bounds in [SIMULTANEOUS](SIMULTANEOUS.md) survive the checks below. I take the fixed-target converse of [PROFILE](PROFILE.md) and the fixed-class result of [STRUCTURED](STRUCTURED.md) as given. The proof needs independent calendar vectors with a common mean, a fixed positive supplied variance cap, fixed dimension, and a known compact semialgebraic mean class inside the open cube. The global lower bound uses its extra geometric assumptions. This audit concerns the theoretical policies only.

**Main vulnerability.** For a fixed pilot, a single witness must explain all preceding off-top probes and the latest top checks. One can integrate out the random probe locations and charge every possible witness to the same product of errors around the true means. The moment at one is already finite and uniformly bounded over the entire potential schedule. Conditioning on those locations first could destroy this estimate. Restarting then uses only the actual stopping history. No probability of an exceptionally costly restart needs to be estimated under a misclassified truth.

**Further consequence.** The policy also attains a sharp limiting neighborhood bound for convex classes with a relative-interior constant. This controls moving truths by the weak price at their limit. A matching lower bound takes a supremum over sequences of truths approaching that limit.

## 1. Uniformity and compact pieces

Fix level \(j\) throughout the finite-horizon estimates. The sign argument in [STRATA](STRATA.md) only needs to decide tests at *fixed* limiting exponent vectors and positive tolerances. For each such test, equal powers are grouped after substitution. All potentially canceled groups are handled by the subset-sum signs. On every compact piece the leading nonzero coefficient sum is bounded away from zero and all coefficients are bounded above in magnitude. Eventual truth is therefore uniform on that piece. No assertion of uniformity across nearby exponent orderings is necessary.

In detail, if actual exponents from \(A_n\in P\) converge to \(y\) while \(H\le C\log^2 n/n\), then the test at \(y\) with any fixed positive tolerance succeeds at \(A_n\) for large n. Uniform eventual failure on P is impossible. Hence at each fixed \(A\in P\) the test eventually succeeds for every fixed tolerance. Taking successively smaller tolerances and larger scales realizes \(y\) in the common profile set. This argument covers empty profiles by contradiction and permits \(a=1\).

The pieces are compact because all nonzero sign requirements are replaced by closed inequalities separated from zero, zero signs are retained, and the class itself is compact. Finitely many different sign patterns give positive separation at a fixed level. A fixed target with its finite collection of nonzero signs belongs to its piece eventually. One should read the eventual-sign assertion in §1 as pointwise with a common answer on a sign part, uniform on its compact subsets. The whole open sign part need not admit a common cutoff.

For each fixed profile set the price is continuous on the closed weight cube. Upper semicontinuity follows from taking the infimum of linear costs. For lower semicontinuity, along \(w_m\to w\) one has \(w_m\ge(1-o(1))w\) coordinatewise on every positive component of \(w\), trivially on the others. Nonnegativity and homogeneity give the lower bound. Upward rounding, taking near-optimal lists at the resulting finitely many points, and adding rare grids with periods integer multiples of the associated list periods thus works uniformly. Each profile has a zero-exponent coordinate, so a rare grid gives a strictly positive common slack over a finite menu. When \(J=\varnothing\), play the selected top set with no probes.

## 2. Joint consistency and the dyadic tests

Condition on the pilot only. Generate a potential calendar without alarms independently of future vectors. Use a reached epoch \([n,2n)\) to pay at most \((1+2B)n\Gamma\) for its ordinary slots plus any incumbent slots in the first restart window after its last slot. This includes a possible last incomplete epoch as an overestimate. The first epoch costs \(O_B(N)\). The geometric sum for \(n\Gamma\le32D\) is at most \(64D\) before the fixed window factor, including the case \(\Gamma=0\).

For larger \(n\Gamma\), examine the preceding epoch of length \(n/2\). Conditional on potential slots, each selected top label has \(\Omega_K(n)\) independent observations. Its mean has variance \(O_K(Q/n^2)\). Each median group has size \(\Omega_K(n/\log n)\), so the probability of an individual group error beyond its median tolerance is \(O_K(Q/\log^2 n)\), eventually at most \(1/16\). The majority error bound is at most \(2^{-r}\) for \(r\ge10\log(n/2)\) groups. Thus the union of bad means at threshold \(\Gamma/16\) and bad medians costs after multiplication by \(n\Gamma\) and dyadic summation at most \(O_K(Q/D+N^{-3})\). Slot conditioning here is legitimate because only top statistics are being bounded.

Outside these bad events, any witness of the preceding pass has
\[
 |b(A)-\nu_i|\le\min\{\Gamma/8,4\log^2(n)/n\}\quad(i\in Z).
\]
The top-set spread is at most \(\Gamma/4\), which excludes a true winner in \(Z\). This also rules out a pass if \(Z\) is all labels. Otherwise \(g\in[7\Gamma/8,9\Gamma/8]\), with \(ng>1\), and the actual exponents lie in the required cube. The preceding feasibility test supplies a single A for the current top checks and every preceding probe. A different witness in an earlier epoch poses no difficulty. Requiring agreement only with the probes of that epoch would lose the next inequality.

Uniform continuity of the left load in the exponent vector holds uniformly in clock position, by summing \(\min(2r,e^{s-x})\) over the bounded number of points per unit clock interval for perturbation r. The compact-piece limit argument and finite menu give §4 equation (2) for all such A uniformly at large n. The initial rounding is valid separately for every label because \((uv-c)_+\le u(v-c)_+\) for \(0\le u,v\le1\) and \(c\ge0\). A strictly preceding nominal event belongs to a completed epoch. An event exactly at the boundary n is omitted by the left limit.

## 3. A simpler false-pass estimate

Write \(v_u=\max_i\operatorname{Var}(Y_{ui})\). For the potential probes through the preceding epoch use their disjoint subintervals \(I_\ell\), each of length at least \(c_j m_\ell\) in its epoch of length \(m_\ell\). Keep their independent uniform positions random. Define for analysis
\[
 V_\ell=m_\ell|Y_{\ell}-\nu_{i_\ell}|^2,\qquad
 U_\ell=\log(1+V_\ell).
\]
These quantities involve the unknown true mean. They need never be computed by the learner. Conditional on the pilot alone,
\[
 \begin{aligned}
 \mathbb E V_\ell
 &\le c_j^{-1}\sum_{u\in I_\ell}v_u,\\
 \mathbb E\exp\left(\sum_\ell U_\ell\right)
 &=\prod_\ell(1+\mathbb E V_\ell)
 \le \exp(Q/c_j).
 \end{aligned}
\]
The independence here follows from disjoint time blocks and fresh random locations. No top statistic, realized location, survival event or fitted target has entered the conditioning. This also works for the original positive-part logarithm in §4 since \(\max(1,V_\ell/C_j)\le1+V_\ell\) for \(C_j\ge1\).

For a passing witness and displacement \(h_i>2\log(m_\ell)/\sqrt{m_\ell}\) the error about \(\nu_i\) is at least \(h_i/2\). For smaller displacements the desired positive part is bounded by \(\log(8\log^2 m_\ell)\) for large epochs, using \(e^{s_\ell}\le\log(2m_\ell)\). Clipping at one makes this positive part zero. Thus simultaneously for any witness of the preceding pass,
\[
 U_\ell\ge(e^{s_\ell}-2\beta_{A,i_\ell}\log n)_+
              -O(1+\log\log n).
\]
There are \(O_j(1+\log\log n)\) terms. Summing and using §4 equation (2) shows that reaching n outside the bad top events forces
\[
 \sum U_\ell\ge \log(n\Gamma)+(\rho_j/2)\log n
                   -O_j((1+\log\log n)^2).
\]
Consequently the probability of that joint event times \(n\Gamma\) is at most
\[
 \exp\{Q/c_j+O_j((1+\log\log n)^2)\} n^{-\rho_j/2}
 \le n^{-\rho_j/4}
\]
for sufficiently large n. This is summable on dyadic n. The original moment argument with \(\lambda<1\) is also sound. Taking the moment at one removes the loss from the number of potential probes. A variance spike at a known realized location would invalidate a per-location averaged Chebyshev argument. Integrating over the potential locations as above avoids this issue.

At an included truth, on selecting its own piece the true mean witnesses all tests except on the union of measurement errors. The probe contributions are bounded in sum by \(O_j(Q/\log^2 N)\) using the disjoint subinterval budgets, the top averages by \(O_K(Q/D^2)\) using epoch budgets, and medians by \(O_K(N^{-4})\). All estimates hold uniformly over that piece and the pilot-selected list.

## 4. Actual restart and the two limits

The alarm is an actual calendar stopping time. On \(\{\sigma=n\}\), future time vectors have their original product law conditional on the stopped history. Their variance sum is at most Q. Draw fresh restart randomness. Never condition on values of unused potential probes. Within [RESUME](RESUME.md), the transcript of used diagnostics is generated without ordinary observations, so it leaves ordinary slots independent with their original laws.

The translated mesh starts at \(z=x(n\vee m_0)\) with \(m_0=\lceil\exp(\exp\sqrt d)\rceil\). For fixed mesh size, separation grows uniformly from this first point onward. Subinterval lengths remain proportional to the current calendar time. The survival estimates of STRUCTURED therefore acquire fixed factors only. If \(n<m_0\), initial ordinary play costs \(O_{K,Q}(1+\sqrt d)\) through the first window. Otherwise incumbent slots are already paid by the epoch charge. Incomplete windows cannot install an unverified decision. For at most \(1+(d-z)/L\) cycles, the per-cycle plan costs \((L+1)P_T(\nu)+O_{K,Q}(1)\). Thus the conditional bound is
\[
 P_T(\nu)[d-x(n)]+O_{K,Q}(L+d/L+\sqrt d)+o_{L,B}(1).
\]
The bounded pilot prices and the slow diagonal in L dispose of the remainder uniformly over histories and alarm times, including \(n=T\) where the suffix is empty. This argument does not require a small alarm probability under false classification.

On good pilots passing the distance requirement, the selected target lies within \(2r_N\) of the truth, so every gap differs by at most \(4r_N\). The finite menu gives a uniform per-list rate error \(O_j(r_N)\) and a uniform endpoint cost \(O_j(1)\). An executed partial epoch may contain a nominal probe as late as \(2(\sigma+1)\), which changes the endpoint cost by only \(O_j(1)\). Bad pilots cost \(O_j((1+d)N^{-1/2})\) in expected probe charges. Their ordinary costs are already uniformly bounded conditional on the pilot. Adding the prefix and conditional suffix cancels the random \(C_*x(\sigma)\) term in expectation. If the distance requirement failed, a new global policy on the remaining calendar also has the stated bound.

For included truths a good pilot necessarily passes and selects the correct piece once \(2r_N\) is below its separation. Comparing the chosen list and a best true-price menu list at both weight vectors costs \(O_j(r_N)\). Every ordinary pre-alarm slot is optimal and the probability of any alarm tends uniformly to zero. The conditional suffix bound then contributes \(o_j(d)\). For each j all errors are uniform on the finite union of pieces. Choose strictly increasing unbounded cutoffs large enough for both uniform estimates and all calendar constraints. Every fixed target is included eventually along this single sequence of levels. This establishes the asserted pointwise efficiency over the uncountable class and the uniform global guarantee, including zero prices.

## 5. A sharp neighborhood consequence

Put \(C(A)=R(\Delta(A),\mathcal E(A))\) for the weak price. The same policy can retain the stronger bound
\[
 \nu_T\to\mu\quad\Longrightarrow\quad
 \limsup_T\sup_{\text{laws at }\nu_T}\mathbb E R_T/d\le C(\mu).
 \tag{A}
\]
Indeed C is upper semicontinuous. Along a convergent sequence pass to a subsequence with fixed top set and fixed weak family. For each edge disjoint from \(Z(\mu)\), take convergent witnesses and a fixed winning outsider in the edge. The limit witness agrees on every limiting top coordinate and makes that outsider tie or better, so the edge contains a limiting weak edge. Edges meeting \(Z(\mu)\) can be served by periodic grids on those labels at vanishing cost. A fixed near-minimizer at \(\mu\) with the grids added proves the claim.

In the prefix bound keep \(\sup_{\|A-\nu_T\|_\infty\le2r_N,\ A\in\mathcal M}C(A)\) in place of \(C_*\). Its upper limit is at most \(C(\mu)\). The suffix uses the local version of the conditional restart estimate, with the same local bound on the pilot-rejection branch. The uniform errors in j require no new target-dependent cutoff. The two terms multiply complementary fractions of d. This proves (A).

For a convex class with a relative-interior constant, mix \(\mu\) and each of its finitely many weak witnesses with a small common fraction \(\delta\) of that constant. The resulting target \(\theta_\delta\) has scaled gaps \((1-\delta)\Delta(\mu)\). Each mixed witness is relatively interior and may be extrapolated slightly away from \(\theta_\delta\), yielding a strict crossing on the same support. Thus \(R_{\theta_\delta}\ge(1-\delta)C(\mu)\). Together with upper semicontinuity and \(R_A\le C(A)\) this gives
\[
 C(\mu)=\lim_{r\downarrow0}\sup_{A\in\mathcal M,\|A-\mu\|_\infty<r}R_A.
\]
For any admitted policy the fixed-target lower bound and a diagonal sequence of these mixed targets yield some \(\nu_T\to\mu\) whose deterministic-target liminf is at least \(C(\mu)\). Equivalently the local supremum over a fixed-radius ball, followed by shrinking the radius after the horizon limit, is sharp. This does not supply a matching lower bound for every prescribed speed of convergence of \(\nu_T\), or imply uniform convergence to the pointwise price. The two orders of limits matter.

The simplex and explicit polytope consequences in §6 are consistent with the strict/weak comparison and the proxy calculation. The polytope example is separate from the simplex construction. No bounded remainder for the simultaneous learner, finite-horizon implementation claim, or numerical ranking follows.
