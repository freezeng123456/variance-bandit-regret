# Pointwise regret with alternatives that approach a tie

## Working brief

**Question.** How often must one revisit a costly site at a particular mean vector, allowing a policy to favor that vector but requiring low regret everywhere? A finite set of Matérn sites gives a kernel ellipsoid. Ellipsoids and polytopes admit the same argument.

**Assumptions.** Fixed K and positive total variance cap, independent time vectors with fixed means. The target can be on the boundary of a compact semialgebraic mean class inside the open cube. This is a local, target-dependent result.

**Evidence.** The [global answer](STRUCTURED.md) uses alternatives that can tie. The [audit](STRUCTURED_AUDIT.md) found a range of strictly smaller local costs. In a [three-site polytope](PROXY.md), the best test can alternate between a challenger and a cheaper proxy.

**Obstacle.** Under an alternative tending toward a tie, a sufficiently old inspection of the proxy may have lost all its value. Merely counting changed coordinates misses this effect.

**Decisive test.** Match the lower bound at every relevant rate of approach by a single periodic schedule and ensure that a fallback triggered by a false alarm costs negligibly at the target.

## 1. A local characterization

Use the [independent time-vector model](STRUCTURED.md), \(K\) fixed, known \(Q\in(0,\infty)\), known horizon and \(d=\log\log T\) for large T. Here \(\mathcal M\) can be any nonempty compact semialgebraic subset of \((0,1)^K\). Fix a target \(\mu\in\mathcal M\), top set \(Z\), top value \(b\), and off-top gaps \(w_i=b-\mu_i>0\), \(i\in J=[K]\setminus Z\). If J is empty, the local cost is zero. Continue with J nonempty.

Admit sequences of policies with **uniform** worst-case expected cumulative gap \(O(1+d)\) over all admissible means and laws. We seek the smallest coefficient at the target among these sequences. The learner can be programmed for that target. The target is a design choice, never an assurance about the true means.

For a candidate truth \(\nu\) put
\[
 H=\max_{i\in Z}|\nu_i-b|,\qquad
 g=(\max_{j\in J}\nu_j-b)_+,\qquad
 h_i=|\nu_i-\mu_i|\quad(i\in J).
\]
As a real scale \(t\to\infty\), consider all limit points
\[
 (a,\beta_i:i\in J)=\lim
 \left(-\frac{\log g}{\log t},
          \min\{1,-\frac{\log h_i}{\log t}\}:i\in J\right)          \tag{1}
\]
using arbitrary \(\nu=\nu(t)\in\mathcal M\), \(g>0\), \(H\le t^{-1+o(1)}\). A zero change has clipped exponent one. Retain only \(0\le a\le1\). Denote the resulting compact set by \(\mathcal P\). Equivalently use subsequences, with a diagonal subsequence for closedness. In every profile some \(\beta_j=0\), since an outsider must close a fixed positive gap. Profiles with \(a=1\) impose no constraint.

Consider a periodic list of events of labels in J with finite period and finitely many events per period. For every \(x\in\mathbb R\) and every \((a,\beta)\in\mathcal P\), require
\[
 \boxed{\qquad
 B_\beta(x):=\sum_{\ell:s_\ell\le x}
        (e^{s_\ell-x}-2\beta_{i_\ell})_+\ \ge\ 1-a .
 \qquad}                                                          \tag{2}
\]
As usual include previous periods and require the left limits. Let \(R_\mu\) be the infimum cost per unit time for this problem with prices \(w_i\). Empty constraints cost zero. The all-label grid of spacing \(\log 2\) works.

**Theorem under review.** Every admitted sequence has
\[
 \liminf_{T\to\infty}\mathbb E_{\mu,\mathrm{det}} R_T/d\ \ge\ R_\mu .
\]
There is an admitted sequence for which
\[
 \limsup_{T\to\infty}\ \sup_{\text{laws at }\mu}
             \mathbb E R_T/d\ \le\ R_\mu .
\]
Here \(R_T\) is cumulative gap. In particular the adversary can force the coefficient using the deterministic target. The policy for the upper bound remains valid when the target itself is noisy. No claim of simultaneous optimality at different targets is made.

For a fixed strict witness matching the top, (2) includes the ordinary discounted cover on its change set. Conversely every profile with \(a<1\) has a subsequential limiting witness with a tie or better outside Z and with change set contained in \(\{i:\beta_i=0\}\). Thus the strict and weak costs bound the new price from below and above. A topological tie can be uninformative, partially informative or fully binding.

## 2. Lower bound

### Alternative means at each checkpoint

