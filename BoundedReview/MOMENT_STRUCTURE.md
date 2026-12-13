# How noise responding to past actions changes the inspection schedule

## Working brief

**Question.** How often must a learner measure sites that jointly exclude alternative maximizers when observation noise can respond to earlier play?

**Assumptions.** A fixed convex mean class on a finite set of sites, a known positive cap on the r-th moment norm of total predictable variance, and a horizon T. The conditional means remain fixed.

**Evidence.** The single-site [moment crossover](MOMENTS.md) and the joint [calendar problem](STRUCTURED.md) suggest that every later inspection of the same alternative discounts earlier evidence by \(1-1/r\). At the expected-budget endpoint, this would make an integral hitting set optimal.

**Obstacle.** Repeated tests are statistically dependent. The lower bound must control information shared across many change sets on one trajectory. The upper bound must charge variance on rare histories without assuming that the original cap holds conditionally on reaching them.

**Decisive test.** Prove the coefficient for all moment orders, including orders varying with T, and evaluate it on the three-pair kernel example.

## Statement

Use the [conditional model](MOMENTS.md) with fixed \(K\ge2\), \(Q>0\), supplied \(1\le r\le\infty\), \(X=\log T,\ h=\log X,\ \theta=1-1/r\), and
\[
 M=\log(1+\theta X/h)/\log(1+\theta)
\]
with value \(X/h\) at zero. Assume \(\mu\) belongs to a known compact convex \(\mathcal M\subset[0,1]^K\) containing a constant vector in its relative interior. Use the gap vector \(\Delta\), top set Z and family \(\mathcal E(\mu)\) of supports of changes fixing the top values and making an outsider tie or beat them, as in [the exogenous result](STRUCTURED.md). Larger redundant sets may be dropped.

For any nonempty family \(\mathcal D\) of nonempty edges and nonnegative prices w, consider a periodic list of events. Use the time coordinate \(x=\log\log t\). Between observations all edge loads decay at unit exponential rate. An event of label i leaves loads of edges missing i alone and updates the rest by
\[
                           z_D\ \longleftarrow\ 1+\theta z_D .
\]
In the periodic solution, just before x the terms from earlier D events in reverse chronological order are \(e^{s_1-x},\theta e^{s_2-x},\theta^2 e^{s_3-x},\ldots\). Require \(z_D\ge1\) everywhere including left limits. Denote infimum cost per unit time by \(R_\theta(w,\mathcal D)\) for \(0<\theta\le1\). Write H for the minimum cost of a hitting set. Put
\[
 B_\theta=\log(1+\theta)R_\theta\quad(\theta>0),\qquad B_0=H .
\]
All prices for the empty family are zero. Since an extra observation increases each load it touches, a hitting set every \(\log(1+\theta)\) gives \(B_\theta\le H\).

**Proposed theorem.** In expected cumulative gap, uniformly over supplied r,
\[
 \boxed{\displaystyle
       \mathcal R_T/M=\sup_{\mu\in\mathcal M}
                B_\theta(\Delta(\mu),\mathcal E(\mu))+o(1).}       \tag{1}
\]
In the full cube this reduces to the previous \(K-1\) coefficient. With an almost sure cap it recovers the simultaneous-effect-of-probes constant at exogenous laws. At the expected-budget endpoint H is an integral cost, which can differ strictly from the fractional lower bound obtained by looking at each edge in isolation.

## 1. Clock facts and limiting orders

Every load for \(0<\theta<1\) is at most \(1/(1-\theta)\). Thus every open window slightly longer than \(-\log(1-\theta)\) contains a hit of each edge. Averaging the cost of its labels gives
\[
 \frac{\log(1+\theta)}{-\log(1-\theta)} H
                         \le B_\theta\le H.
\]
This proves uniform convergence at zero for bounded prices. For fixed positive \(\theta\), \(R_\theta\) is continuous in w. It is an infimum of linear functions and, as \(w'\to w\), \(w'\ge(1-o(1))w\) componentwise.

