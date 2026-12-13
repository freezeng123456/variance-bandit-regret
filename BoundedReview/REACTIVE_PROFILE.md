# Pointwise prices with a finite moment of predictable variance

## Working brief

**Question.** Can a law that reacts to earlier observations hide movement of a target's best arms by concentrating variance on rare surviving histories?

**Assumptions.** Use the fixed-arm bounded conditional-mean model of [MOMENT_LOWER](MOMENT_LOWER.md) with fixed supplied \(1<r<\infty\), \(Q>0\). The compact semialgebraic mean class is inside the open cube. The policy can favor a prescribed target, subject to uniform \(O(\log\log T)\) expected regret.

**Evidence.** Controlling both the sum and sum of squares of observed top deviations allows a positive martingale to rule out hidden shifts above \(C\log n/n\). The same near-tie profiles as in [PROFILE](PROFILE.md) suffice. An off-top observation updates evidence by an ordered maximum of two affine functions.

**Obstacle.** A sparse extra inspection can add zero evidence when earlier evidence is already high.

**Decisive test.** Clock compression gives a strict gain from the older part of the evidence, which survives finitely many recent updates. Dense exceptional intervals have small total length and can be covered separately. For a two-site cusp of order \(p>1\), the resulting price is \(w/\log(2-1/r+1/(p-1))\).

## Statement

The reward vector in \([0,1]^K\) has constant conditional means \(\nu\in\mathcal M\) given public past actions and observations. Its law at a slot may depend on this past and is independent of the fresh action draw. Let \(v_u\) be the maximum conditional coordinate variance and \(\|\sum_{u\le T}v_u\|_r\le Q\) under the interaction. As in the cited model the kernel uses public history, without access to future or private learner coins. Fix \(K,\mathcal M,r,Q\) as above, and put \(d=\log\log T,\ \alpha=1-1/r\).

At the target \(\mu\) write \(Z\) for its top labels, \(b\) for their common value and \(J\) for all others, with prices \(w_i=b-\mu_i\). If \(J\) is empty the target regret is always zero. Otherwise let
\[
 H=\max_{j\in Z}|\nu_j-b|,\quad
 g=(\max_{i\in J}\nu_i-b)_+,\quad h_i=|\nu_i-\mu_i|\quad (i\in J).
\]
Use exactly the profiles of PROFILE. Take limits along \(t\to\infty\) with \(g>0,\ H\le t^{-1+o(1)}\) of
\[
 a=-\frac{\log g}{\log t},\qquad
 \beta_i=\min(1,-\log h_i/\log t),
\]
clipping zero changes to one. Retain \(0\le a\le1\). Call this compact set \(\mathcal P\). Some \(\beta_i=0\) in every profile, by passing to a subsequence with fixed winning outsider.

A schedule is a periodic list of ordered outsider events \((s,i)\) with positive finite period and finitely many per period. Specify the order within a simultaneous cluster. For a fixed checkpoint \(x\) and profile, process all events strictly before \(x\), oldest first, starting from zero in the remote past, by
\[
 z\ \longleftarrow\ F(z,q)=\max(z,\alpha z+q),
 \qquad q=e^{s-x}-2\beta_i .                                    \tag{1}
\]
Call the final value \(B_\beta(x-)\). Define \(R_{\mu,r}\) as the infimum cost per unit time of such lists with
\[
             B_\beta(x-)\ge 1-a
       \qquad(x\in\mathbb R,\ (a,\beta)\in\mathcal P).             \tag{2}
\]
The same inequality after including events at the checkpoint follows by monotonicity. Empty constraints give zero price.

**Theorem.** Among policy sequences of uniform expected cumulative gap \(O(1+d)\), every sequence has
\[
 \liminf_T \mathbb E_{\mu,\mathrm{det}}R_T/d\ \ge R_{\mu,r},
\]
and some one sequence has
\[
 \limsup_T\ \sup_{\mathrm{laws\ at\ }\mu}\mathbb E R_T/d\ \le R_{\mu,r}.
\]
The upper proof uses the ordinary policy bound (4) of [MOMENTS](MOMENTS.md) for alarm restarts. No simultaneous optimality at different targets is asserted.

## Calculus of the ordered load

