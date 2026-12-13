# A local price for the most recent proxy observation

## Working brief

At an interior target with a unique best arm, can strict and tie witnesses give different and both incorrect prices for exploration? Consider a challenger whose strict improvement by \(g\) forces a proxy to move at least \(g\), although the challenger can tie alone. Take independent calendar vectors, fixed means, a known finite positive variance cap, and require uniform \(O(\log\log T)\) regret across the class. Under alternatives moving toward the tie, only the latest proxy contributes to the binding test. This yields an exactly solvable interval of unequal costs. Alternating challenger and proxy is optimal precisely on this interval. A randomized dyadic implementation with one switch to a general fallback achieves the coefficient at the predesignated target. The unresolved question is simultaneous adaptation across targets. A decisive test is a class whose relevant tie face moves with the target and for which the policy cannot simply compare observations to a prespecified vector.

## Setting and result

Use the observation and variance model of [the structured analysis](STRUCTURED.md), with three arms numbered \(0,1,2\). The mean class is a compact convex subset of \((0,1)^3\) containing the target \(\mu\) in its interior. **No interior constant vector is required.** Assume

* \(\mu_0>\max(\mu_1,\mu_2)\), with \(w_i=\mu_0-\mu_i\) for \(i=1,2\).
* Arm 2 never wins, even in a tie, so \(\nu_2<\max(\nu_0,\nu_1)\) throughout the class. Whenever \(\nu_0=\mu_0\) and \(g=\nu_1-\mu_0>0\), we have \(\nu_2-\mu_2\ge g\).
* The class contains \((\mu_0,\mu_0,\mu_2)\) and at least one such strict witness with \(g>0\).

One explicit polytope takes \(\mu=(0.70,0.40,0.65)\), \(\nu_0\in[0.69,0.71]\), \(\nu_1\in[0.35,0.74]\), \(\nu_2\in[0.63,0.68]\), and \(\nu_1\le0.70+\nu_2-0.65\). Here \(w_2/w_1=1/6\), and arm 2 is always below arm 0.

Write \(d=\log\log T\). Policies may be designed for this target, but their supremum risk over the entire mean class and all admissible laws must be \(O(d)\). At the target take the worst risk over its admissible laws. Use natural logarithms and define
\[
 \lambda=(3+\sqrt5)/2,\qquad p=\tfrac12\log(2\lambda),\qquad q=p-\log 2,
 \qquad \delta=\log(\sqrt{10}/3).
\]
For
\[
 \frac{q-\delta}{p+\delta}\ \le\ \frac{w_2}{w_1}\ \le\ \frac{q+\delta}{p-\delta}
 \qquad (0.0930848\ldots\text{ through }0.2416685\ldots),
\]
the sharp local regret coefficient is
\[
   \boxed{\displaystyle C_{\rm loc}=\frac{w_1+w_2}{\log\lambda}.}
\]
Every uniform policy sequence has at least this liminf, already at the deterministic target law. The policy below attains this limsup uniformly over laws at the target. The strict support family consists of \(\{1,2\}\), giving \(w_2/\log2\). Including ties reduces the family to \(\{1\}\), giving \(w_1/\log2\). The local coefficient lies strictly between them. This is a pointwise result and does not contradict a worst-case theorem using nearby nulls.

## The deterministic profile and its exact alternating interval

Use the clock \(x=\log\log t\). Call a label 1 probe A and a label 2 probe B. For an event \(s\le x\) set \(r_s=e^{s-x}\). At every \(x\), including left limits, impose
\[
 \sum_{A} r_s+\sum_{B}(r_s-2a)_+\ge1-a\qquad(0\le a\le1).
\]
For \(b=\max_B r_s\), zero when absent, the minimum of \(a+\sum_B(r_s-2a)_+\) is \(b/2\). Indeed, the largest term alone gives the lower bound and \(a=b/2\) attains it. Thus the condition is exactly
\[
                  \sum_A r_s+\tfrac12\max_B r_s\ge1.              \tag{1}
\]
Accumulating all B events would give the wrong constraint.

