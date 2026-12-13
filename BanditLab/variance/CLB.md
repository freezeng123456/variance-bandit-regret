# Lower bounds for smooth objectives with changing noise

Use the fixed smooth manifold, Matérn norm and finite-cloud benchmark of the queue proof. The assertion concerns worst-case clouds of \(N\ge2\) distinct sites, or all points of the continuous box or manifold with \(N=\infty\). For a supplied cloud the maximum is taken over that cloud. A specified cluster of sites can be easier. At each round the noise proxy is announced before the action, with \(\sum_t v_t^2\le V\) almost surely. The lower bounds already hold for independent Gaussian errors on deterministic schedules that the learner may know in full.

Write \(p=m/\nu>0\), \(H=\min(T,N)\), \(b_H=BH^{-1/p}\), and let \(L(x)\) count the iterations of the natural logarithm needed to reach a number at most one. Set \(L(x)=0\) for \(0<x\le1\). For \(B>0\) define
\[
 \begin{aligned}
 D&=BH^{(1-1/p)_+},\qquad
 e_\infty=B^{p/(p+2)}(V/T^2)^{1/(p+2)},\\
 F&=\min\{TB,\sqrt{VN},T e_\infty\},\\
 E&=\begin{cases}
 D\,[L(T/H)-L(b_H/\sqrt{V/H})]_+,&p\ge1,\\
 B\,[L(T)-L(B/\sqrt V)]_+,&0<p<1.
 \end{cases}
 \end{aligned}
\]
Omit \(\sqrt{VN}\) at \(N=\infty\), and put \(E=F=0\) at zero V.

**Claim.** The worst-case expected cumulative regret is at least \(c(D+F+E)\). Moreover
\[
 E\le C_p(D+F)\qquad\text{if }H=T\text{ or }e_\infty\ge b_H.
 \tag{1}
\]
Thus the continuous problem needs only \(D+F\) in its rate. Even on a continuous domain two well-separated sites can force repeated testing. For \(p<1\) this two-site lower bound can grow with T, but it is absorbed by the ordinary terms in (1).

## Simulating a smooth objective by a finite set of arms

For any integer \(2\le M\le N\), pack M centers in an interior chart, separated in ambient distance by at least \(3h\), where \(h=c_0 M^{-1/m}\). A sufficiently small smooth chart is bi-Lipschitz on a fixed interior subcube, so a regular grid there suffices. Take disjoint smooth ambient bumps \(\phi_i\) of radius h with values in \([0,1]\), attaining one at their centers. Include all centers in the cloud and fill any remaining places with distinct sites. For the box use the identity chart.

Set \(A=c_1 B M^{-1/p}\). For nonnegative coefficients \(\theta_i\le A\) with at most two nonzero entries, the function
\[
                     f(x)=\sum_{i=1}^M\theta_i\phi_i(x)
\]
lies in the norm ball if \(c_1\in(0,1]\) is sufficiently small. Indeed a fixed smooth bump rescaled to radius h has ambient Sobolev norm of order \(\nu+{\rm dim}_{\rm amb}/2\) at most \(C h^{-\nu}\) by Fourier rescaling. The triangle inequality for at most two terms and restriction give the result.

All hard families of [the finite-arm lower bound](LOWER.md) with M arms and range A admit these coefficient vectors. The first-visit and ordinary-noise families have at most one positive mean. In the repeated-testing family subtract \(A/4\) from every mean. The base then has one coefficient \(A/4\), and an alternative adds one coefficient \(A/2\) at another arm. The gaps and pairwise Gaussian divergences are unchanged. Equivalently the original experiment is recovered by adding the known constant to every observation.

To transfer the lower bound in the presence of arbitrary off-center queries, use any smooth-domain policy to construct an M-arm policy. If its next site is in support i, set \(z=\phi_i(x)\), query arm i once and feed the smooth policy
\[
                  z Y_{i,t}+\sqrt{1-z^2}\,G_t,
            \qquad G_t\sim N(0,v_t^2)
\]
with independent fresh Gaussian noise. Outside all supports take any arm and \(z=0\). This produces the exact conditional observation law, including at \(v_t=0\). The smooth-domain maximum equals \(\max_i\theta_i\). The arm policy's instantaneous regret is at most the smooth policy's because \(\theta_i\ge z\theta_i\). Supplying additional cloud sites or an entire continuum therefore cannot invalidate this lower bound.

In particular for every such M the worst-case regret is at least a fixed constant times
\[
 \min\left\{TA,\ \sqrt{MV}
       + MA\left(1+[L(T/M)-L(A/\sqrt{V/M})]_+\right)\right\}.
 \tag{2}
\]
Use zero for the bracketed difference at \(V=0\). The squared argument in the original finite-arm proof yields the same order because \(L(x^2)\le L(x)+1\) for \(x\ge1\). Different choices of M may use different worst-case clouds and schedules. Their maximum is a lower bound on the same worst-case risk.

## Choosing the testing and noise scales

