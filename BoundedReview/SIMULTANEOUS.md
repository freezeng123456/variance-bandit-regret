# One policy for every fixed target on a structured cloud

## Working brief

**Question.** Can a single learner attain the [local information price](PROFILE.md) at every mean, including the cases where an alternative can just tie? Can it simultaneously attain the [sharp minimax constant](STRUCTURED.md)?

**Assumptions.** A known compact semialgebraic class inside the open cube, fixed number of sites, independent time vectors with common means and a fixed supplied positive total variance cap. A fixed positive definite Matérn kernel ball about a constant, scaled inside the cube, qualifies.

**Evidence.** Polynomial inequalities split the targets into finitely many cases. A schedule can be certified on a compact part of each case. The learner can test continued agreement with any one member without selecting which member in advance.

**Obstacle.** Under a wrong initial classification, surviving observations could agree with a different member at every check. A late failure could trigger a second full exploration cost.

**Decisive test.** Use one joint feasibility test for all previous inspections. Bound false passes by one product of the observed squared errors. Charge a restart only for the remaining part of the exploration schedule.

## Statement

Take the setting and notation of [the profile theorem](PROFILE.md), \(d=\log\log T\). Let \(C_*=\sup_{\mu\in\mathcal M}R(\Delta(\mu),\mathcal E(\mu))\) use the **weak** alternatives of [the global theorem](STRUCTURED.md). The proposed improvement is one policy sequence, given no preferred target, satisfying both
\[
 \begin{aligned}
 \limsup_{T\to\infty}\ \sup_{\mu,\ {\rm laws\ at}\ \mu}
              \mathbb E R_T/d &\le C_* ,\\
 \text{for every fixed }\mu\in\mathcal M,\quad
 \limsup_{T\to\infty}\ \sup_{{\rm laws\ at}\ \mu}
              \mathbb E R_T/d &\le R_\mu .
 \end{aligned}                                                     \tag{1}
\]
Here \(R_\mu\) is the price of the truncated loads in (2) of the profile theorem. Its converse applies even to policies designed for one target. Thus the second line is exact. The first is also exact for convex classes containing a constant vector in their relative interior. No such condition is needed for the upper bounds. If \(C_*=0\), an upper coefficient of zero means \(o(d)\).

The result is pointwise in the second line. It makes no uniform convergence claim for the difference from \(R_\mu\) along moving targets.

## 1. Finite families of targets

