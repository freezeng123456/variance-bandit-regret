# Pointwise prices across the transition to expected variance control

## Working brief

**Question.** Does a moment order tending to one change the pointwise price, or just the total number of inspections?

**Assumptions.** Keep the model and compact semialgebraic mean class of [expected_profile](EXPECTED_PROFILE.md), replacing the cap by \(\|\sum_{u\le T}v_u\|_{r_T}\le Q\) for a supplied \(r_T\ge1\) tending to one. Fix the target and require uniform worst-case expected regret of the minimax order.

**Evidence.** The same endpoint age constraint works throughout the transition. Its calendar speed depends on the moment order. The fixed-order prices of [react_profile](REACTIVE_PROFILE.md) also approach this price after normalization, with an explicit \(O(\sqrt{1-1/r})\) error.

**Obstacle.** On a rare surviving path the available conditional variance can be high. Dropping the surviving probability from the probe bound loses a full power of the calendar time.

**Decisive test.** Keep that probability to exponent \(\alpha=1-1/r_T\), charge each probe only once, and bound its entry probability by the very sum of regret charges being estimated. The resulting inequality is sublinear and closes uniformly.

## Statement and clock

Use the target, \(\mathcal M,K,Q,v_u,H,g,h_i,Z,J,w_i\), and the endpoint profiles \(\mathcal P\) and price \(R_{\mu,1}\) of [expected_profile](EXPECTED_PROFILE.md). The following proof specifies the changes to that argument. Let
\[
 \alpha=1-1/r_T\to0,\quad L=\log T,\quad d=\log L,\qquad
 M=\frac{\log(1+\alpha L/d)}{\log(1+\alpha)},\qquad m=\log M ,
\]
with the continuous interpretation \(M=L/d\) at zero. A policy can depend on the supplied moment order. Among policy sequences with uniform expected cumulative gap \(O(M)\), every sequence satisfies
\[
          \liminf_T \mathbb E_{\mu,\mathrm{det}}R_T/M\ge R_{\mu,1},
\]
and one sequence satisfies
\[
          \limsup_T\sup_{\mathrm{laws\ at\ }\mu}
                          \mathbb E R_T/M\le R_{\mu,1}.            \tag{1}
\]
In particular the price \(5/24\) of the three-site example remains in force throughout this regime, including \(\alpha L/d\) tending to zero, a positive constant, or infinity.

For calendar time t put
\[
   \ell_t=\log t,\qquad
   x(t)=\alpha^{-1}\log(1+\alpha\ell_t/m),\qquad
   D_t=m+\alpha\ell_t .
\]
At zero use \(x(t)=\ell_t/m\). The inverse log time has derivative \(D_t\) in x, and for \(u\le t\)
\[
 \frac{\ell_t-\ell_u}{D_t}
      =\phi_\alpha(x(t)-x(u)),\qquad
 \phi_\alpha(a)=\frac{1-e^{-\alpha a}}{\alpha},\quad\phi_0(a)=a .
                                                                    \tag{2}
\]
The right side is at most a and converges to a uniformly on bounded sets. Also \(\ell_t-\ell_u\ge m(x(t)-x(u))\).

We have \(m\to\infty\) and \(x(T)\sim M\). Indeed \(M\ge\log(1+L/d)\) eventually by concavity, and \(M\le(1+o(1))L/d\). Write \(z=\alpha L/d\). When \(\log(1+z)\le\sqrt d\), the inequalities \(1/(1+z)\le\log(1+z)/z\le1\) give \(m/d\to1\). Replacing d by m inside \(\log(1+z)\) therefore gives a relative \(o(1)\) error by concavity. Otherwise it changes the numerator by at most \(\log(d/m)=O(\log d)=o(\log(1+z))\). Finally \(\log(1+\alpha)\sim\alpha\) off zero. These facts also allow clocks with \(\alpha=0\) along subsequences.

## Lower bound