For \(p\ge1\) and \(T\ge2\), take \(M=H\). Then \(MA=c_1D\). The coefficient \(c_1\le1\) inside L can only increase the difference in (2). The cap does not cost more than a factor of two because \(1+L(R)\le 2R\) for \(R=T/H\ge1\). This proves the \(D+E\) bound, including \(p=1\). For \(0<p<1\) take \(M=2\). Here \(MA\asymp_p B\), \(A/\sqrt{V/2}=c_1 2^{1/2-1/p}B/\sqrt V\le B/\sqrt V\), and \(L(T/2)\ge L(T)-C\). The additive one in (2) covers the bounded change in L, giving \(D+E\) again. At \(T=1\), two fixed bumps give the order B directly.

For the noise term suppose \(V>0\), put \(M_*=(B/e_\infty)^p\), and take \(M=\min(N,\max(2,\lceil M_*\rceil))\). At the real crossover,
\[
        TB M_*^{-1/p}=\sqrt{VM_*}=T e_\infty .
\]
If \(M_*<2\), two arms yield \(\Omega_p(TB)\). If \(M_*>N\), using N arms yields \(\Omega(\sqrt{VN})\). In between, rounding M up by at most a factor two gives \(\Omega_p(T e_\infty)\). Here we used only \(\min(TA,\sqrt{MV})\) in (2), which also applies for \(M>T\). These bounds give F. Taking the larger of the testing and noise lower bounds proves the claim.

## Absorption, including the continuous case

At \(p\ge1\) the difference vanishes when \(H=T\). When \(e_\infty\ge b_H\),
\[
   V\ge B^2T^2H^{-1-2/p},\qquad
   \sqrt{VN}\ge\sqrt{VH}\ge T b_H .
\]
Hence \(F\ge T b_H=(T/H)D\), which pays for \(E\le D L(T/H)\).

For \(0<p<1\), write \(x=B/\sqrt V\) and \(y=F/B\) at positive V. We use
\[
 L(z^c)\le L(z)+C_c\quad(c>0),\qquad
 L(zw)\le 1+\max(L(z),L(w))\quad(z,w>0).
\]
The product estimate follows by squaring the larger factor when it exceeds one. The power estimate follows by repeated squaring. Also \(L(z)\le z\) for \(z\ge1\) by \(\log z\le z-1\).

* When \(F=TB\), absorption follows from \(L(T)\le T\).
* When \(F=T e_\infty\), one has \(T^p=x^2 y^{p+2}\). Thus \(L(T)\le C_p+\max(L(x),L(y))\).
* If \(F=\sqrt{VN}\) and \(H=T\), then \(T\le N=x^2 y^2\), giving the same conclusion.

These cases suffice. In fact \(e_\infty\ge b_H\) implies \(\sqrt{VN}\ge T e_\infty\) for finite N, using \(V=T^2e_\infty^{p+2}/B^p\) and \(N(e_\infty/B)^p\ge1\). In every required regime,
\[
 B[L(T)-L(B/\sqrt V)]_+\le C_p B(1+y)=C_p(D+F).
\]
The zero-budget case is immediate.

## Checking intermediate packings

For completeness, no intermediate population of disjoint bumps in (2) produces a larger order. Write \(r_j=(B/\sqrt V)j^{1/2-1/p}\), \(d_j=[L(T/j)-L(r_j)]_+\), and \(\gamma=1-1/p\). Constants multiplying the argument of L change it by at most a fixed amount. For \(M>T\) the cap in (2) already bounds the cost by \(C D\). For \(M\le H\), its stochastic contribution is at most a constant times F by the crossover argument, taking the minimum with the cap. It remains to compare \(B M^\gamma(1+d_M)\).

* For \(p>1\), put \(z=H/M\). The product and power estimates give \(d_M\le d_H+C_p+2L(z)\). Since \(\sup_{z\ge1}z^{-\gamma}L(z)<\infty\), the cost is \(O_p(D+E)\).
* For \(p<1\), the identity \(B/\sqrt V=r_M M^{1/p-1/2}\) gives \(d_M\le d_1+C_p+L(M)\). Now \(\sup_{M\ge1}M^\gamma L(M)<\infty\), again giving \(O_p(D+E)\). Both supremum bounds follow from \(L(z)\le1+\log z\) on \([1,\infty)\).
* At \(p=1\), if \(F=T e_\infty\), use \(T/M=r_M^2(F/B)^3\). If \(F=\sqrt{VN}\) and \(H=T\), use \(T/M\le r_M^2(F/B)^2\). Both imply \(d_M\le C+L(F/B)\). For \(F=\sqrt{VN}\) and \(H=N<T\), write \(T/M=(T/H)r_M^2(F/B)^2\) and use \(r_M\ge r_H\). This gives \(d_M\le C+d_H+L(F/B)\). The cap \(F=TB\) suffices directly. Thus the critical case is covered by \(D+F+E\).

This last comparison concerns the collection of bump lower bounds. A matching policy requires a separate upper-bound argument.