Put \(y=e^x\) and \(X=(\sum_A e^s,\tfrac12\max_B e^s)^\top\). At an event we need \(y\le X_1+X_2\) just before it. The post-event state is bounded componentwise by \(MX\) or \(NX\), with equality at the latest feasible instant, where
\[
            M=\begin{pmatrix}2&1\\0&1\end{pmatrix},
   \qquad N=\begin{pmatrix}1&0\\1/2&1/2\end{pmatrix}=M^\top/2.
\]
Earlier events never improve the future state for a fixed word. A feasible history satisfies \(0\le X_2\le X_1\) since \(X_2\le y/2\). The same cone is invariant under both matrices.

For any product \(W\) with n copies of M and m copies of N,
\[
           \log\|W\|_2\le np+mq-\delta|n-m|+O(1).                \tag{2}
\]
Below, we prove the sharp penalty. For a shorter proof on the subinterval \([0.136025,0.190550]\), group successive letters into pairs, leaving at most one single. At least \((|n-m|-1)/2\) pairs are equal-letter pairs. Each such pair loses \(2p-\log\|M^2\|_2\) against the product of individual norms by transposition and scaling. Here \(\|M^2\|_2=\sqrt{13+3\sqrt{17}}\). This proves (2) with the smaller penalty \(p-\tfrac12\log\|M^2\|_2\).

In the claimed interval, setting \(D=(p+q)/(w_1+w_2)\) gives
\[
           np+mq-\delta |n-m|\le D(nw_1+mw_2).
\]
This follows by decomposing into paired letters, then pricing the excess letters at \(p-\delta\) or \(q-\delta\). Hence sustaining any long clock interval from finite initial state has asymptotic cost at least \(1/D\) per unit. For a periodic history take the state including the infinite past and repeat the period arbitrarily many times.

The matching schedule is A at \(k\log\lambda\), B at \(k\log\lambda+\log2\), for integer k. Just before A the left side of (1) equals \(1/(\lambda-1)+1/\lambda=1\). Just before B it equals \(\lambda/[2(\lambda-1)]+1/(2\lambda)=1\). Between jumps it decreases. This proves optimality.

### Proof of the sharp penalty and endpoints

Let \(\sigma=\sqrt{2\lambda}\), \(U=M/\sigma\), and take positive unit right and left singular vectors \(v,u\) for the largest singular value 1 of U. Their slopes are \((\sqrt5-1)/2\) and \(\sqrt5-2\), respectively. Write \(c=u^\top v=3/\sqrt{10}\), and \(h=1/\lambda\) for the other singular value. On the cone define three linear forms
\[
      f(X)=v^\top X,\qquad j(X)=c u^\top X,\qquad
      k(X)=v^\top U X/c,\qquad F=\max(f,j,k).
\]
For \(P=U/c\) we have \(fP=k\), \(jP=f\), and \(kP\le k\). For the last inequality, \(v^\top U Z\le c v^\top Z\) whenever the slope of Z is at most the slope of v. The linear difference is zero at v and has negative first coefficient since \(2/\sigma<c\). Apply this with \(Z=UX\), whose slope is at most \(1/3\).

For \(R=cU^\top\), \(fR=j\), \(jR\le j\), and \(kR=(1-h^2)j+h^2 f\). The middle inequality follows from \(cUu\le u\) componentwise, using \(c\sqrt5/\sigma<1\). The last identity follows by spectral decomposition of \(UU^\top\). Thus P and R both preserve the cone and never increase F. As F is comparable to Euclidean norm there, products of U and \(U^\top\) are bounded there by a constant times \(c^{n-m}\). Reflection by
\[
               2^{-1/2}\begin{pmatrix}1&1\\1&-1\end{pmatrix}
\]
preserves the cone and conjugates U to \(U^\top\), giving also the bound with \(m-n\). The cone spans the plane, so the same estimates up to a constant apply to the matrix norm. Restoring the scales proves (2).

The interval is maximal for the alternating schedule. For one excess M after k alternating pairs, the normalized product \(U(U^\top U)^k\) tends to \(uv^\top\), with spectral radius c. The transposed construction gives the other endpoint. Thus the unnormalized products have log spectral radius \(k(p+q)+p-\delta+o(1)\) or \(k(p+q)+q-\delta+o(1)\). Outside the interval, one of these improves strictly on D per cost for all sufficiently large k. To implement such a mixed word, take its positive Perron ray in the invariant cone, execute every event at equality, and repeat at a multiplicatively rescaled state. The new y increases at every event because the ray is in the strict cone, the entire period scales by its spectral radius, and backwards repetition produces the required infinite past. The same truncation and compression used below implement any such fixed mixed period, using finitely many initial A events depending on the word.