For a finite list the load is the maximum over subsequences \(j_1<\cdots<j_m\), including the empty one, of
\[
                       \sum_{\ell=1}^m \alpha^{m-\ell}q_{j_\ell}.
\]
This follows by choosing the first or second branch of (1) at each event. Thus the load lies in \([0,r]\), inserting events cannot hurt, and perturbing **every** input q by at most \(u\) perturbs the result by at most \(ru\), independent of the list size. Dropping events of age at least L loses at most \(r e^{-L}\) since later maps are nonexpansive in z. These facts justify the infinite past limit. On the other hand each later map preserves at least \(\alpha\) times an existing gain. If a subset of consecutive initial events has ages at least \(\delta\), compressing all times by \(1-\epsilon\) around the checkpoint multiplies each of these inputs by at least \(e^{\epsilon\delta}\) in the sense \(q'\ge e^{\epsilon\delta}q\). Their resulting load is at least that factor times the old one.

A fixed length-one interval can be covered after its left endpoint through its right endpoint's left limit by a bounded number of events per label. Choose \(l>0\) small and m large with \(e^{-l}r(1-\alpha^m)>1\), and put m copies per label every l starting at the left endpoint. Use only the most recent such batch of a zero-exponent label in the subsequence. This also proves finiteness of the price.

## Lower bound

Fix a profile with \(a<1\), and take \(\eta>0\) small with \(a+\eta<1\). By the semialgebraic projection step of PROFILE, at every sufficiently large integer t there is a witness with
\[
     H\le1/t,\quad g\ge t^{-a-\eta},\quad
     h_i\le t^{-(\beta_i-\eta)_+}.                                \tag{3}
\]
Indeed rescale a realizing sequence u to \(t=u^{1-\epsilon}\) with sufficiently small fixed \(\epsilon>0\), then choose slightly stronger rational exponents in the nontrivial inequalities. The projected semialgebraic feasible ray contains arbitrarily large t, hence a final interval. This is needed only for each member of a fixed finite net.

### Coupling

Under the deterministic target fix a private tape. For the alternative let P start at one and track the probability of copying its reference transcript, updating it only for the observed coordinate. On a still-matching history at slot \(u\le t\) give a top label variance allowance \(v^Z=c/t\) and each outsider allowance
\[
               v^J_u=\frac{c P_{u-1}^{-1/r}}{u(1+\log u)^2}.
\]
Let \(m_0>0\) separate the class from the cube faces. For a coordinate shifted by magnitude h use its reference value with probability
\[
                      p=(1+h/m_0+h^2/v)^{-1},
\]
with its designated allowance v. Otherwise return the unique adjusted value giving the true mean. For zero shift use the common value. The adjusted value is at distance \(ph/(1-p)\le m_0\) from the true mean, with variance \(ph^2/(1-p)\le v\). One may use independent coordinate draws given the history. On a match multiply P by the corresponding p. After a mismatch or after t use deterministic truth. Everything needed is public.

Averaging over the private tape gives the identity of MOMENT_LOWER, \(\mathbb E_{\rm alt}[{\bf1}_{E_u} f]=\mathbb E_0[P_u f]\) for functions of the matched prefix, where \(E_u\) denotes a match through u. In particular
\[
 \|v_u\|_r\le c/t+c/[u(1+\log u)^2]
\]
through t. Minkowski gives the cap for c small enough under every policy.

Put \(S=-\log P\). All top pulls together contribute at most \(O(1)\), by \(H\le 1/t\). For an outsider i at u,
\[
 S_{\rm new}\le F\big(S,\log u-2(\beta_i-\eta)_+\log t\big)
                         +O(1+\log\log(et)).                     \tag{4}
\]
Indeed the log multiplier is \(\log(1+h_i/m_0+c^{-1}u(1+\log u)^2h_i^2 e^{-S/r})\). This is the source of the ordering dependence. The prefix inequality remains
\[
             O(d)\ge(g-H)\mathbb E_0[N_Z(t)e^{-S_t}].
\]

### From the tape to periodic coverage

Take \(C>R_{\mu,r}+1\). On tapes costing at most \(Cd\) there are at most \(C_1d\) outsider events, \(C_1=C/\min w_i\). For any small fixed \(\zeta>0\) put mesh points \(x_j=\sqrt d+jh\le d\), \(t_j=\lfloor\exp(e^{x_j})\rfloor\). Use a finite \(\eta\)-net taken from profiles with \(a\le1-\zeta/4\), with \(\eta<\zeta/16\). At each mesh point and net point use (3). On the low-cost tapes \(N_Z(t_j)\ge t_j/2\), and \(g-H\ge g/2\). The probability there of \(S_{t_j}<(1-a-2\eta)\log t_j\) is \(O(d t_j^{-\eta})\). A union bound over the fixed net and \(O_h(d)\) points tends to zero.

Represent an outsider pull at u by \(s=\log\log(u\vee2)\), keeping order. For the inclusive load at \(x_j\), (4), homogeneity of F, and nonexpansiveness give a total remainder \(O(d(1+d)e^{-\sqrt d})=o(1)\) from additive terms and flooring. Replacing the witness exponents by any profile within the net radius costs at most \(4r\eta\) in load and \(\eta\) in a. Between mesh points the old terms lose at most \(rh\) in total by the sup norm bound. Hence, choosing \(\eta,h\) sufficiently small for \(\zeta,r\), we obtain
\[
              B_\beta(x-)\ge 1-a-\zeta\quad
                 (\sqrt d<x\le d,\ (a,\beta)\in\mathcal P).
\]
The final partial interval is included. Profiles excluded from the net already require at most \(\zeta/4\).

Move all events at or before \(\sqrt d\) to that endpoint in their original order. This increases each affected q. Discard events at d and repeat the interval periodically. The preceding copy supplies the left limit at the seam. The resulting list has approximate coverage everywhere, period \(L=d-\sqrt d\), and cost at most the original tape's cost.

### Repairing the deficit

Fix \(0<\epsilon<1/2,\ 0<\gamma_0<1/2\), and a large integer M. Set \(\delta=\gamma_0/(4r)\). Split one period into \(\lfloor L\rfloor\) equal bins of length in \([1,2]\). Mark bins with more than M events and also their successors cyclically. There are at most \(2C_1d/M\) marked bins. Assign bins as left-closed, right-open for counting events, and cover their interiors through their right endpoint's left limit.

Compress the period and times by \(1-\epsilon\). In every marked bin use the fixed interval construction above at cost \(O_{K,r}(1)\) per bin. For an unmarked original bin and \(x\) in it including its right endpoint from below, at most \(2M\) events lie in \([x-\delta,x)\). Write \(\gamma=1-a\ge\gamma_0\). At x the partial load from times strictly before \(x-\delta\) is at least
\[
          \gamma-\zeta-r\delta\ge \gamma_0/2
\]
for \(\zeta\le\gamma_0/4\), by applying approximate coverage at \(x-\delta\) then varying x. Compression multiplies that partial load by at least \(e^{\epsilon\delta}\). Propagating through the recent events preserves a gain of at least
\[
                \alpha^{2M}(e^{\epsilon\delta}-1)\gamma_0/2.
\]
Choose \(\zeta\) smaller than this fixed positive number. Inserting the marked-bin events only helps. For the remaining profiles \(\gamma<\gamma_0\), add a periodic all-label grid with spacing at most \(\log(1/\gamma_0)\), using the ceiling of compressed length divided by that spacing. One zero-exponent label supplies the required floor.

Thus with probability \(1-o(1)\) each low-cost tape yields an exactly feasible list at cost no more than its tape cost plus
\[
                 O_{K,r,C_1}(d/M+d/\log(1/\gamma_0)+1)
\]
over compressed length \((1-\epsilon)(d-\sqrt d)\). Higher-cost tapes already satisfy the resulting lower bound. Take expectations, pass to large T with parameters fixed, then send \(M\to\infty,\ \gamma_0,\epsilon\downarrow0\). This proves necessity.

## Upper bound

Choose a list arbitrarily near optimal. Unless it is empty, the distinct event times have a positive minimum cyclic spacing l. Compress time by \(1-\epsilon\) for small fixed \(\epsilon>0\). At every pre-event checkpoint all previous ages were at least l. The compression multiplies the load there by at least \(e^{\epsilon l}\). For a fixed profile the load decreases between events, so the same strengthened requirement holds everywhere. Add an all-label grid once per large integer multiple P of the new period. This guarantees a floor \(e^{-P}\). For an empty list simply use this grid. Combining the two bounds gives a positive absolute margin \(\rho\) in (2), at arbitrarily small extra cost. For example take \(\rho\le e^{-P}/2\) and \(\rho\le(e^{\epsilon l}-1)e^{-P}/2\) in the nonempty case.

Write \(x_n=\log\log n\). Uniformly for large n, if \(H\le C_0\log n/n,\ g>0,\ a_n=-\log g/\log n\le1\), then the actual clipped \(\beta(n)\) at n satisfy
\[
             B_{\beta(n)}(x_n-)\ge 1-a_n+\rho/2.                  \tag{5}
\]
Otherwise take a violating sequence and a convergent subsequence of the exponent tuples. Its limit is a profile. The \(2r\)-Lipschitz bound in \(\beta\) contradicts the margin at the same phases. For \(a_n>1\), the winning outsider changes by at least \(\min w_i\), so the added grid alone gives at least \(\rho/2\). These arguments also cover an empty profile set.

Take a dyadic \(N\in[\sqrt d,2\sqrt d)\) and \(D=\log N\). Before N play target top labels. Use dyadic epochs \([n,2n)\) starting at N. Truncate at T and do no tests at the end of an incomplete epoch. With a fixed list all the following instructions apply for sufficiently large horizons.

1. Discard events earlier than \(x_N-L_0\) with \(r e^{-L_0}<\rho/8\). Move remaining events earlier than \(x_N\) to \(x_N\) in their original order. Assign event s to the epoch containing \(\exp(e^s)\), with exact endpoint ties assigned to the epoch starting there. The number per epoch is bounded by a list-dependent constant. Equation (5) loses at most \(\rho/8\) for \(n>N\).
2. If there are events, split the epoch into that many disjoint nearly equal subintervals, one per event in order. In an interval of length m, use the first success of a fresh slot coin with probability \(6\log n/m\) for the probe. If none succeeds the test fails. A performed probe of i fails if \(|Y_i-\mu_i|>(\log n)/\sqrt n\). Cycle through Z on all other slots. Each top label receives at least \(c_K n\) observations.
3. For each top label in a complete epoch require both \(|\sum(Y-b)|\le D\) and \(\sum(Y-b)^2\le D\), using its selected observations. Decide only at epoch end. If any test failed, permanently restart the ordinary policy of MOMENTS on the remaining horizon.

### Target false alarms and restarts

The no-success probability in a reached interval is at most \(n^{-6}\). For a performed probe the marking rule has conditional probability at most \(C_{\rm list}\log n/n\) at each slot, independent of its current reward. The expected total number of failed readings under the target is at most \(C_{\rm list}Q/\log N\) by charging squared errors to the actual variance spend. Similarly, the sum of expectations of all realized top quadratic sums is at most Q. The sum of second moments of the signed top sums is at most Q by martingale orthogonality, setting observations to zero when not monitoring or not selecting that top label. Consequently the target probability of any alarm is \(O_{\rm list}(N^{-6}+Q/\log N+Q/D+Q/D^2)=o(1)\).

For a restart on an event of probability P, MOMENTS (4) with fixed \(s=\min(2,r)>1\), width and scale one, gives unconditional cost \(O_{K,r,Q}(P(1+d)+1)\). In particular it is \(o(d)\) at the target and \(O(1+d)\) uniformly. This bound integrates the actual suffix moment and does not require an unchanged conditional cap at a rare alarm.

### Top shifts under a reactive law

This step rules out a different family of profiles created by large conditional budgets. Fix a top label attaining H and \(\sigma=\mathrm{sign}(\nu_j-b)\) for \(H>0\). In a reached epoch use only that label's observations. With \(\lambda=1/2\),
\[
        \mathcal L=\prod \frac{1-\lambda\sigma(Y-b)}{1-\lambda H}
\]
has conditional mean one given epoch entry. Unselected slots supply factor one. Each selected factor has unit conditional expectation even after revealing the fresh choice. On passing both tests, \(\log(1-z)\ge-z-z^2\) for \(|z|\le1/2\) yields
\[
       \log\mathcal L\ge c_K nH/2-(\lambda+\lambda^2)D .
\]
Therefore the probability of reaching epoch n after its predecessor is bounded by
\[
            \min(1,\exp(CD-c nH))\qquad(n>N).                    \tag{6}
\]
Constants absorb the factor two from the preceding epoch. This bound has no dependence on the variance budget along surviving trajectories. Summing \(nH\) times (6) over dyadic n costs \(O_K(1+D)\), splitting at \(nH=2CD/c\). When \(H>C_0\log n/n\), (6) is at most \(n^{-4}\) for sufficiently large \(C_0\) since \(D\le\log n\).

### Outsider evidence

For a checkpoint n consider the chronological events assigned to earlier completed epochs. Let p be the probability of reaching a particular subinterval in epoch k and having passed all earlier probe tests. Require a successful coin and a passing reading to continue. Let \(p'\) be the continuation probability, also allowing later checks before the next interval to reduce it. The passing-history event A is measurable at subinterval start. If \(h_i>2\log k/\sqrt k\), then by bounded marking hazard and Hölder,
\[
 p'\le \min\left(p,\ \frac{C_{\rm list}\log k}{k h_i^2}
                          \mathbb E[{\bf1}_A V_{\rm interval}]\right)
      \le \min\left(p,\ \frac{C_{\rm list} Q\log k}{k h_i^2}p^\alpha\right).
\]
Here \(V_{\rm interval}\) sums actual maximum predictable variances. The comparison uses only real histories. Put \(S=-\log p\). Then
\[
    -\log p'\ge F(S,e^s-2\beta_i(n)\log n)-O_{\rm list,Q}(1+\log\log n).
\]
Indeed \(\log k=e^s+O(1)\) for the assigned time. If \(h_i\) is below the displayed cutoff, the positive part of the new input is already \(O(1+\log\log n)\), and a clipped exponent one contributes nothing. Zero continuation is harmless. Iteration, homogeneity, and nonexpansiveness give
\[
 -\log\Pr(\text{reach }n)
 \ge \left((1-a_n)_++3\rho/8\right)\log n
                            -O_{\rm list,Q}((1+\log\log n)^2)
\]
in the remaining case \(H\le C_0\log n/n,\ g>0\), by (5) and the startup truncation. There are only \(O_{\rm list}(1+\log\log n)\) completed events. Thus \(ng\Pr(\text{reach }n)\le n^{-\rho/4}\) for large n, summable over dyadic epochs.

Every pre-alarm top play costs at most \(g+2H\). Startup and the first epoch cost \(O(N)\). Equations (5)–(6) and the probe recursion pay for all further top plays uniformly. Probes cost at most one each uniformly and at most the list price times d plus a list-dependent constant at the target. The stages can approach the infimum slowly, since the number per period divided by its length is bounded by list price divided by the fixed \(\min w_i\). Horizon thresholds absorb the fixed endpoint constants, minimum interval lengths and survival errors before each next stage. This proves achievability.

## Two-site check

Take \(\mu=(b,b-w)\) and means \((b+H,b+q)\) in a compact rectangle inside the cube cut by \(H\ge(q_+)^p\), with \(p>1\) rational, \(H\ge0\), containing the target and the boundary for small positive q. Every profile has \(\beta=0\) and \(a\ge1/p\), with equality attained. The binding load is \(\gamma=1-1/p\). For this single label the load decays exponentially at unit rate between events and jumps from z to \(1+\alpha z\) since \(z\le r\). A feasible list has \(z\ge\gamma\) just before each event. The logarithm of its load then increases by at most \(\log(\alpha+1/\gamma)\) per event. Periodicity forces density at least its reciprocal, attained by constant spacing \(\log(\alpha+1/\gamma)\). Thus
\[
             R_{\mu,r}=\frac{w}{\log(2-1/r+1/(p-1))}.
\]
For \(p=2,\ r=2\) this is \(w/\log(5/2)\). With a fixed strict witness matching the top, the same scalar argument has \(\gamma=1\), recovering \(w/\log(2-1/r)\). As \(r\to\infty\) the cusp price tends to the independent-calendar answer. The proof for finite r uses \(\alpha>0\) and gives no uniform claim as r decreases to one.