At a positive limiting \(\theta_0\), any finite feasible periodic list gains strict margin by slightly compressing all times and its period. Each left-limit load strictly increases, and only finitely many phases need checking. Consequently the list remains feasible for nearby \(\theta\). For the other direction at \(\theta_0<1\), the loads of any schedule change by at most \(C_{\theta_0}|\theta-\theta_0|\), by summing the changes of the geometric weights. A schedule with deficit at most \(\delta\) at \(\theta_0>0\) can be made feasible by compression by \(1-O_{\theta_0}(\delta)\). Just after its last hit the edge load was at least \(1+\theta_0(1-\delta)\). Thus at any evaluation with load at most one, the last hit has age at least \(\log(1+\theta_0(1-\delta))\), and all summands increase by at least the exponential of this age times the compression fraction in the exponent. At \(\theta_0=1\), monotonicity gives the other direction directly. Continuity at positive \(\theta_0\) is uniform in weights in the unit cube by compactness and monotonicity in \(\theta\). There are finitely many families. It therefore suffices to prove (1) on every sequence where \(\theta\) has a limit.

## 2. Lower bound at a positive limiting order parameter

Take \(\theta\to\theta_0>0\). Now \(M\sim h/\log(1+\theta_0)\). We may restrict to policies of worst risk \(O(h)\) by the unrestricted upper bound. Fix a target and use the common shrinkage and small extrapolation in [the structured converse](STRUCTURED.md) to obtain a null with gaps \(w=(1-\epsilon)\Delta\) and one strict interior-in-the-cube witness per edge. Use a deterministic null. For each edge D in its alternative copy the null on every changed label with probability
\[
   p_u=\min\left(c,\ \frac{c P_{u-1}^{-1/r}}{u(1+\log u)^2}\right)
\]
as long as the observed history matches, where \(P\) starts at one and multiplies by \(p_u\) on each observed D pull. Otherwise use deterministic witness means. On a noncopy at a changed coordinate choose the unique compensating reward. Take c sufficiently small for bounded rewards and the budget. Indeed the likelihood identity of [the moment lower proof](MOMENT_LOWER.md) makes the \(L^r\) norm of each predictable maximum variance at most \(C c/[u(1+\log u)^2]\), including the pathwise case. One can implement this using public actions and observations alone.

On any null path let S be minus log copy likelihood. At each D pull with calendar log-time y it obeys
\[
 S^+\le\max(S,\theta S+y)+C(1+h).
\]
The ideal recursion starting from zero without this error always takes the second branch. Its pre-pull value is at most \(y/(1-\theta)\) when \(\theta<1\) since earlier log-times are at most y. The map is nonexpansive, so after at most \(h^2\) off-top pulls the total error is \(O(h^3)\). On null paths with more such pulls the desired lower bound is already paid.

At the mesh \(x_j=\sqrt h+j\delta\le h\), \(t_j=\lfloor\exp(\exp x_j)\rfloor\), (2) of the moment lower proof implies \(S(t_j)\ge(1-\delta)\log t_j\) except on a set of null probability \(o(1)\) simultaneously for all edges and j. Divide by \(e^{x_j}\). Each normalized ideal value is precisely the load of the D events in actual order, using \(s=\log\log u\) for each pull. A pull at 1 has zero mass and may be omitted. The uniform deficit tends to at most \(3\delta\) between successive checkpoints using exponential decay alone. The final partial mesh interval is included. For limit below one the comparison of geometric weights in §1 transfers this to \(\theta_0\). At limit one monotonicity suffices.

Starting at \(x_b=\sqrt h+4\log h\), every edge has a last event strictly after the initial checkpoint since older events alone contribute at most \(h^2 e^{-4\log h}\). Apply the compression argument of §1 to the finite list on this interval, including older terms. At its left boundary, move all earlier events to that boundary, keeping their order. This cannot decrease later loads. Repeating the resulting covered interval preserves coverage since earlier periods add nonnegative weight before the current list. End events may be dropped using the left limit. This costs no more per period than all off-top pulls on the path. Send T to infinity, then \(\delta,\epsilon\downarrow0\), and take the supremum. This gives (1) from below whenever \(\theta_0>0\).

## 3. At \(\theta\to0\) the lower bound is integral