## Lower bound from approaching the tie

By interpolation with a strict witness, the means \(\nu(g)=(\mu_0,\mu_0+g,\mu_2+\kappa g)\) are feasible for \(0<g\le g_0\), with fixed \(\kappa\ge1\). Reduce \(g_0\) so arm 1 wins throughout. Make target observations deterministic. In an alternative, for each coordinate with shift \(z=\nu_i-\mu_i>0\), return \(\mu_i\) with probability
\[
     P_u(z)=(1+z/\eta+z^2 H_u/b)^{-1},\qquad
     H_u=(1+u)(1+\log(1+u))^2,
\]
and otherwise return \(\nu_i+zP_u(z)/(1-P_u(z))\). Choose \(\eta>0\) within the uniform margin to 1 and \(b>0\) with \(b\sum_u H_u^{-1}\le Q\). The shift above \(\nu_i\) is at most \(\eta\), and variance at most \(b/H_u\). Leave arm 0 unchanged. Use independent vectors over time.

On the target path let \(L_g(t)\) sum the observed \(-\log P_u(z)\) through t, zero for arm 0. The identical history event, conditional on the learner's private tape, yields
\[
           O(d)\ge g\,\mathbb E_\mu[N_0(t)e^{-L_g(t)}].
\]
Fix \(0<\epsilon<1/20\). Take checkpoints \(x_j=\sqrt d+j\epsilon\le d\), \(t_j=\lfloor\exp(e^{x_j})\rfloor\), and for each take alternatives \(g=g_0t_j^{-a}\) at grid points \(a=0,\epsilon,2\epsilon,\ldots\) through the first point at or above \(1/2\). With probability \(1-o(1)\) on the target path there are at most \(d^2\) off-top pulls overall, and simultaneously
\[
                      L_g(t_j)\ge (1-a-\epsilon)\log t_j.
\]
Indeed, use Markov for counts, then \(N_0(t_j)\ge t_j/2\) and the displayed risk bound to control each violation by \(O(d\,t_j^{-\epsilon})\).

An A pull at u costs at most \(\log u+O(1+d)\) in log loss. A B pull costs at most \((\log u-2a\log t_j)_++O(1+d)\). Choose the grid point rounding **up** half the last B's \(\log u/\log t_j\), or zero if absent. All B positive parts then vanish. On this common high-probability event,
\[
          \sum_{A,u\le t_j}\log u+\tfrac12\max_{B,u\le t_j}\log u
             \ge (1-2\epsilon)\log t_j-O(d^3).
\]
Set \(y=\log u\). Monotonicity between checkpoints gives coverage at least \((1-4\epsilon)y\) through the final time, including left limits after the first checkpoint, using the preceding checkpoint when necessary.

At the first checkpoint \(\|X\|\le 2d^2 e^{\sqrt d}\). Each subsequent update is bounded componentwise by its matrix multiplied by \((1-4\epsilon)^{-1}\). Estimate (2) is valid on the whole plane, including initial states outside the cone. At the end \(X_1+X_2\ge(1-4\epsilon)e^d\), hence
\[
     d-\sqrt d-O(\log d)\le
        \left(D+\frac{-\log(1-4\epsilon)}{\min(w_1,w_2)}\right)
          (nw_1+mw_2).
\]
Take expectations on the good event and send \(T\to\infty\), then \(\epsilon\downarrow0\).

## A single-switch policy

Choose \(\varepsilon_0>0\) with \(\mu\pm\varepsilon_0 e_0\) in the class and \(\eta_0=1/[2(1+w_1/\varepsilon_0)]\). At another mean, if \(g=\nu_1-\nu_0>0\) and \(|\nu_0-\mu_0|\le\eta_0 g\), then
\[
           \nu_1-\mu_1\ge w_1,\qquad \nu_2-\mu_2\ge g/2.            \tag{3}
\]
Indeed mix \(\nu\) with the appropriate point \(\mu\pm\varepsilon_0e_0\) to restore coordinate 0. The ratio of the added weight to the retained weight is \(|\nu_0-\mu_0|/\varepsilon_0\). The mixed challenger exceeds \(\mu_0\) since \(\nu_1-\mu_0-w_1|\nu_0-\mu_0|/\varepsilon_0\ge g/2\). Apply the slice constraint and divide by the retained weight.

