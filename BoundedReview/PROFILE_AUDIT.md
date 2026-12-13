# Independent audit of the pointwise profile coefficient

## Working brief

**Question.** Does the coefficient in [PROFILE.md](PROFILE.md) survive a simultaneous test over alternative means, scales and near ties?

**Assumptions.** Fixed finite arms, independent time vectors in the cube, fixed means, known horizon and positive finite total variance cap. The target is preselected. I take the cited uniform fallback and semialgebraic projection theorem as given.

**Verdict.** I found no failing step under the stated assumptions. The evidence loss from moving a profile to the net can be large at one checkpoint. Its sum over checkpoints is small enough. The dyadic upper bound handles changes in which outsider wins and target ties.

**Obstacle.** A limiting exponent tuple describes behavior along a subsequence. It does not by itself imply that the corresponding alternative exists at every large scale.

**Decisive test.** I removed semialgebraicity while keeping compactness, convexity, full dimension and interior reward coordinates. A two-arm class has the same profiles as a parabolic boundary but a sharp pointwise cost of \(w\sqrt{\log\log T}\) instead of \(w\log\log T/\log 3\). The proof below isolates the precise failure of the extension.

## Audit of the stated theorem

I use the notation of PROFILE, including \(d=\log\log T\). The arguments below apply to the supremum over all admissible laws at each horizon. Constants may depend on the target, the variance cap and a fixed policy stage.

### Lower bound

* **Scale substitution.** For one net point with \(a+\eta<1\), set \(t=u^{1-\eta/4}\) along its realizing sequence. Then \(a/(1-\eta/4)<a+\eta\), so a rational exponent strictly between those bounds works in the lower bound for \(g\). For each \(\beta_i>\eta\) choose a rational exponent strictly between \(\beta_i-\eta\) and \(\beta_i\) for the upper bound on \(h_i\). This works also at the clipped value one, including identically zero changes. The remaining \(h_i\le1\) are automatic. Also \(H\le1/t\) eventually. Projection gives a final interval for each point. Take the largest endpoint for the **fixed finite net**. No uniform semialgebraic selection over all profiles is needed.
* **Prefix law.** For a top shift at most \(1/t\), the negative log copy cost is at most \((1/m+1/c_Q)/t\) per pull. The maximum variance per time is bounded by the sum of the top and outsider allocations, hence the cap can be met. The adjusted observation stays in the cube for either sign of the shift. On a copied history the actual observation decisions match the deterministic target decisions conditional on the private tape. Only observed coordinates need to match. All top labels lose at least \(g-H\), even if the top set is large.
* **Simultaneous lower tests.** On paths costing at most \(Cd\), the off-top count is \(O(d)\), so \(N_Z(t)\ge t/2\) at every checkpoint. For the net point's law the failure probability on these paths is \(O(d\,t^{-\eta})\). Union over the net and \(O_h(d)\) points is valid on the common deterministic-target tape. The total normalized remainder from (4) is \(O(d(1+d)e^{-\sqrt d})\). Replacing \(\log t\) by \(e^{x_j}\) gives a vanishing additional error. Mapping pull one to the time of pull two only increases its load.
* **Large clusters.** For each event the sum over later mesh points of \(\min(e^{s-x_j},4\eta)\) is \(O_h(\eta(1+\log(1/\eta)))\). This controls the number of intervals lost by moving the net, even when individual loads have no uniform bound. For the derivative bound, a unit bin containing a start with load \(>B\) contributes at least \(B/e\) at its right endpoint. Extend the finite list by no new events after \(d\) when making this count. The sum of loads at integer endpoints is \(O(d)\). Grouping by unit bins before taking \(h\) small is important.
* **Seams.** Use each mesh interval for coverage immediately after its left endpoint through the left limit of its right endpoint. A pulse at a bad start can rely on the preceding interval for its own left limit. Three impulses per label suffice for length one since \(3/e>1\) and some label has zero exponent. Every profile has such a label by a subsequence with fixed winning outsider and its fixed positive target gap. Compress all events strictly before the left boundary, including repair pulses, by the stated ceiling inequality. Keep events at that boundary and discard the right endpoint. The preceding copy supplies the first left limit. The order of limits in PROFILE removes both exceptional costs.