Here is the portion of the [stratification argument](STRATA.md) needed below. Split the target set by its exact top set Z. In the variables of [the local theorem](PROFILE.md), with target A now variable, form a feasibility test for a rival \(\nu\in\mathcal M\) with
\[
 H\le t^{-1+\epsilon},\quad
 t^{-a-\epsilon}\le g\le t^{-a+\epsilon},\quad
 t^{-\beta_i-\epsilon}\le\max(h_i,t^{-1})\le t^{-\beta_i+\epsilon}.
\]
First treat all monomial quantities in t as positive parameters. Eliminating \(\nu\) by [real quantifier elimination](https://hankyang.seas.harvard.edu/Semidefinite/SOS.html) gives finitely many polynomial tests. Upon substitution each sign tested is that of a sum of terms \(c_j(A)t^{L_j(a,\beta,\epsilon)}\) with affine \(L_j\). Partition A further by signs of every subset sum of coefficients in each such expression. This is a finite semialgebraic partition. For fixed exponents and fixed \(\epsilon>0\), group equal powers and take the sign of the highest nonzero group. The answer eventually holds or eventually fails identically on each cell. This assertion is pointwise in A and uniform on compact subsets of the cell, since every nonzero coefficient sum has magnitude bounded below there.

The profiles on one cell are identical. Indeed a realizing subsequence makes the test eventually feasible for every fixed \(\epsilon>0\) by the sign argument. The converse follows by a diagonal choice. Also, for targets in a fixed compact subset of a cell, any limit of actual exponents along \(t\to\infty\), with \(H\le C(\log t)^2/t\) and \(0<g,\ -\log g/\log t\le1\), belongs to this common profile set. For any fixed positive tolerance use the test at the limiting exponents. A failure of eventual feasibility would be uniform over that subset. This proves the required uniformity without a modulus.

Take integer levels \(j\to\infty\). In each cell restrict every nonzero defining sign polynomial to have magnitude at least \(1/j\). Include all pairwise coordinate differences in the sign partition. This gives finitely many compact pieces at level j. Distinct pieces are disjoint and have positive separation if nonempty. For each fixed target, its own piece contains it for all sufficiently large levels. The all-top cell needs no off-top tests.

## 2. A finite choice of periodic lists

At a fixed level, for each nonempty piece P with common profile set, take a finite menu of periodic schedules satisfying
\[
     B_\beta(x)\ge1-a+\rho_j
\]
including left limits, for all its profiles, with a positive margin common to the level. Also include a sparse uniform grid on each off-top label giving load at least \(\rho_j\) whenever that label has zero exponent. Choose the menu so the cheapest list at **any** weights \(w\in[0,1]^J\) is within \(\epsilon_j\downarrow0\) of the corresponding profile infimum. The all-top case uses an empty schedule.

One existence proof takes a uniform weight grid rounded upward. For a fixed family the price is an infimum of linear functions of the weights. At zero weights it is still upper semicontinuous. For lower semicontinuity along weights tending to w, the approximating weights dominate \((1-o(1))w\) coordinatewise, since there are finitely many positive coordinates of w. Thus the price is continuous on the closed cube and uniformly so. For each upward grid point take a near-minimizer, adding the sparse uniform grid as in the local proof. Finiteness gives common margin and bounds. A finite computation is given in [the schedule construction](STRATA.md).

Let \(M_j\) bound counts in any unit clock interval, the needed initial loads and any one epoch for the entire finite menu, increasing it if necessary. In particular a list of price r at some weights costs at most r times an interval's length plus \(O_j(1)\) on that interval, including the rounding of previous loads into its start. In what follows all limits are first taken at fixed level.

## 3. Selecting and testing a whole piece

Take the first power of two \(N\ge\sqrt d\). In \([1,N)\) sample each arm once uniformly in a separate nearly equal subinterval. The other slots can be arbitrary. The sup-norm error of the resulting vector p exceeds \(r_N=N^{-1/4}\) with probability at most \(O_{K,Q}(N^{-1/2})\). Select the nearest nonempty piece P and a closest point \(\widehat A\) to p in that piece, breaking ties measurably. Require distance at most \(r_N\). If the requirement fails or all pieces are empty, start the global policy afresh. Compact semialgebraic optimization with a lexicographic tie rule suffices. Otherwise select the cheapest menu list at the gaps of \(\widehat A\). Its price is at most \(C_*+\epsilon_j\). No other observations from the pilot are needed.

Play the selected schedule from N using the [profile policy](PROFILE.md) on dyadic epochs \([n,2n)\). Round past impulses up at N. Schedule every off-top probe independently uniformly in its own subinterval. On other slots cycle through Z. At the end of each **completed** epoch test for existence of **one common** \(A\in P\) meeting

* for every off-top probe at time u from every completed epoch starting at \(m\le n\), \(|Y_{u i}-A_i|\le (\log m)/\sqrt m\),
* for each \(i\in Z\), its current full-epoch average is within \(D/n\) of \(b(A)=\max_i A_i\), where \(D=d^{1/4}\), and its current median of group averages is within \((\log n)^2/n\) of \(b(A)\).

The median uses the odd group count of the profile policy. This is a feasibility test on P with coordinate intervals. The top checks need only the current epoch. Do not independently refit A for each past probe. The first failure triggers the [conditional restart policy](RESUME.md), supplying any member of Z to cover its initial window of at most a fixed multiple of the alarm time. Use new private randomness and condition only on data actually observed. The last incomplete epoch simply executes its planned prefix.

If \(\mu\in P\), then on the simultaneous good measurement event in the local proof the true \(\mu\) witnesses every check. That proof's false-alarm estimate is uniform for a fixed finite menu. No union over members of P occurs.

## 4. False passes under arbitrary truths

It remains to bound exploration under a misclassified truth \(\nu\). Condition on the pilot and first expose a hypothetical full monitoring schedule independent of all future observations, ignoring alarms. For the selected Z let
\[
       \Gamma=\max_i \nu_i-\min_{i\in Z}\nu_i .
\]
This is a fixed number, independent of which target survives the diagnostics. We show that the total expected cost on ordinary Z slots before a switch, including its initial window, is \(o_j(d)\) uniformly. The first epoch and its possible window cost \(O(N)\). For every later reached epoch \([n,2n)\) it suffices to charge \(C n\Gamma\), including a possible window at its end. It must have passed the preceding epoch.

The sum over \(n\Gamma\le 32D\) is \(O(D)\). Otherwise exclude two events for the preceding epoch. Some Z sample average deviates from its true mean by more than \(\Gamma/16\), or some Z median differs from its true mean by more than the prescribed median tolerance. Their probabilities are \(O_K(Q/(n\Gamma)^2)\) and \(O_K(n^{-4})\), by the local proof conditional on the potential slots. Multiplying by \(n\Gamma\) and summing dyadically costs \(O_{K,Q}(1+1/D)\).

On the remaining event, any surviving A has
\[
 H(A,\nu)\le\Gamma/8,\qquad H(A,\nu)\le C(\log n)^2/n,\qquad
                    7\Gamma/8\le g(A,\nu)\le9\Gamma/8 .
\]
Indeed the first bound uses \(2D/n\le\Gamma/16\). A top-set label cannot be truly optimal with a within-set spread at most \(\Gamma/4\) when \(\Gamma>0\). Thus a true winner lies outside Z. If Z is the whole set, no such surviving A is possible.

For every remaining A let \(a_A=-\log g(A,\nu)/\log n\) and \(\beta_A\) its actual clipped exponents. Here \(0\le a_A\le1\). By the uniform compact-piece argument in §1 and the uniform continuity of the periodic left loads in [the profile proof](PROFILE.md), at \(x=\log\log n\) the earlier events satisfy
\[
       \sum_{\ell:s_\ell<x}
              (e^{s_\ell}-2\beta_{A,i_\ell}\log n)_+
          \ \ge\ (1-a_A+\rho_j/2)\log n.                           \tag{2}
\]
The sum uses the actual nominal events from N including the rounded initial loads. These dominate all older events. The uniformity claim follows by contradiction along convergent actual exponents and a fixed menu list. All nominal events strictly before x are probes completed before n.

**Why a continuum of targets does not cost a polynomial factor.** For each preceding probe \(\ell\) in epoch m define the nonnegative observed quantity
\[
 U_\ell=\left[\log\!\left(\frac{m\,|Y_{\ell}-\nu_{i_\ell}|^2}{C_j}\right)\right]_+,
 \qquad [\log0]_+=0 .
\]
Choose \(C_j\ge1\) large enough that the independent potential probe quantities have \(\Pr(U_\ell\ge z)\le e^{-z}\) for \(z>0\), by averaging Chebyshev over the separate subintervals. This bound is unconditional on the top statistics. A surviving A forces, deterministically,
\[
 U_\ell\ge(e^{s_\ell}-2\beta_{A,i_\ell}\log n)_+
                            -O_j(1+\log\log n).
\]
For a displacement larger than twice the probe tolerance the observation differs from its true mean by at least half that displacement. For a smaller displacement the right hand positive part is \(O(1+\log\log n)\). If the exponent was clipped at one the positive part is zero.

Thus **existence** of any such A entails
\[
 \sum U_\ell\ \ge\ \log(n\Gamma)+(\rho_j/2)\log n
                               -O_j((1+\log\log n)^2).
\]
This sum has just \(O_j(1+\log\log n)\) terms. For \(\lambda=1-1/\log n\), each exponential moment is at most \(1/(1-\lambda)=\log n\) by the tail bound. Markov's inequality and independence give a false-pass contribution after multiplication by \(n\Gamma\) of at most \(n^{-\rho_j/4}\) for sufficiently large n. Sum over dyadic n. This controls all choices of the surviving witness simultaneously, without using independence after selecting the witness. It also pays for the restart window even when the failure time depends on the observations.


## 5. Accounting for probe prices and late changes

Let \(\sigma\) be the last monitored calendar time, T in the absence of a trigger. This paragraph treats histories on which the distance requirement passed. Write \(x(\sigma)=\log\log(\sigma\vee3)\). On the good pilot event, \(\|\widehat A-\nu\|_\infty\le2r_N\) even when the selected piece does not contain the truth. Hence true gap prices differ from the selected prices by at most \(4r_N\). On every realized prefix,
\[
       G_{\rm probes}
       \le (C_*+\epsilon_j+O_j(r_N))x(\sigma)+O_j(1).
\]
Indeed the rate of the selected list at \(\widehat A\) is at most \(R_{\widehat A}+\epsilon_j\le C_*+\epsilon_j\), by the weak-alternative comparison. The count in a prefix is \(O_j(1+x(\sigma))\), including a possible final partial epoch. On bad pilots the trivial count bound times their probability costs \(o_j(d)\). This price control needs no inference about the target selected in a subsequent test.

The [conditional restart bound](RESUME.md) at the actual stopping time gives suffix cost at most \(C_*[d-x(\sigma)]+o(d)\) in conditional expectation, excluding the initial window on Z already paid in §4. Thus the total expected cost, also counting \(O(N)\) for the pilot, is at most
\[
                          (C_*+\epsilon_j)d+o_j(d).                 \tag{3}
\]
If the initial distance test fails, the global policy on the suffix has cost at most \(C_*d+o(d)\) directly. These estimates are uniform over the class. They do not assume that the alarm probability is small away from a fixed target.

Now suppose \(\nu\) belongs to a level-j piece. On a good pilot, for sufficiently large T the separation of pieces forces the correct piece and the correct top set. The menu includes a list of price at most \(R_\nu+\epsilon_j\) at the true gaps. Its price at \(\widehat A\) differs by \(O_j(r_N)\). Minimization at \(\widehat A\) and a second price comparison therefore give true rate at most \(R_\nu+\epsilon_j+O_j(r_N)\). The ordinary slots are optimal, and the switch probability is \(o_j(1)\) by §3. Consequently the expected cost is at most
\[
                           (R_\nu+\epsilon_j)d+o_j(d)               \tag{4}
\]
**uniformly over the union of level-j pieces**. The same proof includes ties and the all-top piece. Bad pilots are controlled by the uniform conditional monitoring and suffix estimates above.

Finally choose increasing horizon cutoffs \(T_j\) so that all remainders in (3) and (4), divided by d, are bounded by \(1/j\) beyond \(T_j\), including the separation and calendar size conditions. Apply the largest admitted level at each T. Every fixed target belongs to the selected compact pieces eventually, because its finitely many nonzero polynomial values are fixed. Hence (1) follows. See the [independent audit](SIMULTANEOUS_AUDIT.md) for a simpler moment bound and a sharp neighborhood guarantee, and the [alternative product policy](PRODUCT.md) for a direct test without classifying the target. This is an existence proof. The menu generation and selection of large cutoffs can be expensive.

## 6. Consequences and limits

For the [simplex Matérn construction](KERNEL.md) away from geometric thresholds, the strict and weak families agree, so the same learner attains each of the cyclic inspection rates without being told the pattern. At a threshold where a proxy must move for a strict crossing, the [three-site example](PROXY.md) instead needs both direct measurements and a recent proxy measurement. The new policy attains its leading rate without knowing the target. The [bounded remainder for the designated target](PROXY_AUDIT.md) is a separate, stronger precision statement about that example. No bounded remainder follows from (1).

A numerical implementation that drops the shared feasibility test, fixes a small menu, or uses a reduced global fallback would require a new performance check. No finite-horizon ranking against MOSS follows here.

