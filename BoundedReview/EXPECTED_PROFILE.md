# Target prices under an expected predictable variance cap

## Working brief

**Question.** Does the cheapest set meeting all fixed strict alternatives give the sharp target cost when only expected variance is bounded?

**Assumptions.** Bounded rewards, fixed conditional means, a law reacting to public history before the fresh action draw, fixed K and fixed \(Q>0\). The mean class is compact semialgebraic inside the open cube. A policy can favor a prescribed target but must have uniform \(O(\log T/\log\log T)\) expected regret.

**Evidence.** In a three-site polytope, every strict alternative changes the same cheap proxy. Its change can be as small as the improvement g, so the probability of hiding it costs a factor \(1/g^2\). The exact target price is \(10/3\) times the cheapest hitting price.

**Obstacle.** Likelihood errors can accumulate on a path with many inspections. Independently treating each checkpoint can also spend the expected variance cap many times in an upper bound.

**Decisive test.** A one-sided counting argument isolates dense intervals in the converse. For the policy, assign each calendar checkpoint to one earlier effective probe and charge only the last assigned checkpoint up to a geometric factor. The resulting deterministic constraint uses the age of the latest probe of each label.

## Model and price

Use [MOMENT_LOWER](MOMENT_LOWER.md) at \(r=1\). Given past public actions and observations, the vector \(Y_u\in[0,1]^K\) has conditional mean \(\nu\) and is independent of the fresh action. Write \(v_u=\max_i\operatorname{Var}(Y_{ui}\mid\mathcal H_{u-1})\). Require \(\mathbb E\sum_{u\le T}v_u\le Q\) under the interaction. Let \(\mathcal M\subset(0,1)^K\) be compact semialgebraic, \(K,Q\) fixed and positive, and \(T\) known. Put
\[
           L=\log T,\qquad d=\log L,\qquad M=L/d.
\]
At the prescribed \(\mu\in\mathcal M\), write b for its best value, Z for the top labels, \(J\) for the others, and \(w_i=b-\mu_i\) for \(i\in J\). If J is empty, the target cost is zero. Otherwise put
\[
 H=\max_{j\in Z}|\nu_j-b|,\quad
 g=(\max_{i\in J}\nu_i-b)_+,\quad h_i=|\nu_i-\mu_i|\quad(i\in J).
\]

Use all limit points along **real** \(L\to\infty\) and means in \(\mathcal M\) with \(H=0,\ g>0\) of
\[
     \gamma=-\frac{\log g}{\log L},\qquad
     \beta_i=-\frac{\log h_i}{\log L}.
\]
Allow \(\beta_i=+\infty\) and retain only finite \(\gamma\). Call the resulting set \(\mathcal P\). A zero change gives \(+\infty\). Every profile has a zero-exponent label, since a winning outsider moves by at least \(w_{\min}=\min_{i\in J}w_i\). A diagonal subsequence gives closedness on bounded \(\gamma\) ranges in the extended product topology. Crucially,
\[
      (\gamma,\beta)\in\mathcal P\quad\Longrightarrow\quad
      (c\gamma,c\beta)\in\mathcal P\quad(c>0),                     \tag{1}
\]
by using \(L^{1/c}\) in place of L.

Use the calendar coordinate \(x=(\log t)/d\). For a periodic list of events \((s,i)\) of positive period and finite count per period let \(a_i(x)\) be the age \(x-s\) of the latest i strictly before x, with \(+\infty\) for a missing label. The price \(R_{\mu,1}\) is the infimum cost per unit time at prices \(w_i\) subject to
\[
       \boxed{\quad \min_{i\in J}\{a_i(x)+2\beta_i\}\le1+\gamma
            \qquad(x\in\mathbb R,\;(\gamma,\beta)\in\mathcal P).\quad}      \tag{2}
\]
Thus left limits must pass. An all-label grid of spacing one suffices. An empty profile set costs zero.

**Theorem.** Among sequences with uniform worst-case expected cumulative mean gap \(O(M)\), each sequence satisfies
\[
               \liminf_T\mathbb E_{\mu,\mathrm{det}}R_T/M\ge R_{\mu,1}.
\]
Some one sequence satisfies
\[
               \limsup_T\ \sup_{\mathrm{laws\ at\ }\mu}
                      \mathbb E R_T/M\le R_{\mu,1}.
\]
The upper proof invokes the cap-independent policy in [MOMENTS](MOMENTS.md) at \(r=1\) for alarms. This is a target-specific statement.