Repeat the endpoint converse with \(x(t)\) above, period endpoint \(x(T)\), and the same fixed \(A,B,\eta,\delta\) and finite net, taking \(20(A+3)\eta<\delta\). Use a real checkpoint t at mesh x and observe through \(\lfloor t\rfloor\). In the witness inequalities (3) of expected_profile use \(\exp(D_t)\) in place of L. This tends uniformly to infinity. On a matching transcript give each changed label at \(u\le t\) allowance
\[
         v=\frac{cP_{u-1}^{-1/r_T}}{u(1+\log(t/u))^2}.
\]
Use the same copying probabilities. The matched-transcript identity gives
\(\|v_u\|_{r_T}\le c/[u(1+\log(t/u))^2]\), and Minkowski proves the cap. Top labels are unchanged. At an outsider event \(s=x(u)\) with negative log match probability S just before it, the counterpart of (5) is
\[
 S_{\rm new}\le
 \max\{S+C_0,\;\alpha S+\ell_u-2(\bar\beta_i-\eta)_+D_t+
                      2\log(1+\ell_t-\ell_u)+C_0\}.               \tag{3}
\]
Here \(\bar\beta_i=\min(B,\beta_i)\). Among tapes costing \(O(M)\), a failed checkpoint with
\[
              S_{\lfloor t\rfloor}<\ell_t-m-(\gamma+2\eta)D_t
\]
has probability \(O(e^{-\eta D_t})\) under the deterministic target by the prefix inequality. Indeed at least \(t/3\) top pulls occurred since \(x\ge4(A+3)\) implies \(t\ge M^{4(A+3)}\), and \(g\ge e^{-(\gamma+\eta)D_t}\). The expected number of failed net starts is \(o(M)\).

Mark dense mesh starts by \(C_0 N[y,x]>\eta m(1+x-y)\) for some \(0\le y\le x\), using the one-sided disjoint-interval argument of expected_profile. There are \(O_\eta(M/m)\) such starts. At an unmarked successful start unroll (3) only until the first crossing of \(\ell_t\), or through the checkpoint if no crossing occurs. The final truncated state still exceeds or equals the success threshold. In every application of (3) up to and including the crossing, \(\alpha S\le\alpha\ell_t=D_t-m\).

The initial additive branch is at most \(\eta m(1+x)\le\eta(m+\ell_t)\), too small for the success threshold. To see this uniformly, \(\ell_t/D_t=\phi_\alpha(x)\ge\phi_\alpha(4(A+3))\to4(A+3)\) at the left boundary, while \(\gamma\le2A\). For a branch starting at s, put \(\Delta=\ell_t-\ell_u\). Its accumulated additive constants are at most \(\eta m(1+x-s)\le\eta(D_t+\Delta)\), and \(2\log(1+\Delta)\le\eta(D_t+\Delta)\) for all large m. Consequently some event must satisfy
\[
                    (1-2\eta)\Delta/D_t+2\bar\beta_i
                                   \le 1+\gamma+6\eta .            \tag{4}
\]
Here the term \(D_t-m\) is essential. It cancels the distinction between m in the success threshold and \(D_t\) in the profile.

By (2), \(\Delta/D_t\le4(A+1)\) entails \(x-s=\Delta/D_t+O_A(\alpha)\), using the inverse \(-\log(1-\alpha v)/\alpha\) at bounded v. Hence (4) implies the same approximate age constraint with additive \(\delta\) for all profiles up to \(2A\), transferring the mesh and net as in expected_profile. The strict slack in \(20(A+3)\eta<\delta\) absorbs the uniform \(O_A(\alpha)\) error. Insert all labels at discarded starts, periodize the remaining interval, compress by \(1/(1+\delta)\) using the profile cone, and guard \(\gamma>A\) by a sparse all-label grid. The corrections cost \(o(M)+O_K(M/A)\) in expectation. Since \(x(T)\sim M\), this proves necessity.

## A restart lemma with moment orders near one

Use the cap-independent policy of [MOMENTS](MOMENTS.md) with supplied \(T,r_T\). At every fixed cap q it has uniform bound \((K-1+o_q(1))M\). After an alarm of probability P, restart it with fresh randomness and the original nominal horizon T. Its unconditional suffix cost is at most
\[
                           ((K-1)P+o(1))M.                       \tag{5}
\]