For large T let N be a power of two in \([\sqrt d,2\sqrt d)\), \(H=\log d\), \(b_d=1-1/\sqrt{\log d}\). Play arm 0 before N. Divide time into dyadic epochs \([n,2n)\), \(n=N,2N,4N,\ldots\). For \(k\ge0\), schedule A at nominal log time \(Y_k=(\log N)\lambda^{k b_d}\) and B at \(2^{b_d}Y_k\). Assign each to the epoch with \(\log n\le Y<\log(2n)\). Add two extra A probes at the first epoch. For large T distinct nominal times occupy distinct epochs.

* For each epoch with probes, split it into as many nearly equal subintervals as probes and take one independent uniform slot per subinterval. Probe the indicated label. Treat \(|Y_{ti}-\mu_i|>H/\sqrt n\) as a conflict.
* Play 0 on all other slots. At epoch end treat absolute difference of the arm 0 average from \(\mu_0\) above \(H/n\) as a conflict.
* On the first conflict restart a general uniform \(O(d)\) policy on the remaining suffix, with the original cap. It is sufficient to switch at the epoch end. Truncate the last epoch at T, generating its nominal slots in advance. Skip the arm-0 average and conflict decision on a truncated final epoch.

Under the target, the probability of any conflict is \(O(Q/H^2)\). To see this, generate potential probes even after a would-be switch. For a probe, average Chebyshev over its subinterval. The error probability is at most a constant times that subinterval's variance budget divided by \(H^2\). Conditional on the probe locations, the arm 0 average has variance at most the epoch budget divided by \((n-3)^2\). Sum over disjoint epochs. Independence of future vectors makes the expected fallback contribution \(o(d)\). The scheduled cost at the target is at most \((w_1+w_2)d/(b_d\log\lambda)+O(1)\).

For uniformity, the startup through the first epoch costs \(O(N)\), and all probes and any fallback cost \(O(d)\). Ordinary play incurs zero regret unless \(g>0\). If \(|\nu_0-\mu_0|>\eta_0g\), then the chance of still monitoring in epoch \([n,2n)\) is at most \(C Q/(ng)^2\) once \(ng\ge4H/\eta_0\), using the preceding epoch's 0 average. Summing \(ng\) times the appropriate probability over dyadic epochs gives \(O(H+Q/H)\).

In the other case (3) holds. The probability of passing one A test at nominal time Y is at most \(C e^{-Y}\) by averaged Chebyshev and \(H/\sqrt N=o(1)\). For B it is at most \(\min(1,CH^2e^{-Y}/g^2)\), by splitting on whether the threshold is at most \(g/4\). The potential probes in disjoint subintervals are independent. Taking **only the latest completed B**, and all completed A probes counted with multiplicity, gives
\[
 g\,\Pr(\text{still monitoring at }n)
 \le CH\, C^{m_A}\exp\left(-\sum_A Y-\tfrac12\max_B Y\right),
\]
using \(g\min(1,z/g^2)\le\sqrt z\). For absent B take its maximum to be zero.

At \(y=\log n\) these completed probes are exactly the nominal events strictly before y. Their left-limit coverage obeys
\[
           \sum_A Y+\tfrac12\max_B Y\ge
               (1+c_0(1-b_d))\log n
\]
for an absolute \(c_0>0\) after the first epoch. Indeed compress the full infinite schedule, dilating the origin to \(\log N\) in y. Every normalized contribution r becomes \(r^{b_d}\), with at least one A term in \([\lambda^{-2},\lambda^{-1}]\) before compression. Its increase alone is at least \(\lambda^{-2}\log\lambda\,(1-b_d)\). The omitted negative-index A sum and half-maximum B together cost at most \((\log N)[1/(\lambda^{b_d}-1)+(2/\lambda)^{b_d}/2]\le2\log N\) for large T, covered by the extra A probes.

Finally \(m_A=O(1+\log\log n)\). The sum of epoch regrets is bounded by the sum over \(j\ge\log_2 N\) of \(C H(1+j)^C\exp(-c' j/\sqrt{\log d})\), which tends to zero because \(\log N\asymp\log d\). This proves the uniform requirement as well as the local coefficient. For a different fixed mixed period only the constants in the compression estimate, initialization and event counts change.

No practical comparison with a finite-horizon baseline is implied. The ordinary play and probes require no optimization oracle. The only black box is the fallback after a failed target check.