For each fixed strict alternative matching Z, (2) requires every unit interval to hit its support. In particular the integral hitting price of those supports is a lower bound by integrating over one period. The last section gives a strict separation.

## Two uses of semialgebraicity

* For any fixed profile and finite clip \(B>0\) write \(\bar\beta_i=\min(B,\beta_i)\). For any \(\eta>0\) and every sufficiently large L there is a witness in \(\mathcal M\) with
\[
          H=0,\qquad g\ge L^{-\gamma-\eta},\qquad
          h_i\le L^{-(\bar\beta_i-\eta)_+}.                       \tag{3}
\]
Choose rational exponents strictly between the relaxed and limiting exponents in nontrivial inequalities. The projection onto \(L>1\) is semialgebraic by the projection theorem used in [PROFILE](PROFILE.md). It is unbounded by a realizing sequence, hence contains a final interval. Only finitely many fixed profiles at a time are needed.
* There are constants \(C,\lambda>0\) with
\[
    \operatorname{dist}_\infty(\nu,\mathcal M\cap\{H=0\})
                       \le C H^\lambda .                          \tag{4}
\]
For a short proof let \(f(z)\) be the maximum of this distance over \(H\le z\) in the class. Compactness gives \(f(z)\to0\) as \(z\downarrow0\), and its graph is semialgebraic by projection. The graph has empty interior, so at each point one of finitely many nonzero polynomials in a sign description vanishes. Their product P vanishes on the graph. Divide out the largest power of z common to all terms. Then \(P(0,y)\) is a nonzero polynomial vanishing at zero, and \(|P(0,y)|\ge c y^m\) near zero for \(y\ge0\) and some positive integer m. Since \(|P(z,y)-P(0,y)|\le C'z\) on a fixed small rectangle, \(f(z)\le C''z^{1/m}\). Extend to the remaining compact range by enlarging the constant. This proves (4).

## Converse

Fix \(A\ge2\), \(B=2A+3\), and \(0<\delta<1/2\). Let \(\eta>0\) satisfy \(20(A+3)\eta<\delta\). Take a finite sup-norm \(\eta\)-net of profiles with \(\gamma\le2A\) after clipping each \(\beta_i\) at B. Choose a realizing profile at each net point and use (3). Restrict to deterministic-target tapes of cost at most \(C M\) for \(C>R_{\mu,1}+1\). Such tapes have \(O(M)\) outsider events. A pull at u has event coordinate \(s=(\log u)/d\).

### Checkpoint law

Start mesh points at \(x_0=4(A+3)\), step \(\eta\), and include each start \(x<M\), with checkpoint \(t=\lfloor e^{xd}\rfloor\). For a witness and a checkpoint use the transcript-matching law of MOMENT_LOWER. On a matching public prefix through \(u-1\), let \(P_{u-1}\) be its product of copying probabilities, initially one. Give each changed coordinate at slot \(u\le t\) the variance allowance
\[
             v=\frac{c}{u(1+\log(t/u))^2 P_{u-1}} .
\]
For a shift of magnitude h return the reference value with probability \(p=(1+h/m_0+h^2/v)^{-1}\), where \(m_0>0\) separates the class from the cube faces. Otherwise return the unique adjusted value giving the true mean. Its distance to the mean is \(ph/(1-p)\le m_0\), and variance is \(ph^2/(1-p)\le v\). Use deterministic common values on unchanged labels. Multiply P by the observed coordinate's p on a match. Use deterministic true means after any mismatch or after t.

Conditioning on the learner tape and multiplying prefix probabilities gives the matched-transcript identity \(\mathbb E_{\rm alt}[{\bf1}_{E_u}f]=\mathbb E_0[P_u f]\). Here \(E_u\) means a match through u and f is a function of the prefix. Thus \(\mathbb E_{\rm alt}v_u\le c/[u(1+\log(t/u))^2]\). These weights sum to at most \(4c\) by harmonic summation in unit bins of \(\log(t/u)\). Take \(c\le Q/4\), giving the cap under every policy.

Write \(S=-\log P\). Top pulls do not change S. At any outsider event,
\[
 S_{\rm new}\le\max\{S+C_0,\;\log u-2(\bar\beta_i-\eta)_+d+
                       2\log(1+\log(t/u))+C_0\},                 \tag{5}
\]
with fixed \(C_0>0\) by the displayed p and (3). On low-cost tapes at least \(t/2\) top pulls occur by t. Hence \(O(M)\ge g\,\mathbb E_0[N_Z(t)e^{-S_t}]\) gives
\[
 \Pr_0(\text{low cost and } S_t/d<x-1-\gamma-2\eta)
                      =O(M e^{-(1+\eta)d})=o(1).                 \tag{6}
\]
This is uniform at each mesh point. Union over the fixed net, then sum in expectation over the \(O_\eta(M)\) mesh starts. The expected number of failed starts on low-cost tapes is \(o(M)\). A simultaneous high-probability guarantee at all starts is unnecessary.

### Accounting for clusters

On a low-cost tape write \(N[y,x]\) for the number of outsider events in \([y,x]\). Mark any mesh start x for which
\[
            C_0 N[y,x]>\eta d(1+x-y)\quad\text{for some }0\le y\le x .
\]
There are \(O_\eta(M/d)\) marked starts. Indeed take the rightmost marked start, select one offending interval ending there, discard all marked starts in that interval, and repeat. The intervals are disjoint. Each removes at most \((1+x-y)/\eta\) mesh points, paid by its count times \(C_0/(\eta^2d)\).

At an unmarked, unfailed start unroll (5). The additive \(C_0\) terms following an event at s, including that event, cost at most \(\eta d(1+x-s)\). Moreover
\[
         2\log(1+d(x-s))/d\le\eta(1+x-s)
\]
uniformly for large d, using \(\log(1+dy)\le\log(1+d)+y\) for \(y\ge0\). Thus
\[
 S_t/d\le\max\big\{\eta(1+x),\
       \max_{(s,i):s\le x}\big[s-2\bar\beta_i+4\eta+2\eta(x-s)\big]\big\}.
\]
The first branch is too small for (6)'s success threshold since \(x\ge x_0\). For some event,
\[
          (1-2\eta)(x-s)+2\bar\beta_i\le1+\gamma+6\eta.
\]
In particular \(x-s\le4(A+1)\). Moving to any profile represented by that net point and to any point through the next mesh point's left limit costs at most another \(4\eta\) on the two sides combined. The clipping at B cannot bind on a witnessing label. Therefore throughout the interval after the start, through the right endpoint from below, (2) holds to additive \(\delta\) for all \(\gamma\le2A\).

At each failed or marked start insert every label once. The expected extra cost on low-cost tapes is \(o(M)\) and the interval is covered by a zero-exponent label. Cover the last partial interval the same way. Move all events before \(x_0\) to \(x_0\), discard any exactly at M, and repeat the resulting interval periodically. This preserves approximate coverage, including the seam by the preceding period.

### Exact repair

Compress the period and all coordinates by \(1/(1+\delta)\). For any desired profile with \(\gamma\le A\), apply approximate coverage to \(((1+\delta)\gamma,(1+\delta)\beta)\), permissible by (1), then divide the inequality by \(1+\delta\). This gives (2) exactly. For \(\gamma>A\) add all labels on a grid of spacing at most A using the ceiling of compressed period divided by A. The extra cost is \(O_K(M/A+1)\).

Therefore each low-cost tape plus corrections pays at least \(R_{\mu,1}(M-x_0)/(1+\delta)\). The high-cost tapes already pay this. Take expectations, divide by M, then let \(T\to\infty,\ \delta\downarrow0,\ A\to\infty\). This proves the lower bound.

## Achievability

### A restart observation

For any fresh policy with uniform cost \((C+o_q(1))M\) at each fixed cap q and with both the policy and C independent of q, a restart of probability P costs at most
\[
                         (CP+o(1))M                              \tag{7}
\]
unconditionally. For fixed \(\epsilon>0\) let \(b'=\max(P,\epsilon)\). Mix the conditional suffix following a restart, padded to T slots by deterministic vectors of the same mean, with probability \(P/b'\), and use deterministic truth otherwise. The fresh policy uses the same nominal horizon T in all branches. Forgetting the hidden branch, stopping history, and suffix length keeps the conditional mean fixed. The maximum conditional variance is at most the conditional expectation of the hidden maximum, since all component means agree. Fresh actions are independent given the virtual past. Thus the virtual law has expected variance spend at most \(Q/b'\le Q/\epsilon\). Its regret dominates the actual unconditional restart cost divided by \(b'\). Apply the policy guarantee at fixed \(Q/\epsilon\), then send \(\epsilon\downarrow0\). The case P zero is trivial. The first regime of MOMENTS at \(r=1\) is such a policy with \(C=K-1\). Only the first-moment version is used here.

### A uniform margin

Take a near-optimal periodic list and compress time by \(c=1-\epsilon\), with \(0<\epsilon<1/2\). For each desired profile apply the original coverage to \((\gamma/c,\beta/c)\), then multiply by c. This gives (2) with right side \(c+\gamma\). Add all labels once per sufficiently large integer multiple P of the compressed period, at arbitrarily small additional cost. Use any such grid if the original list is empty.

For \(n\ge \exp(d^2)\) put \(x_n=\log n/d\). Suppose
\[
        H\le C_1\log n/n,\qquad g>0,\qquad
        \gamma_n=-\log g/d,\quad \beta_{i,n}=-\log h_i/d .
\]
For sufficiently large T, uniformly over such n and truths, there is a label i and an earlier event s with
\[
          x_n-s+2\beta_{i,n}\le1+\gamma_n-\epsilon/2,\qquad
          \beta_{i,n}\le P+2 .                                   \tag{8}
\]
If \(\gamma_n>P\), use the grid and a winning outsider, whose exponent is \(O(1/d)\). Otherwise a violating sequence has a converging subsequence of actual exponents in \([0,P]\times[0,\infty]^J\). By (4), the truth is at distance smaller than every inverse power of L from a mean with \(H=0\), since \(\log n/n\le d^2 e^{-d^2}\) in this range. The improvement is at least \(L^{-P}\). Perturbing to that mean preserves every limiting exponent, including infinity, and positivity of g. Thus the limit is a profile. For this limit, the compressed inequality supplies a label with finite exponent at most \((1+P)/2\) at each of the same phases. With finitely many labels the positive margin transfers to (8), a contradiction.

### Policy

Take a dyadic \(N\in[d^6,2d^6)\) and a dyadic \(n_0\in[\exp(d^2),2\exp(d^2))\). Put \(D=\log N\). Play target top labels before N. Use dyadic epochs \([k,2k)\) starting at N with tests only at complete epoch ends, truncating at T.

1. Before \(n_0\) plan one probe of each outsider per epoch. From \(n_0\) on, use the fixed list with nominal calendar times \(\exp(ds)\). At \(x_{n_0}\) retain the latest earlier event of each present label and move it to \(x_{n_0}\), then keep all later events. This can only improve (8) for \(n>n_0\). Assign each event to the epoch containing its nominal time, with endpoint ties assigned to the epoch starting there. The number in one epoch is bounded by a list-dependent constant.
2. For each planned probe use its own nearly equal disjoint subinterval of length m in that epoch. Probe at the first success of fresh coins of probability \(6d/m\) on its slots. Failure to obtain a probe is a conflict. A performed probe of i conflicts if \(|Y_i-\mu_i|>d/\sqrt k\). Cycle through Z on other slots.
3. On each top label require \(|\sum(Y-b)|\le D\) and \(\sum(Y-b)^2\le D\) on its observations for that epoch. On any conflict switch permanently at epoch end to the fresh cap-independent policy of (7).

The early probes cost \(O_K(d^2)=o(M)\). The later probes have deterministic target price bound equal to the list rate times M plus a fixed list constant. Their number is \(O_{\rm list}(M)\).

### Alarms and top movement

At the target the no-success probability is at most \(e^{-6d}\) per reached interval. The fresh marking hazard is bounded by \(C_{\rm list}d/k\). Charging squared probe errors to actual predictable variance gives total failed-reading probability at most \(C_{\rm list}Q/d\). The sum across monitored epochs and top labels of expected sums of squares is at most Q, as is the sum of second moments of their signed sums by martingale orthogonality. Thus the target alarm probability is \(O_{\rm list}(M e^{-6d}+Q/d+Q/D+Q/D^2)=o(1)\). Apply (7) at every truth. This costs \(o(M)\) at the target and \(O(M)\) uniformly.

The top test also gives, for \(n>N\),
\[
            \Pr(\text{reach epoch }n)\le \min(1,e^{C D-c' nH}) .  \tag{9}
\]
Indeed, in the preceding epoch select for analysis a top label attaining H, with signed shift \(\sigma H\), \(\sigma=\pm1\). Its product of factors \((1-\sigma(Y-b)/2)/(1-H/2)\) has conditional expectation one at entry, with factor one on unselected slots. On passing, its log is at least \(c'nH-CD\) by \(\log(1-z)\ge-z-z^2\) for \(|z|\le1/2\) and at least a fixed fraction of n observations. Markov gives (9). The total expected H charge over dyadic n is \(O(1+D)\). When \(H>C_1\log n/n\), (9) is at most \(n^{-4}\) for large enough \(C_1\), sufficient also for the g charge.

### Paying for the improvement g

Each top play costs at most \(g+2H\). The startup and first epoch cost \(O(N)=o(M)\). For any probe of label i in epoch k with \(h_i>2d/\sqrt k\), an event requiring it to be performed and to pass has probability at most
\[
            \frac{C_{\rm list}d}{k h_i^2}\ q_j,\qquad
            q_j=\mathbb E\sum_{u\text{ in its interval}} v_u .     \tag{10}
\]
This follows from the fresh marking hazard and the necessary error of at least \(h_i/2\). Use the actual law even on histories with an earlier alarm. The intervals are deterministic and disjoint, so \(\sum_j q_j\le Q\).

For \(N<n\le n_0\) and \(g>0\), the previous epoch contains a probe of a winning outsider with \(h_i\ge w_{\min}\). Formula (10) controls reach probability. The sum of \(ng\) times this bound is \(O_{\rm list}(dQ)\) since each previous probe is charged at most once. For \(n>n_0\) we need only consider the small-H regime of (8), by (9). Assign n to one witnessing earlier event \(j=(s,i)\) there, in epoch k. All these events are completed before n. We have \(h_i\ge L^{-(P+2)}>2d/\sqrt k\) since \(k\ge n_0\), and
\[
                   \frac{ng}{k h_i^2}\le 2L^{1-\epsilon/2}          \tag{11}
\]
by (8) and the dyadic assignment. If several n are assigned to the same j, their sum is at most twice the largest. Apply (11) at that largest assigned n. By (10) the full remaining g charge is at most
\[
          C_{\rm list}\, d L^{1-\epsilon/2}\sum_j q_j=o(M).
\]
The disjoint variance accounting here is essential. Bounding each q by Q before summing would lose the price.

This proves the desired uniform and target bounds for fixed lists. Approach the infimum and send the compression and grid costs to zero in stages, making each horizon threshold large enough to absorb all list-dependent constants and errors. The count rate remains bounded by the list price divided by \(w_{\min}\). This gives one sequence and proves the theorem.

## A sharp separation from integral hitting

Take \(b=1/2,\ w=1/16,\ 0<q<w\) and the convex hull of
\[
      \mu=(b,b-4w,b-w),\qquad (b,b,b-w),\qquad (b,b+q,b-w+q).
\]
Call the two outsiders A and B. Only A can exceed b. Every strict alternative moves both and \(h_B\ge g\), with equality along the edge between the last two vertices. Hence integral hitting costs w. The strongest profiles are precisely \(\beta_A=0,\ \beta_B=\gamma\) for \(\gamma\ge0\). At ages \(a,b'\) the profile condition is
\[
       \min(a,b'+2\gamma)\le 1+\gamma\quad(\gamma\ge0),
       \qquad\text{equivalently}\qquad a\le1\ \text{or}\ a+b'\le2 .
\]
Indeed when \(a>1\), test all \(0\le\gamma<a-1\) and pass to the upper limit.

Between successive A events, the first unit of length is free of B requirements. A B event at time u since the previous A extends coverage at most to \(1+u/2\). No earlier-than-A event can cover beyond one. By induction m B events in the interval permit length at most \(2-2^{-m}\), attained by using them successively at \(1,3/2,7/4,\ldots\). A schedule without A cannot cover all profiles. Charging the starting A and all B events in each half-open A interval gives
\[
             R_{\mu,1}=\min_{m\ge0}\frac{(4+m)w}{2-2^{-m}}
                   =\frac{10}{3}w=\frac5{24}.
\]
The minimum occurs at \(m=1\), checked directly for \(m=0,1,2\), with \(m\ge3\) giving more than \(7w/2\). The optimal period \(3/2\) has one A at its start and one B at time one. Each fixed strict witness alone would have suggested the cheaper B every unit. The shrinking proxy signal changes the leading coefficient.