Fix any profile with \(a<1\) and sufficiently small \(\eta>0\) with \(a+\eta<1\). For every sufficiently large t there is an alternative with
\[
 H\le 1/t,\qquad g\ge t^{-a-\eta},\qquad
 h_i\le t^{-\max(0,\beta_i-\eta)} .                                 \tag{3}
\]
Indeed take a realizing sequence of scales u and replace each u by \(t=u^{1-\epsilon}\) for a sufficiently small fixed \(\epsilon>0\). This gives the inequalities with room in the nontrivial exponents, including \(H\le 1/t\). Strengthen the right hand exponents slightly to rational values still allowing those points, leaving trivial bounds unchanged. Projection onto t of this feasibility system is semialgebraic by [the Tarski–Seidenberg theorem, Theorem 4.8](https://hankyang.seas.harvard.edu/Semidefinite/SOS.html). Rational powers on the positive ray have polynomial descriptions. A semialgebraic subset of the line is a finite union of intervals and points by the signs between finitely many polynomial roots. An unbounded one contains a final interval. This is the only use of semialgebraicity in the proof.

### Coupled observations

Under the null every observation equals its prescribed target coordinate. For a witness at integer t put \(v_u=c_Q/t\) on top coordinates up to t and \(v_u=c_Q/[(1+u)(1+\log(1+u))^2]\) on the others. Take \(c_Q>0\) small enough that the sum of maximum budgets is at most Q. After t use deterministic true means. Choose \(m>0\) with the entire class in \([m,1-m]^K\). For a shift of magnitude \(h>0\) at time u, return the null value with probability
\[
                  p=(1+h/m+h^2/v_u)^{-1}
\]
and otherwise the unique adjusted value giving the true mean. The adjusted value differs from that mean by \(ph/(1-p)\le m\), and the variance \(ph^2/(1-p)\le v_u\). For no shift return the common value. Use independent draws.

For all choices of actions, the top contribution to the negative log probability of copying the null through t is \(O(1)\) by (3). For a pull of \(i\in J\) at \(u\le t\), the contribution is at most
\[
       (\log u-2(\beta_i-\eta)_+\log t)_+
                      +O(1+\log\log(et)).                           \tag{4}
\]
The constants are uniform over the witnesses. Writing \(L(t)\) for total negative log copy probability on a null path, the prefix inequality is
\[
     O(d)\ \ge\ (g-H)\,\mathbb E_0[N_Z(t)e^{-L(t)}] .
\]
Here \(\mathbb E_0\) includes the private tape and the coupling concerns only observed coordinates. In particular a profile with a near-tie advantage needs only about \((1-a)\log t\) units of evidence.

### From checkpoints to periodic lists

Here are details ensuring that the number of alternative scales, event clusters, and cutoffs in (2) do not introduce a compactness gap.

Fix a finite constant \(C>R_\mu+1\). On paths paying more than \(Cd\) there is nothing to prove. Otherwise there are at most \(C_1d\) off-top events for \(C_1=C/\min_{i\in J} w_i\). Map each such pull u to \(s=\log\log(\max(2,u))\), including any very early pulls. We establish the lower bound on these paths outside a set of probability \(o(1)\).

Fix a small desired additive tolerance \(0<\zeta<1/8\), a large B and a mesh step \(0<h<1\). On \(x_j=\sqrt d+jh\le d\) use integer checkpoints \(t=\lfloor\exp(\exp x_j)\rfloor\). For the profiles with \(a\le 1-\zeta/4\) take a finite sup-norm \(\eta\)-net drawn from this subset with \(\eta<\zeta/16\). For each net point and checkpoint use (3). Since \(N_Z(t)\ge t/2\) on the low-cost paths, failure of \(L(t)\ge(1-a-2\eta)\log t\) there has probability \(O(d t^{-\eta})\). The union bound over the fixed net and \(O_h(d)\) checkpoints tends to zero. On the remaining paths, (4) divided by \(\log t\) has total additive error \(o(1)\), because \(d(1+\log\log t)/\log t\to0\) uniformly. The flooring error, including the change from \(\log t\) to \(e^{x_j}\), is also negligible. Hence at each checkpoint, for **all** profiles with \(a\le1-\zeta/4\),
\[
 B_\beta(x_j)\ge1-a-3\eta-o(1)-E_j,\qquad
 E_j=\sum_{s_\ell\le x_j}\min\{e^{s_\ell-x_j},4\eta\}.
\]
This follows by moving each threshold by at most \(4\eta\), using that its loss per term is also bounded by the term before truncation. Uniformly in the event list,
\[
          \sum_j E_j\le C_1d\,O_h(\eta(1+\log(1/\eta))).
\]
Indeed each event contributes at most \(4\eta\) for the first \(O_h(1+\log(1/\eta))\) grid points, then a geometric tail.

Write \(S(x)=\sum_{s_\ell\le x}e^{s_\ell-x}\). On each mesh interval with \(S(x_j)\le B\) and \(E_j\le\zeta/4\), the old contributions decrease by at most \(hB\) before the next checkpoint. Ignore new events for this estimate. Take \(hB\le\zeta/4\). Then the deficit from (2) is at most \(\zeta\) through that interval including its right limit from below. Profiles nearer \(a=1\) require at most \(\zeta/4\) already.

Cover exceptional intervals by extra impulses of **every** label, using three copies at the start of any required length-one interval. This suffices since some \(\beta_i=0\). For \(E_j>\zeta/4\) buy these at \(x_j\). For \(S(x_j)>B\) group the starts by integer unit bins. At the right end of such a bin S is at least \(B/e\). The sum of S at all integer times is \(O(C_1d)\) by geometric summation. Thus \(O(C_1d/B)\) unit bins suffice, each needing at most two length-one covers to include protruding intervals. This grouping avoids a factor \(1/h\). Include the last partial mesh interval. To remove all remaining deficits, add every label at spacing \(\log(1/\zeta)\), starting at the left boundary. The latest such impulse contributes at least \(\zeta\) to each profile, using its zero-exponent label.

Convert the resulting covered interval of length \(d-\sqrt d\) to a periodic schedule. At its start replace the previous events of each label by the ceiling of their total untruncated load in initial unit impulses. For \(r,z\in[0,1]\), \((rz-c)_+\le r(z-c)_+\) if \(c\ge0\), so this can only increase future truncated contributions. It costs at most the original past events plus one per label. Discard the right endpoint since its left limit is covered. Repeat, with nonnegative contributions across the seam. Therefore the original cost divided by d is at least
\[
 R_\mu-o(1)-O_{K,C_1}\left(
       B^{-1}+1/\log(1/\zeta)\right)
       -O_{K,C_1,h}(\eta(1+\log(1/\eta))/\zeta).
\]
Take expectations, then send \(T\to\infty\), \(\eta\downarrow0\), \(B\to\infty\) with \(hB\le\zeta/4\) fixed for each B, finally \(\zeta\downarrow0\). This proves the converse.


## 3. Target-aware upper bound

Fix a periodic schedule within \(\epsilon\) of the infimum. Add a uniform grid on each label at a very small positive cost rate, at most \(\epsilon\) in total. A large integer multiple of the original period allows a common period. Since some \(\beta_i=0\) in every profile, these extra events give an absolute margin \(\rho>0\) in (2) including in all left limits. The constants below can depend on the fixed lists.

**Uniformity near the profiles.** Uniformly in x, the left-limit load from a fixed periodic list is continuous in \(\beta\) with modulus at most
\[
                  C\,r(1+\log(1/r)),\qquad 0<r<1/2,
\]
for a change of size r in sup norm. Sum the smaller of \(2r\) and \(e^{s_\ell-x}\) using the bounded number of points per unit interval. Consequently for large n and \(x=\log\log n\), if
\[
 H\le C'(\log n)^2/n,\qquad g>0,\qquad a_n=-\log g/\log n\le1 ,
\]
then the load just before x for the actual clipped exponents \(\beta(n)\) of (1) is at least \(1-a_n+\rho/2\). Otherwise a violating sequence has a subsequence converging to a profile, contradicting the uniform margin. For \(a_n>1\) and \(H\) as above, the winning outsider has \(h_j\ge w_j\), so the extra grid alone contributes at least \(\rho/2\) for large n, even if \(\mathcal P\) is empty. This handles truth sequences arbitrarily close to a tie.

### Policy

Take dyadic \(N\in[\sqrt d,2\sqrt d)\), and \(D=d^{1/4}\). For small horizons use the ordinary uniform policy. Play top labels of the target before N. Use epochs \([n,2n)\) for \(n=N,2N,4N,\ldots\), with these rules until a conflict.

* Assign event s to the epoch containing its nominal calendar time \(\exp(\exp s)\). At N replace all older events by their rounded untruncated loads at \(\log\log N\), as in the lower proof. This gives finitely many extra probes. There are at most a constant number per epoch for fixed lists, and \(O(1+\log\log n)\) through epoch n.
* Split the epoch into as many disjoint nearly equal subintervals as there are probes, if any. Select one independent uniform time in each for that observation. A reading of i differing from \(\mu_i\) by more than \((\log n)/\sqrt n\) is a conflict. On all other slots cycle through Z. Each top label gets at least \(c_K n\) observations for large N.
* For each top label use two checks. First, declare conflict if its full epoch average differs from b by more than \(D/n\). Second, partition its ordered observations into an odd number between \(10\log n\) and \(10\log n+3\) of groups as equal as possible. Declare conflict if the median of their averages differs from b by more than \((\log n)^2/n\).
* At the end of the first complete epoch with any conflict switch permanently to a fresh [uniform finite-arm policy](STRUCTURED_AUDIT.md) on the remaining horizon, with the given cap. Plan the last truncated epoch as usual and execute only slots through T. Do no end-of-epoch tests on an incomplete epoch.

### Cost

Analyze a hypothetical schedule that never switches. It is independent of the rewards. At the target each probe's false-alarm probability is bounded by a constant times the sum of maximum variances on its subinterval divided by \((\log n)^2\). Condition on the potential slots for the top checks. The first test's false-alarm probability per label is at most \(C_K Q_n/D^2\), where \(Q_n\) is the sum of maximum variances in this epoch. Each group of the second test has at least \(c_K'n/\log n\) observations, so its probability of exceeding the threshold is \(O_K(Q/\log^2 n)\) by Chebyshev. For sufficiently large N this is below \(1/16\). Independence of the groups and a binomial union bound give probability at most \(n^{-4}\) for each median to deviate from its true mean by more than the threshold, **under any law**. Summing these bounds gives \(o(1)\) target probability of any switch. The restart costs \(o(d)\) at the target by independence of the suffix. Probes cost at most \((R_\mu+2\epsilon)d+O(1)\), and all other pre-switch actions are free there.

Uniformly over the truth, the probe count and the restart cost are \(O(1+d)\). Before a switch, the cost per top play is at most \(g+2H\). The startup through the first epoch costs \(O(N)\). For later epochs the first top check at the preceding epoch bounds the probability of survival by \(C_K Q/(nH)^2\) once \(nH\ge4D\), using a label with maximal deviation. Thus the H charge sums to \(O_K(D+Q/D)\) by geometric summation. If \(H>C'(\log n)^2/n\) with \(C'\) sufficiently large, the preceding median check bounds the probability of entering this epoch by \(O_K(n^{-4})\), sufficient also for the g charge.

For the remaining g charge take \(H\le C'(\log n)^2/n\) and \(g>0\). Reaching epoch n requires all earlier probes to pass. At an earlier nominal clock time s for label i, in an epoch of length \(m'\), the negative log of its pass probability is at least
\[
     (e^s-2\beta_i(n)\log n)_+-O(1+\log\log n).
\]
Indeed \(\log m'=e^s+O(1)\). When \(h_i\) exceeds twice the threshold, averaging Chebyshev gives pass probability at most \(C Q/(m' h_i^2)\). Otherwise the displayed positive part is itself \(O(1+\log\log n)\). The same argument applies to rounded initial events using nominal time N. Earlier probes are independent across subintervals. Since replacing old loads only increases the planned bound, for \(a_n\le1\) the total negative log probability is at least
\[
         (1-a_n+\rho/2)\log n-O((1+\log\log n)^2).
\]
For \(a_n>1\) it is at least \((\rho/2)\log n-O((1+\log\log n)^2)\). Multiplication by \(ng\) leaves at most \(n^{-\rho/4}\) for each sufficiently large dyadic n, summable from N. This completes the uniform guarantee for fixed lists.

To attain the infimum with one sequence, let \(\epsilon\downarrow0\) in stages. The crude uniform charge of one per probe remains controlled with an absolute-in-stage coefficient for this fixed target. The count per unit time is at most \((R_\mu+2\epsilon)/\min_{i\in J}w_i\), apart from a finite list-dependent endpoint constant. The restart guarantee is fixed. Choose each horizon threshold large enough to absorb its endpoint constants and all vanishing errors, uniformly over the truth as above. This diagonal choice gives the claimed result.

## 4. What the characterization changes

For the [proxy polytope](PROXY.md), one competitor needs to move a fixed distance while a second, cheaper site need move only by the improvement g. Taking \(g\) of order \(t^{-a}\) for every \(0\le a\le1\) reduces (2) to
\[
    \sum_{s_A\le x}e^{s_A-x}
        +\tfrac12\max_{s_B\le x}e^{s_B-x}\ \ge1 .
\]
For fixed x put \(r_\ell=e^{s_{B,\ell}-x}\). The minimum over \(u=2a\in[0,2]\) of \(u/2+\sum(r_\ell-u)_+\) occurs at the largest \(r_\ell\), giving half that largest value. A null sequence with no B events uses maximum zero. In the explicit polytope every outsider crossing is by A and forces a B change at least g, and for all small g equality is feasible with the top fixed. More severe B changes can only raise the load. Thus the local cost uses **all** earlier direct inspections but only the **latest** proxy inspection.

The target-specific construction cannot simply be run with a noisy first estimate substituted for \(\mu\). Such an estimate could have a fixed error while the thresholds shrink to zero. The separate [global construction](STRUCTURED.md) learns coarser sets of possible changes and has a different optimality criterion.