### Upper bound

* **Uniform margin.** Add every label once per common period \(P\) large enough for the desired extra cost. Use \(\rho=e^{-P}\). The minimum recent grid contribution of a zero-exponent label is at least \(\rho\), including just before a jump. Summing \(\min(2r,e^{s-x})\) gives the stated modulus uniformly in the phase. A violating sequence with \(a_n\le1\) therefore has a convergent exponent subsequence contradicting the margin at those same phases. For \(a_n>1\), a maximizing outsider has \(\beta_j(n)\le \log(1/\min_{i\in J}w_i)/\log n\). The grid alone eventually supplies \(\rho/2\). This also covers an empty profile set. When \(g=0\), the top charge is bounded by \(2H\) alone.
* **Inspection times.** For entry into \(n>N\), earlier completed epochs contain every event strictly before \(\log\log n\), with older events rounded at \(N\). A nominal event at exactly \(n\) is excluded, as required by the left limit. Simultaneous events get distinct subintervals. The fixed periodic list has bounded multiplicity per unit interval, and its untruncated past load is uniformly bounded. Thus the rounded first epoch fits for large \(N\). Charge any incomplete last epoch up through \(\log\log(2T)\), which changes the count bound by a list-dependent constant.
* **Independence.** Generate potential slots in advance. Distinct probe outcomes are independent unconditionally because the subintervals are disjoint, the random slots independent and the time vectors independent. The averaged Chebyshev bound for probes would generally fail conditional on a particular slot. Top tests instead condition on the entire slot plan. Their groups are independent under that conditioning. A group failure probability below \(1/16\) gives a median failure probability at most \(2^{-r}\) for \(r\ge10\log n\) groups. Taking \(C'=4\) suffices for the preceding median check at \(n/2\). The full average check uses the separate threshold \(D\), keeping its dyadic \(H\) charge \(O(D+Q/D)\).
* **Survival.** A clipped \(\beta_i=1\) has zero claimed contribution. An earlier epoch \(m'\) with \(h_i\le2\log(m')/\sqrt{m'}\) contributes at most \(O(1+\log\log n)\) to the proposed positive part. Larger shifts use the averaged pass bound directly. After rounding the past, there are \(O(1+\log\log n)\) retained terms. The resulting squared-logarithm error is \(o(\log n)\), uniformly for fixed lists. Thus the remaining \(g\) charge is bounded by a dyadic tail of \(n^{-\rho/4}\). False-alarm probabilities sum to \(o(1)\) by the disjoint variance allocations and the median tail. Restart on a fresh independent suffix preserves the uniform bound.
* **Diagonal sequence.** With fixed target gaps, the total event density is at most \((R_\mu+2\epsilon)/\min_i w_i\) over outsider labels. Only endpoint constants and the horizon required to exploit the margin can grow arbitrarily across stages. Choosing each stage threshold after the fixed-list uniform bounds have converged suffices. When there are no outsiders, every action has zero target gap and the fallback alone works.

## A sharp failure for a compact convex class

Set \(b=1/2,\ w=1/4\) and parameterize means by \((b+H,b+q)\). The target is \((H,q)=(0,-w)\). Put
\[
 L_k=e^{k^2},\qquad g_k=e^{-L_k},\qquad k=1,2,\ldots .
\]
Take the rectangle \(-w\le q\le g_1,\ 0\le H\le g_1^2\) intersected with all halfspaces
\[
 H\ge (g_k+g_{k+1})q-g_k g_{k+1}.
\]
This class is compact, convex, full-dimensional and separated from the reward boundaries. On \(g_{k+1}\le q\le g_k\) the indicated chord is feasible by interpolation between its endpoints. Every vertex \((g_j^2,g_j)\) satisfies every inequality since \((g_j-g_k)(g_j-g_{k+1})\ge0\). In particular
\[
                    H\ge g_k q\ge q^2 .
\]
The positive slice \(H=q^2\) consists exactly of the vertices, which rules out semialgebraicity.

For \(q>0\), the outsider shift is at least \(w\). Hence all profiles have \(\beta=0\) and \(a\ge1/2\). For each \(1/2\le a\le1\), taking \(q=g_k,\ H=g_k^2,\ t=g_k^{-1/a}\) realizes that exponent. These profiles agree exactly with those of the semialgebraic rectangle cut by \(H\ge(q_+)^2\). Their price is \(w/\log 3\). Indeed a single label must keep load at least \(1/2\). The logarithm of load decreases at unit speed and each impulse raises it by at most \(\log3\). Spacing \(\log3\) attains equality.

For the countably constrained class the sharp target normalization is instead
\[
 \liminf_T\frac{\mathbb E_{\mu,\mathrm{det}}R_T}{\sqrt d}\ge w
 \quad\text{for every admitted sequence},\qquad
 \limsup_T\frac{\sup_{\mathrm{laws\ at\ }\mu}\mathbb E R_T}{\sqrt d}\le w
 \quad\text{for one admitted sequence}.
\]

### Lower bound

Use checkpoints \(t_k=\lfloor g_k^{-2}\rfloor\) for \(\lceil\log d\rceil\le k\le\lfloor\sqrt{d-\log2}\rfloor\). These times are at most \(T\). At vertex \(k\), the top shift is at most \(1/t_k\) and the top gap is at least \(g_k/2\). Use the same prefix coupling as PROFILE. Restrict to null paths with at most \(2\sqrt d\) outsider pulls. If no such pull occurred in \((t_{k-1},t_k]\), the negative log copy cost is bounded by
\[
             O(1)+O\!\left(\sqrt d\, (L_{k-1}+1+d)\right)=o(L_k)
\]
uniformly, since \(L_{k-1}/L_k=e^{1-2k}\). The prefix inequality bounds the null probability of this joint event by \(O(d)\exp(-L_k+o(L_k))\). Summing over \(k\) gives \(o(1)\). Thus with probability \(1-o(1)\) the path either already has more than \(2\sqrt d\) outsider pulls or has one in each of \((1-o(1))\sqrt d\) disjoint intervals.

### Upper bound

Use \(N\) dyadic in \([d^{3/4},2d^{3/4})\) and \(D=d^{1/3}\). Play arm one before \(N\). For each \(k\), round \(\max(N,1/g_k)\) up to a dyadic epoch start \(m_k\). In each distinct such epoch \(m\), probe arm two once at a uniform slot. Use arm one elsewhere. At every completed epoch \(m\), check the arm-one average against \(b\) at threshold \(D/m\), and any probe against \(b-w\) at threshold \(D/\sqrt m\). Restart the uniform policy at the first epoch end with a failed check. Truncate the last epoch as in PROFILE.

At most \(\lfloor\sqrt d\rfloor\) distinct probe epochs start by \(T\). The target probability of any alarm is \(O(Q/D^2)\) by averaged Chebyshev on the probes and conditional Chebyshev on arm one. Expected fallback cost at the target is \(O(d/D^2)=o(\sqrt d)\).

For uniformity, \(q\le0\) makes all arm-one plays free. Otherwise take \(g_{k+1}\le q\le g_k\). Arm-one regret through the epoch \(m_k\) is at most \(2m_k q=O(N+1)\), including if the horizon ends earlier. Since \(D/\sqrt N\to0\), passing the potential probe at \(m_k\) has probability at most \(C/m_k\le Cg_k\). In any later epoch \(n\) with \(nH\ge4D\), passing the preceding arm-one check has conditional probability at most \(C/(nH)^2\) given the slot plan. Its observations are independent of the potential probe reading conditional on the slots, even if both tests were in the same epoch. The joint pass probability is therefore at most \(C g_k/(nH)^2\) after averaging over the slots.

Sum \(nq\) times the survival bounds on the two sides of \(nH=4D\). The resulting charge is at most
\[
                  C\,\frac{qg_k}{H}(D+D^{-1})\le C(D+D^{-1}).
\]
All probes together cost \(O(\sqrt d)\) and the fallback costs \(O(d)\) uniformly. This proves admission and the sharp target coefficient. The mechanism separating the two classes is the frequency of informative scales, even though their limiting profiles are identical.

## Replacement theorem for arbitrary compact classes

The counterexample suggests retaining the dependence on the scale. The following argument uses neither convexity nor semialgebraicity. Keep the compact mean class inside the open cube, \(J\ne\varnothing\), and the other assumptions of PROFILE. For large \(T\) put \(z=8\log d\). Let \(A_T\) be the infimum cost of a finite list of outsider impulses on \([z,d]\). At **each** \(x\in[z,d]\) take \(t=\exp(e^x)\) and all \(\nu\) satisfying \(H\le 1/t,\ g>0\). Use their actual exponents
\[
 a_x=-e^{-x}\log g,\qquad
 \beta_{i,x}=\min(1,-e^{-x}\log h_i).
\]
Require \(B_{\beta_x}(x)\ge 1-a_x\) using only the list events at or before \(x\), with no imposed prior load or left limit. Two impulses per label at \(z\) and one per label every \(\log2\) thereafter give untruncated load at least one. To cover the small positive exponent of a winning label, one can instead start with three impulses and refresh every \(\log(3/2)\). Its untruncated load is at least two, and the total truncation loss is \(O(d e^{-x})=o(1)\). Thus \(A_T=O(d)\).

**Claim.** Every admitted sequence satisfies \(\mathbb E_{\mu,\mathrm{det}}R_T\ge A_T-O(\log d)\). One admitted sequence satisfies \(\sup_{\mathrm{laws\ at\ }\mu}\mathbb E R_T\le A_T+O(\log d)\). No limit of \(A_T/d\) is required.

Two facts are useful. First, for \(y\ge x\) the same truth admissible at \(y\) is admissible at \(x\). Write \(\gamma=e^{x-y}\). Then \(a_y=\gamma a_x\), and the old contribution evaluated at \(y\) is at least \(\gamma B_{\beta_x}(x)\). Each unclipped exponent scales exactly, and a clipped exponent at \(x\) gave zero contribution there. The shortfall relative to \(1-a_y\) grows by at most \(1-\gamma\le y-x\). Second, add every label at \(z,2z,4z,\ldots\) through \(d\). This costs \(O(\log d)\). At any \(x\ge z\) the last such event for a winning outsider contributes at least
\[
                  e^{-x/2}-2\log(1/w_{\min})e^{-x},
 \qquad w_{\min}=\min_{i\in J} w_i.
\]
This works also strictly before \(x\) when \(x>z\).

### Lower bound

Restrict to null paths with total cost at most \(Cd\), where \(Cd\ge A_T\) for all large \(T\). Such paths have \(O(d)\) outsider events. Start the mesh at \(z\) and step from \(x\) by \(\eta_x=e^{-3x/4}\) until reaching or crossing \(d\). At each start take an \(\eta_x\)-net from the actual exponent tuples with \(a_x\le 1-2\eta_x\), using one feasible witness per net point. The total number of tests over all starts is at most \(\exp(O_K(d))\) by gridding the unit cube and the bound \(1/\eta_x\le e^{3d/4}\).

At each witness use the prefix coupling up to \(\lfloor t\rfloor\). We have \(g-H\ge g/2\), and the restricted paths have at least \(t/3\) top plays. The probability there of negative log copy cost below \((1-a_x-\eta_x)\log t\) is \(O(d)\exp(-e^{x/4})\). Since \(e^{z/4}=d^2\), the union failure probability is \(o(d^{-1})\). Using (4) with the actual clipped exponents and no exponent slack, the normalized remainder is \(O(d(1+d)e^{-x})\). Moving from the net costs \(O(d\eta_x)\) and excluded profiles need at most \(2\eta_x\). The total deficit at \(x\) is therefore
\[
             O(d e^{-3x/4}+d^2e^{-x})=o(e^{-x/2})
\]
uniformly for \(x\ge z\). Transfer to the next mesh interval by the first fact. Round all earlier pulls into initial events at \(z\) as in PROFILE and add the geometric list from the second fact. This gives feasibility with extra cost \(O(\log d)\). Taking expectations proves the claim.

### Upper bound

Take a list of cost at most \(A_T+1\), hence at most \(O(d)\) events, and add the geometric list. Use dyadic epochs as in PROFILE, starting at a dyadic \(N\in[d,2d)\). Before \(N\) play target top labels. To guard the initial part, start every outsider with three impulses at \(x_N=\log\log N\) and then one every \(\log(3/2)\) through \(z+1\). This costs \(O(\log d)\) and supplies left-limit untruncated load at least two for every label on \((x_N,z+1]\).

Assign nominal events to dyadic epochs and use disjoint nearly equal subintervals with independent uniform slots as in PROFILE. For an epoch \(m\) with \(\log(2m)<d^8\), use probe threshold \(w_{\min}/4\). Otherwise use \((\log m)/\sqrt m\). The former epochs have boundedly many probes, the latter at most \(O(d)\) with \(m\ge\exp(d^8)/2\). This accommodates arbitrary clusters and leaves at least a constant fraction of the epoch for the top labels. Use both top checks from PROFILE with \(D=\sqrt d\), and the same restart and final truncation rules.

At the target, a probe in an early epoch has false alarm probability at most a constant times the variance budget on its subinterval divided by \(m\). In a later epoch the factor is \(O(d/(\log m)^2)\). Summing gives \(O(1/d)\). The first top check gives another \(O(1/d)\) over the entire horizon and the median tails sum to \(O(N^{-4})\). Thus the fallback costs \(O(1)\) in expectation at the target, proving the upper bound there.

For uniformity the startup costs \(O(d)\) and the top \(H\) charge is \(O(\sqrt d+Q/\sqrt d)\) after startup. The preceding median handles the \(g\) charge when \(H>4(\log n)^2/n\) for epoch \(n>N\). As in PROFILE it suffices to control entry for the remaining \(g>0\) cases. Write \(x=\log\log n\).

* For \(x\le z+1\) take just the initial schedule of probes of a winning outsider. Its shift is at least \(w_{\min}\). Each completed probe in epoch \(m\) passes with probability at most \(C B_m/m\) by averaged Chebyshev, where \(B_m\) is the total number of probes in that epoch. The negative log of the joint pass probability is at least \(2\log n-O(1+x)\) when \(x<z\), since the completed epochs then have bounded multiplicity. When \(z\le x\le z+1\) one may subtract \(O((1+x)(1+\log d))\) instead. In both cases this is at least \(1.5\log n\) for large \(T\), giving summable charge \(n^{-1/2}\).
* For \(x>z+1\) evaluate the finite list at \(y=\log\log[n/(4(\log n)^2)]\). Then \(z\le y<x\) and \(H\le\exp(-e^y)\). All events through \(y\) have completed. Transferring their load to \(x\) loses at most \(1-e^{y-x}=(\log4+2x)e^{-x}\) relative to the new requirement. Add the latest geometric pulse strictly before \(x\). Each of these completed probes gives negative log pass probability at least \((e^s-2\beta_{i,x}\log n)_+-O(1+x+\log d)\). This follows as in PROFILE since \(\log m=e^s+O(1)\) and subinterval size is at least \(c m/d\). The total error is \(O(d^2)\), while the extra load times \(\log n\) is at least \(e^{x/2}-O(1)\ge d^4-O(1)\). Independence of the potential probes gives
\[
   ng\,\Pr(\text{still monitoring at }n)
                    \le \exp(-\tfrac12\sqrt{\log n}).
\]
This is summable on dyadic epochs.

All remaining probe and restart costs are \(O(d)\) uniformly. The proof uses the actual horizon-dependent constraints only as an offline design problem. It gives no guarantee of an efficient solver for \(A_T\).