For fixed \(\epsilon>0\), put \(b'=\max(P,\epsilon)\). Mix the actual conditional suffix on the alarm event, padded by deterministic true means to T virtual slots, with probability \(P/b'\), and deterministic truth otherwise. P zero is trivial. Call the hidden predictable variance maxima \(v_j^*\) in this experiment, including the actual starting history and the hidden branch in the conditioning. We have \(\|\sum v_j^*\|_{r_T}\le Q/(b')^{1/r_T}\). All component conditional means agree. Forgetting the hidden information leaves a valid law for the fresh policy with virtual public filtration \(\mathcal G_j\) and maximum variances at most \(\mathbb E[v_j^*\mid\mathcal G_{j-1}]\).

For \(r=r_T>1\),
\[
 \left\|\sum_j\mathbb E[v_j^*\mid\mathcal G_{j-1}]\right\|_r
             \le r\left\|\sum_j v_j^*\right\|_r.                  \tag{6}
\]
Indeed test against any nonnegative terminal Z of dual norm one in \(s=r/(r-1)\). After conditioning, bound the sum by the expectation of \((\max_j\mathbb E[Z\mid\mathcal G_j])\sum_j v_j^*\). The maximum has s-norm at most \(s/(s-1)=r\). For completeness, the first crossing of level u gives \(u\Pr(Z^*>u)\le\mathbb E[Z{\bf1}_{Z^*>u}]\) for this maximum \(Z^*\). Integrating against \(s u^{s-2}\) and applying Hölder proves the stated norm bound. For \(r=1\) the tower property suffices. Thus for all large horizons the virtual cap is at most \(2Q/\epsilon\). Its regret dominates actual unconditional suffix cost divided by \(b'\). Apply the sharp guarantee at that fixed cap, then let \(\epsilon\downarrow0\), proving (5). In particular forgetting the history for \(r>1\) requires accounting for the changing conditional projections.

## Upper bound

Take a fixed near-optimal endpoint list compressed by \(1-\epsilon\), then add all labels once per sufficiently large common period P, exactly as in expected_profile. This yields the absolute margin \(\epsilon\) in the age constraint at arbitrarily small price increase. Here \(0<\epsilon<1/2\). Use dyadic \(N\in[m^6,2m^6)\), \(n_0\in[\exp(m^2),2\exp(m^2))\) and top-test threshold \(D_*=\log N\). Play target top labels before N. Through dyadic epochs \([k,2k)\) with \(N\le k<n_0\) probe every outsider once. From \(n_0\) use the fixed list on clock x, moving the latest earlier event of each label to \(x(n_0)\) and dropping older events. An event s has nominal ordinate \(x^{-1}(s)\) and is assigned to its containing dyadic epoch. Multiplicity per epoch is bounded for each list since \(dx/d\ell\le1/m\).

For each event in epoch k use a disjoint nearly equal subinterval of length b, with fresh first-success hazard \(6m/b\). Conflict means no success or a reading differing from the target coordinate by more than \(m/\sqrt k\). Cycle through Z otherwise. For each top label require \(|\sum(Y-b_{\rm top})|\le D_*\) and \(\sum(Y-b_{\rm top})^2\le D_*\) within the epoch, writing \(b_{\rm top}\) for the target top value. Test only at complete epoch ends. Restart on the first alarm as in (5).

There are \(O(m^2)=o(M)\) early probes and the subsequent target price is at most the list rate times \(x(T)\) plus a fixed constant. Under the target, the alarm probability is
\[
      O_{\rm list}(M e^{-6m}+Q/m+Q/D_*+Q/D_*^2)=o(1)
\]
by the same quadratic and martingale estimates as in expected_profile, since the first moment cap follows from the supplied one. Use (5) at all truths. Bound (9) there gives \(p_n\le\min(1,e^{C D_*-c'nH})\) for the probability \(p_n\) of monitoring at the start of epoch n after the first. This pays for the H charge at cost \(O(1+D_*)\) after startup and gives \(p_n\le n^{-4}\) when \(H>C_1\log n/n\) for \(C_1\) large.

### Effective probes

For \(n>n_0,\ H\le C_1\log n/n,\ g>0\) put
\[
               \gamma_n=-\log g/D_n,\quad \beta_{i,n}=-\log h_i/D_n .
\]
For all large T, there is a completed earlier event \(j=(s,i)\) with
\[
 x(n)-s+2\beta_{i,n}
           \le 1+(1-\alpha)\gamma_n-\epsilon/4,\qquad
 x(n)-s,\ \beta_{i,n}\le P+2 .                                  \tag{7}
\]
For \(\gamma_n>P\) use the grid of a winning outsider, since \(\alpha P\to0\) and its exponent is \(O(1/m)\). Otherwise \(D_n/\ell_n\le 1/m+\alpha\to0\). The power approximation (4) of expected_profile moves \(\nu\) to a mean matching the top at a distance smaller than every inverse power of \(\exp(D_n)\). The improvement is at least \(\exp(-P D_n)\). Thus every subsequential limit of exponent tuples in this regime is an endpoint profile. At the same phases the list inequality with margin \(\epsilon\) passes to actual exponents with margin \(\epsilon/2\) by the same finite-label argument as there. Absorb \(\alpha P\) to obtain (7).

If this event occurs in epoch k, set \(\Delta=\ell_n-\ell_k\). Equation (2) and the assignment to a dyadic epoch give
\[
                \Delta\le D_n(x(n)-s)+\log2 .
\]
In particular \(\ell_k=\ell_n-O_P(D_n)\) and \(h_i\ge e^{-(P+2)D_n}>2m/\sqrt k\) for large T.

### Summation with the entry probability

Let \(W=\sum_{N\le n\le T}ngp_n\) over dyadic epochs, taking \(p_N=1\). For each probe interval j let \(q_j=\|\sum_{u\in j} v_u\|_{r_T}\) under the actual law. The disjoint intervals give \(\sum_j q_j^{r_T}\le Q^{r_T}\). For a probe in epoch k with \(h_i>2m/\sqrt k\), performing it and passing requires a squared error at least \(h_i^2/4\). Charging the fresh hazard on monitored histories and applying Hölder gives probability at most
\[
                \frac{C_{\rm list}m q_j}{k h_i^2}p_k^\alpha,       \tag{8}
\]
using the factor one at \(\alpha=0\). This estimate does not impose any conditional cap at entry.

The startup term in W is at most N. Through \(n_0\), the previous epoch's winning outsider probe bounds each subsequent \(ngp_n\) by \(O_{\rm list}(mQ)\) since \(h_i\ge w_{\min}\). These contributions are \(O_{\rm list,Q}(m^3)\). Later large-H terms cost \(O(1)\). For the rest assign each n to an earlier event satisfying (7). It suffices to consider \(g>0\). Use \(p_k\le W/(kg)\) in (8). The factor multiplying \(C_{\rm list}m q_j W^\alpha\) in the bound for \(ngp_n\) is
\[
 \begin{aligned}
 \frac{ng}{k h_i^2}(kg)^{-\alpha}
  &=\exp\{\Delta-\alpha\ell_k-(1-\alpha)\gamma_n D_n+2\beta_{i,n}D_n\}\\
  &\le C\exp\{m-(\epsilon/4)D_n+\alpha\Delta\}
   \le C M^{1-\epsilon/8}.
 \end{aligned}                                                    \tag{9}
\]
The first inequality uses \(\alpha\ell_k=D_n-m-\alpha\Delta\) and (7). The last uses \(\Delta\le(P+2)D_n+\log2,\ \alpha\to0,\ D_n\ge m\).

For all n assigned to j, their sum is at most twice the largest n. Use (9) only at that largest assigned n, keeping the common probe bound (8). There are \(O_{\rm list}(M)\) probes, so \(\sum_j q_j\le O_{\rm list}(M^\alpha)Q\). Thus
\[
 W\le O_{\rm list,Q}(N+m^3+1)
           +C_{\rm list,Q}m M^{1-\epsilon/8+\alpha} W^\alpha .
\]
If W exceeds twice the first term, divide by \(W^\alpha\). Since \(\alpha\to0\) and \(\log m=o(m)\), this gives \(W=o(M)\) in either case. Every top play costs at most \(g+2H\). Together with (5), counting, and the usual slow diagonal over lists and margins, this proves (1).

## Direct comparison of the deterministic prices

There is also a quantitative link between the two scheduling problems, independent of the statistical arguments. For fixed \(r>1\) near one and \(\alpha=1-1/r\), let \(R_{\mu,r}\) be the ordered recursive price of [react_profile](REACTIVE_PROFILE.md), and \(W_0=\sum_{i\in J}w_i\). Then
\[
                \alpha R_{\mu,r}=R_{\mu,1}+O_{\mathcal M,\mu}(\sqrt\alpha).
                                                                    \tag{10}
\]
Equivalently \(\log(2-1/r)R_{\mu,r}\) has the same limit and error. Write \(\lambda\le1\) for a positive power in (4) of expected_profile. Choose \(P=\alpha^{-1/2}\) and take \(\alpha\) sufficiently small below.

**From fixed r to the endpoint.** For any endpoint profile \((\gamma,\beta)\) with \(\gamma\le P\), the fixed-r profiles include
\[
                  a=\alpha r\gamma,\qquad
                  \beta'_i=\min(1,\alpha r\beta_i).
\]
Indeed use a realizing sequence L of exact-top alternatives with new scale \(t=L^{1/(\alpha r)}\). In the fixed-r ordered load every earlier state is at most r. For load at least \(1-a\) at x, some earlier event has
\[
              e^{s-x}-2\beta'_i\ge 1-a-\alpha r>0 .
\]
This follows by inspecting the most recent improving branch or taking a finite truncation limit, since only boundedly recent events can satisfy a positive threshold. Clipping cannot bind. Put \(v=r(1+\gamma-2\beta_i)\), so \(0\le v\le r(P+1)\). Then \(x-s\le-\log(1-\alpha v)\le\alpha v/[1-\alpha r(P+1)]\). Scaling coordinates by \([1-\alpha r(P+1)]/(\alpha r)\) gives exactly the endpoint coverage for these profiles. Add an all-label grid of spacing at most P at arbitrarily close to rate \(W_0/P\), by repeating the period many times. This guards all larger \(\gamma\). Consequently
\[
       [1-\alpha(P+2)](R_{\mu,1}-W_0/P)\le \alpha R_{\mu,r}.         \tag{11}
\]

**From the endpoint to fixed r.** Add such a grid of spacing at most P to a near-optimal endpoint list, then scale all coordinates by \(\alpha c\), where \(c=1-\alpha(2P+1)>0\). For a fixed-r profile \((a,\beta')\) with \(a\ge\alpha P\), a previous grid event of a zero-exponent label contributes at least \(e^{-\alpha cP}\ge1-a\).

If \(a<\alpha P\), use a realizing sequence t. The top shift is at most \(t^{-1+o(1)}\). Move the means to the exact-top slice by (4) of expected_profile, perturbing by at most \(t^{-\lambda+o(1)}\). Since \(a<\lambda\), the improvement exponent is unchanged. On a subsequence let \(\tilde\beta_i\) be the resulting **unclipped** outsider exponents on scale t. When either \(\tilde\beta_i\) or \(\beta'_i\) is below \(\lambda\), the two agree. On the endpoint scale \(L=t^{\alpha c}\) this gives the profile \((a/(\alpha c),\tilde\beta/(\alpha c))\). Endpoint coverage at the corresponding checkpoint supplies an event with scaled coordinates satisfying
\[
                    x-s+2\tilde\beta_i\le \alpha c+a .
\]
Here \(\tilde\beta_i\le\alpha(P+1)/2<\lambda\), so \(\beta'_i=\tilde\beta_i\). Its fixed-r input \(e^{s-x}-2\beta'_i\) is at least \(1-\alpha c-a\). Strictly before that event a grid occurrence of a zero-exponent label has age at x at most \(x-s+\alpha cP\le\alpha(2P+1)\). Its input supplies previous state at least c. The next update therefore has load at least \(\alpha c+1-\alpha c-a=1-a\), and intervening or later events cannot reduce the state. This proves
\[
                   \alpha R_{\mu,r}\le (R_{\mu,1}+W_0/P)/c .       \tag{12}
\]
Combining (11) and (12) proves (10). The final comparison uses \(\log(1+\alpha)/\alpha=1+O(\alpha)\).