Use the same fixed null and witnesses. It suffices to consider policies with risk \(O(M)\). Use the **checkpoint-dependent** alternatives of [the moment lower proof](MOMENT_LOWER.md), taking a common small c. Its displays (3)–(6) apply on each edge of the same null path, with the performance event now charged to pulls in Z. Recall the log coordinate \(y=\log t\), the increasing coordinate W from that proof, and \(u_j=\log(\text{calendar time of hit }j)\). Write \(l_j=W(L_j)\), \(z_j=W(u_j)\), \(z_0=0\). Here \(L_0\sim h,\ k\sim h,\ q+\theta=\beta=1+\theta/(1-1/h)\) and
\[
 L_j=\max\{L_{j-1}+O(1),\ \theta L_{j-1}+q u_j+k\},
 \quad W(\beta y+k)=W(y)+1 .
\]
Use the definitions there for the fixed, unscaled strict comparison. For each W-time x, except with probability \(o(1)\) uniformly, its last hit index j obeys \(x\le l_j\). We claim
\[
        l_j\le\max\{l_{j-1}+O(1/h),\ z_j+1+O(\theta)\}.             \tag{2}
\]
The first branch uses \(\sup W'=O(1/h)\). If \(l_{j-1}-z_j\le2\), then
\(L_{j-1}-u_j\le (1+\beta)((\beta-1)u_j+k)\), by applying the affine map twice. In the second branch the excess above \(\beta u_j+k\) is at most \(\theta\) times this bound. By concavity its W-length is \(O(\theta)\), since \(W'(y)[(\beta-1)y+k]\) is bounded. If \(l_{j-1}-z_j>2\), the second branch is below \(L_{j-1}\) for small \(\theta\), by the reverse strict inequality and \((1-\theta)(1+\beta)>1\). This proves (2), also by the linear formula at zero.

Take \(b=1+C\theta\), \(\varepsilon=C/h\), and \(R_j=(l_j-z_j-b)_+\). Thus \(R_j\le(R_{j-1}+\varepsilon-(z_j-z_{j-1}))_+\). On the interval from hit j to the next, time that can be successful but has no hit within the preceding b units is at most
\[
 \min(R_j,z_{j+1}-z_j)\le R_j+\varepsilon-R_{j+1}.
\]
End the last interval at \(W(X)\) and take the terminal residual zero. Before the first hit allow \(O(1)\) time. Summing gives \(O(1)+O(N_D/h)\) exceptional length for that edge, where \(N_D\) counts its hits. Expected off-top pulls are \(O(M)\) since the fixed null has positive minimum off-top gap. Integrate the uniform failure bound and sum over the finite family. Outside expected length \(o(M)\), labels seen in the preceding b units hit **all** edges at once. Their price is at least H. Each paid pull can contribute its price to at most b units of this integral. Since \(W(X)\sim M\), the required lower bound follows. Let the original shrinkage vanish.


## 4. A pilot and one fallback

Here is a shorter upper construction than repeated full recalibration. For a tolerance \(\tau\downarrow0\), round one pilot observation per arm to a closest point v in a finite sup-norm \(\tau/64\)-net of \(\mathcal M\). Compute its gaps \(\widehat\Delta\). Use as active labels
\(U=\{i:\widehat\Delta_i\le8\tau\}\).
Include in \(\mathcal D(v)\) each singleton from U, and every set D for which some \(\nu\in\mathcal M\) has a maximizer outside U and \(|\nu_i-v_i|\le\tau\) off D. These nonempty sets can be found by offline feasibility. An unsafe pilot, meaning that U omits all best labels or has any active discrepancy above \(\tau\), supplies an entire D where every discrepancy exceeds \(\tau\). On a safe pilot the active means have diameter at most \(10\tau\) and include a best arm.

The [pilot compactness argument](STRUCTURED.md) gives, for each limiting parameter \(0\le\theta_0\le1\),
\[
   \limsup_{\tau\downarrow0}\sup_v B_{\theta_0}(\widehat\Delta,\mathcal D(v))
                    \le\sup_{\mu\in\mathcal M} B_{\theta_0}(\Delta,\mathcal E).
                                                                    \tag{3}
\]
In detail, along any converging subsequence fix U, the pilot maximizer and the family. At the limit, sets meeting a top label are free. A set avoiding the limiting top must contain its witness maximizer, since the pilot best remains fixed off D and the pilot gap of that outsider is greater than \(8\tau\). Its limiting witness contains an edge on the limiting set of nonleaders. More precisely, the witness's change set is such an edge, contained in D. Refresh free labels on a uniform grid of step at most \(\log(1+\theta_0)\) for a positive parameter, or include them in a minimum cover at zero. Linearity in the prices of a fixed list or set then proves (3).

Keep v until a diagnostic differs from its corresponding pilot value by more than \(\tau/2\), or a required test is missed. On either event switch permanently to a fresh unrestricted ordinary policy. Ordinary slots before that use a single uninterrupted run on U. For both policies use (A) of the [moment audit](MOMENT_AUDIT.md), with \(\kappa=\min(1/2,\theta)\), width \(10\tau\) and scale at least that large in the fine run, width and scale one after the switch. The bound may be charged only on safe fine entries. For unsafe entries charge every ordinary slot directly until the switch. For a singleton play its label.

### Vanishing \(\theta\)

Use the single schedule of the [moment audit](MOMENT_AUDIT.md), with \(L=\log M,\ \tau=L^{-2},\ n_0=L^6,\ A=L/r-6\log L\) and \(n_{j+1}=e^A n_j^{1+\theta}\). Finite orders here approach one. Give the pilot and each required label its own first-success probe of probability \(1/n_j\), using \(n_0\) for the pilot. After the pilot check only an integral hitting set of minimum price for \(\widehat\Delta,\mathcal D(v)\) in each epoch. There are \(J\le(1+o(1))M\) epochs before the terminal phase. Calendar truncation is allowed. Every unsafe pilot has at least one planned label with discrepancy exceeding \(\tau\).

If the pilot sample errors and checks are all at most \(\tau/32\), the projected pilot errs by at most \(5\tau/64\) and no switch is needed. The total probability of any larger error is \(O(Q/(n_0\tau^2))=O_Q(L^{-2})\). The chosen hitting set's actual price differs from its pilot price by \(o(1)\) on accurate pilot histories, and by at most K otherwise. A surviving probe of the discrepant label must err by at least \(\tau/2\). Thus (6)–(7) of [the unstructured proof](MOMENTS.md) give
\[
        S\le 2L^6+M(8Q/L^2)^r=o(M).
\]
The safe ordinary and switch costs are \(o(M)\) by (A) of the audit with fine scale \(10\tau\), since \(F_\kappa/M=O(L)\), and \(1+\kappa\le s\le r\) for \(s=1/(1-\kappa)\). At \(\kappa=0\) the variance exponent equals one and the tower property suffices. This proves the upper bound at the zero endpoint by (3).

### Positive limiting \(\theta_0\)

Fix a small \(\epsilon>0\). Choose a finite menu of periodic lists for each possible family. Uniformly in weights on the unit cube the minimum rate is within \(\epsilon\) of \(R_{\theta_0}\) and each list has load margin \(\rho>0\) for all nearby \(\theta\). To do this, use continuity in weights, finite covering and slight compression as in §1. For each v choose its cheapest applicable list. The fixed finite menu bounds counts in any unit interval and the additive cost of rounding at startup. Only the case \(\theta\) bounded away from zero is considered here.

Use dyadic \(N\in[\sqrt h,2\sqrt h)\), \(\tau=1/\log h\). Before N give each pilot label a separate subinterval of length of order N. In epoch \([n,2n)\) at dyadic \(n\ge N\), assign all nominal times \(\exp(\exp s)\) of the chosen schedule that fall in that epoch. Make each probe in a separate disjoint subinterval of comparable length, in nominal chronological order, with startup replicas first. At the beginning move a fixed finite number of preceding periods to N, keeping the event order. Choose enough periods that the omitted unweighted exponential tail is less than \(\rho/2\) at all later evaluations. Moving events to the right in their original order can only raise the load after N. Thus at every epoch boundary \(n>N\) the earlier probes have ordered load at least \(1+\rho/2\) on each edge in the family. All bounds on counts in this construction can depend on the menu.

In each subinterval of length m probe at the first success with fixed probability \(6\log n/m\) at each slot, using n equal to N for the pilot. For large N this is at most one and the miss probability is at most \(n^{-6}\). Switch on a miss, including in the pilot, except when the horizon already ended. The expected sum of squared errors of all marked probes is at most \(C Q(\log N)/N\), by the predictable marking bound. The chance of any miss or probe error above \(\tau/32\) is \(o(1)\), using the dyadic sum for misses. This bounds switch probability. Take fine scale one in (A). Since \(\kappa\) is bounded below, safe fine play costs \(O_{K,Q,\theta_0}(1+\tau h)=o(h)\) and the full restart costs \(o(h)\) after averaging its actual conditional moment. The pilot costs \(O(N)=o(h)\). As in the preceding case, planned probe prices may be charged at the pilot weights up to \(o(h)\), using the uniform \(O(1+h)\) number of events and bounded gaps.

For the remaining unsafe cost one subtlety is that **the chosen list depends on the pilot**, while the moment cap is unconditional. Partition unsafe pilot histories by the finite list chosen and the first all-discrepant edge in fixed order. This partition has bounded size independent of the expanding pilot net. On any part, arrival with no switch at the start of the subinterval for a required probe of that edge has some unconditional probability p including membership of this part. Reaching its far side and passing requires squared error at least \(\tau^2/4\). Predictable marking and Hölder give the unconditional bound
\[
              p_{\rm next}\le C Q\,\frac{\log n}{n\tau^2}\,p^\theta. \tag{4}
\]
Use the same formula at \(\theta=1\) via the pathwise cap. No conditioning on the actual probe location, successful passage, or terminal variance is used. Other probes only decrease the arrival probability. Iteration in chronological order therefore bounds minus log probability of survival to an epoch at n by **at least**
\[
      (1+\rho/2)\log n -
           O\big((1+\log\log n)(1+\log\log n+|\log\tau|)\big).
\]
Here a probe contributes its nominal log time up to \(O(1+\log\log n+|\log\tau|)\), and every later hit of this edge multiplies that contribution by \(\theta\). The startup replicas use log time \(\log N\). The error is \(o(\log n)\) uniformly for \(n\ge2N\). Hence ordinary unsafe cost beyond the first epoch is bounded by a constant times \(\sum_{n\ {\rm dyadic}\ge2N}n^{-\rho/4}=o(1)\). The first epoch costs at most N.

Combining these estimates, the upper coefficient per h is at most \(\sup_\mu R_{\theta_0}(\Delta,\mathcal E)+\epsilon\). Let \(\epsilon\downarrow0\). Together with §1 and the zero endpoint this proves (1) by subsequences. The use of a limiting parameter in this proof bounds the minimax value along each subsequence. For a direct implementation one can choose the finite menu at the supplied parameter, covering closed parameter subintervals away from zero by finitely many neighborhoods of valid menus, and then send the accuracy tolerance and the cutoff for using hitting sets to zero sufficiently slowly.

This is a matching asymptotic result. Finite-menu selection and the lower crossover do not assert a useful finite-time prefactor. The supplied Q is fixed and positive.


## 5. A concrete kernel calculation

In the four-site Matérn simplex of [the kernel note](KERNEL.md), the prescribed interior point has three outsiders with common gap \(g=t/2\). Each pair supports a strict alternative and no singleton can even tie. Thus (1)'s local lower comparison and the data-dependent schedule (or its target-specific implementation) agree there. In units of \(g M\) the price is
\[
        b(0)=2,\qquad b(\theta)=\log(1+\theta)/\log\lambda,\quad
        \lambda^3=\lambda+\theta+\theta^2,\quad \lambda>1 .
\]
The [scheduling argument](THETA.md) proves cyclic optimality. The [independent review](MOMENT_STRUCTURE_AUDIT.md) shows this normalized price decreases strictly with the moment order and proves that the same formula times \(r_0g_*\) is the **global** coefficient for the separate four-site linear kernel in the kernel note. For the Matérn simplex some other mean vectors have larger cost. The distinction matters for using the example as a benchmark.

| Moment order | Price in units of gap times M |
|---|---:|
| 1 | 2.000000 |
| 1.5 | 1.792285 |
| 2 | 1.739191 |
| 4 | 1.686479 |
| Almost sure | 1.651854 |

For the last line the unnormalized revisit count per \(\log\log T\) is \(1/\log\lambda=2.383122\ldots\). The scale M itself changes with the moment order. This table evaluates the formula and contains no estimates from simulated reward paths.

For four **outsiders** and all six pair constraints, the [integer verifier](theta_interval.py) supports the continuum proof in the scheduling note over \(1/4\le\theta\le3/4\). The [check log](theta_interval.log) records 50 intervals and 40,938 transitions. Exact cyclic optimality at arbitrary finite sizes remains open here.

