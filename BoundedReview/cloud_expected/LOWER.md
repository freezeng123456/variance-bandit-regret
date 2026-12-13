# A small gap can amplify the cost of testing a Matérn cloud

## Working brief

How much expected regret can adaptive variance force on Yang's candidate clouds? Use fixed conditional means, a public-history kernel sampled before each fresh arm choice, responses in \([0,1]\), and a bound \(Q\) on expected cumulative maximum conditional variance under every policy. A single nested cloud suffices. For a packing of size \(M\) and amplitude \(b\), put \(H(x)=1+\log_+x\). The extra lower bound is
\[
 \min\{T b,\sqrt{M Q H(T b/\sqrt{M Q})}, M H(T b/M)\}.
\]
A reciprocal likelihood argument lets the alternative imitate the reference with probability arbitrarily close to one as \(b\) shrinks. For fixed norm radius, \(N\asymp T^\kappa\), \(0<\kappa<p/(p+1)\), \(Q=N\), this forces \(\Omega(N\sqrt{\log T})\). A direct rescaling of the unit-reward rate with ordinary noise added gives order \(N\). On dense clouds the usual search and noise terms absorb this cost. The proof is a lower bound only. A decisive converse test is whether a finite-arm policy with known mean range \(b\) can attain the rate at \(Q=M\), \(T b/M\) polynomially large and \(b^2\log(T/M)\to0\), against kernels spending on rare histories.

## Model and result

Use the geometry and small fixed bound \(0<B\le B_0\) of [CLOUD_LOWER](../CLOUD_LOWER.md). On a compact embedded smooth manifold of dimension \(m>0\) with restricted Matérn kernel of smoothness \(\nu>0\), let \(p=m/\nu\), \(2\le N\le T\), and \(b_M=B M^{-1/p}\). The learner sees the cloud and \(Q\in[0,T/4]\). Each round a public-history kernel draws a potential response vector \(Y_t\in[0,1]^N\) independently of current private action randomization. Its coordinate means are \(1/2+f(x)\) at every history, with \(\|f\|_{\mathcal H}\le B\). Only the selected response is observed. Write \(V_t\) for the maximum conditional coordinate variance before selection. Each kernel below satisfies \(\mathbb E_\pi\sum_t V_t\le Q\) for **every** policy \(\pi\). The realized sum may exceed \(Q\). Variances and the kernel's random draws are unobserved.

For \(n=T/M\), \(L=H(n)\) and \(b>0\), define
\[
\begin{aligned}
 C(M,b)&=M b\left(1+\frac{L}{\log(e+L M b^2/Q)}\right),\\
 P(M,b)&=\min\{T b,\sqrt{M Q}\},\\
 G(M,b)&=\min\{T b,\sqrt{M Q H(T b/\sqrt{M Q})},M H(T b/M)\}.
\end{aligned}                                                     \tag{1}
\]
At \(Q=0\) take \(C=M b,\ P=G=0\). On one fixed nested-grid cloud the worst expected cumulative gap of **any** policy satisfies
\[
 R\ \gtrsim\ \max_{2\le M\le N}\{ C(M,b_M)+P(M,b_M)+G(M,b_M)\}.
                                                                    \tag{2}
\]
Regret is measured against the best site in the cloud. The constants may depend on the kernel and geometry. No leading constant or matching upper bound is asserted. The right side is equivalent up to constants to
\[
\begin{split}
 &D+F+E+G(N,b_N),\\
 D&=B N^{(1-1/p)_+},\qquad
 F=\min\{TB,\sqrt{NQ},T e_\infty\},\qquad
 e_\infty=B^{p/(p+2)}(Q/T^2)^{1/(p+2)},\\
 E&=\frac{J b_J H(T/J)}{\log(e+H(T/J) J b_J^2/Q)},\qquad
 J=\begin{cases}N,&p\ge1,\\1,&p<1.\end{cases}
\end{split}                                                        \tag{3}
\]
Take \(E=0\) at zero budget. Index 1 is a formula for the coarse scale witnessed by two sites. When \(N=T\) or \(e_\infty\ge b_N\), (3) is of order \(D+F\).

## One scale and the public history

As in [the cloud construction](../CLOUD_LOWER.md), order points from nested dyadic grids on an interior chart, retaining old points first. The first \(M\) centers have separation \(\gtrsim M^{-1/m}\) simultaneously for every \(2\le M\le N\). Take disjoint smooth bumps \(0\le\phi_i\le1\) with unit peaks at these centers, supported at radius a sufficiently small constant times \(M^{-1/m}\). The ambient Matérn Sobolev norm of a bump of radius \(h\le1\) is at most \(C h^{-\nu}\) by Fourier rescaling, and restriction can only reduce the norm. Thus any sum of at most two such bumps with coefficients in \([0,A]\), \(A=c_0 b_M\le1/8\), lies in the ball for fixed small \(c_0>0\).

Let \(S_i=\{x:\phi_i(x)>0\}\) restricted to the cloud. At any step draw latent values \(Z_i\in[-1/2,1/2]\) before selection. Set \(Y(x)=1/2+\phi_i(x)Z_i\) on \(S_i\) and \(1/2\) elsewhere. A public action in \(S_i\) reveals \(Z_i\) exactly. Conditional on the public history, a draw outside \(S_i\) reveals nothing about the current \(Z_i\) in our constructions. Maximum coordinate variance equals maximum latent variance because the centers are present. Write \(N_i(t)\) for the number of actions in \(S_i\) by \(t\).

First hide one deterministic coefficient \(A\) uniformly among the \(M\) centers, all others zero. The all-zero path visits at most \(s\) sets by round \(s\). Averaging over the hidden index forces regret at least \(A\sum_{s=1}^M(1-s/M)=A(M-1)/2\). In particular \(\rho=R/(M A)\ge1/4\).

For the ordinary noise bound at \(Q>0\), let \(s=\sqrt{Q/T}\). In the null all \(Z_i\) are independent fair signs times \(s\), fresh each round. In alternative \(i\) raise the probability of \(+s\) for \(Z_i\) by \(\eta=\min\{A/(2s),\sqrt{M/T}/8\}\). The shift is \(2s\eta\le A\) and \(V_t\le Q/T\). By the chain rule the average null-to-alternative transcript divergence is at most \(3\eta^2 T/M\) since \(-\tfrac12\log(1-4\eta^2)\le3\eta^2\). Pinsker and Jensen then give average optimal-set pull fraction at most \(1/M+1/6\le2/3\). Outside that set each action loses \(2s\eta\), proving \(R\gtrsim P(M,A)\).

## A checkpoint test with a moving probability cap

The following extends [BUCKET_LOWER](../BUCKET_LOWER.md). Fix \(Q>0\), put \(q=Q/(M A^2)\), \(X=\log n\). Use a common deterministic reference \(Z_1=A/2\), \(Z_j=0\) for \(j>1\). For each \(i>1\) and each \(x\in[0,X]\) separately, change only the mean of \(Z_i\) to \(A\). Put
\[
  \tau=M e^x,\quad t=\lfloor\tau\rfloor,\qquad
  w_u=\frac1{2\sqrt{(u\vee M)\tau}},\quad 1\le u\le t .
\]
The first \(M\) weights total \(\sqrt{M/\tau}/2\) and the remainder sum to at most \(1-\sqrt{M/\tau}\) by integration.

Let \(E_s\) denote agreement with all reference observations through \(s\). Start \(P_0=1\). On \(E_{u-1}\), for \(u\le t\), use
\[
 v_u=\frac{Q w_u}{A^2 P_{u-1}},\quad
 p_u=\min\left\{1-2A,\frac{v_u}{1+v_u}\right\},\qquad
 Z_i=\begin{cases}0&\text{with probability }p_u,\\
 A/(1-p_u)&\text{otherwise}.\end{cases}                          \tag{4}
\]
On a matching round update \(P_u=P_{u-1}p_u^{\mathbf 1\{a_u\in S_i\}}\), where \(a_u\) is the observed action. Off the matching prefix or past the checkpoint use deterministic alternative means. This kernel depends only on public history. In particular an unobserved nonzero draw does not end the matching prefix. At every history the changed latent mean is \(A\), and \(A/(1-p_u)\le1/2\).

For any policy fix its independent private seed first. Multiplication of the agreement probabilities along the resulting reference path gives
\[
  \mathbb E_{i,x}[\mathbf 1_{E_s} f_s]=\mathbb E_0[P_s f_s],
  \qquad s\le t,
\]
for any bounded function of the seed and history through \(s\), after averaging the seed. The variance on the matching prefix is \(A^2p_u/(1-p_u)\le Q w_u/P_{u-1}\), zero elsewhere. Applying the identity at \(u-1\) proves \(\mathbb E_{i,x}V_u\le Q w_u\), independently of the policy. This is expected control only.

Under the alternative a play outside \(S_i\) costs at least \(A/2\). On the reference a play inside \(S_i\) costs \(A/2\). Therefore
\[
 t\mathbb E_0 P_t
 \le \mathbb E_0[P_t(t-N_i(t))]+\mathbb E_0 N_i(t)
 \le 4R/A.
\]
Set \(a=\log(16\rho)>0\). Call \(x\) covered on a reference path if \(1/P_t\ge e^{x-a}\). Since \(t\ge M e^x/2\), Markov gives probability at least \(1/2\) of coverage at each \(x\).

### How much log time can a pull cover?

Fix one reference path and list its visits to \(S_i\) at rounds \(u_j\), with \(x_j=\log((u_j\vee M)/M)\). Through the checkpoint the reciprocal likelihood after visit \(j\) satisfies
\[
 W_0=1,\quad
 W_j=\max\left\{\frac{W_{j-1}}{1-2A},\
 W_{j-1}+\frac{2}{q}e^{(x_j+x)/2}\right\}.                        \tag{5}
\]
The additive update is essential when \(q\) is large. For \(x\ge a\) use endpoints independent of \(x\). Define
\[
 Y_0=e^{a/2},\quad
 Y_j=\max\left\{\frac{Y_{j-1}}{1-2A},\
 Y_{j-1}+\frac{2e^a}{q} e^{x_j/2}\right\},\qquad h_j=2\log Y_j .
\]
Induction gives \(e^{a-x/2} W_j\le Y_j\) for \(j\le N_i(t)\). Thus coverage for \(x\ge a\) implies \(x\in[x_j,h_j]\) at the final visit \(j=N_i(t)\), with only \(x=a\) possible for zero visits. The starts and endpoints are nondecreasing. The preceding interval covers any portion between \(x_j\) and \(h_{j-1}\) when \(h_{j-1}\ge x_j\), using the initial interval \([0,a]\). Each new interval consequently adds at most
\[
 [h_j-\max\{x_j,h_{j-1}\}]_+
 \le k=2\max\left\{-\log(1-2A),\log(1+32\rho/q)\right\}
\]
to the length above \(a\). Indeed divide the endpoint update by \(\max\{Y_{j-1}, e^{x_j/2}\}\). Integrate coverage on \([a,X]\) using the same reference paths, interpreting an empty interval as length zero. Then \(k\,\mathbb E_0 N_i(T)\ge(X-a)_+/2\). Summing over \(i>1\) and charging \(A/2\) per visit on the reference gives the uniform inequality
\[
 \boxed{\ \log_+\frac{n}{16\rho}
 \le 16\rho\max\left\{-\log(1-2A),\log(1+32\rho/q)\right\}. \ }       \tag{6}
\]
Starting the endpoint argument at \(a\) preserves the crossover near \(T A\asymp \sqrt{M Q}\).

### Inverting the bound

Write \(z=\sqrt q,\ c=1/A\). In units \(M A\), (1) amounts to
\[
 1+\frac{L}{\log(e+L/q)}
  +\min(n,z)+\min\{n,z\sqrt{H(n/z)},cH(n/c)\}.                     \tag{7}
\]
If \(\rho\ge n/32\) this follows immediately since \(L\le n\). Otherwise \(H(n/\rho)\lesssim\log(n/(16\rho))\). When \(\rho<L\), \(H(n/\rho)\ge L-\log L\gtrsim L\), and the maximum in (6) is \(O(\log(e+L/q))\). This gives the second term, also immediate for \(\rho\ge L\).

When the first entry in the maximum wins, \(H(n/\rho)\lesssim \rho/c\). Since \(H(n/c)\le H(n/\rho)+\log_+(\rho/c)\lesssim\rho/c\), this forces \(\rho\gtrsim cH(n/c)\). When the second wins, \(\log(1+u)\le u\) gives \(H(n/\rho)\lesssim \rho^2/q\), whence \(H(n/z)\le H(n/\rho)+\log_+(\rho/z)\lesssim\rho^2/q\). This forces \(\rho\gtrsim z\sqrt{H(n/z)}\). Together with first visits and ordinary noise this proves (7) as a lower bound. Replacing \(A=c_0 b_M\) by \(b_M\) changes order by at most constants since multiplying the argument of \(H\) by a fixed factor changes it by at most an additive constant. This proves (2).

## Crossovers at a fixed scale

Here use \(q=Q/(M b^2),\ z=\sqrt q,\ c=1/b,\ h=H(n/c)\), with \(0<b\le1\). The following are orders of the lower-bound expression (7), in units \(M b\).

* At \(q=0\) only the search term remains. At \(0<q\le L\), the expression is of order \(1+L/\log(e+L/q)\). Indeed \(y=L/q\ge1\) gives \(z\sqrt{H(n/z)}\le L\sqrt{(1+\tfrac12\log y)/y}\), absorbed by that order.
* At \(q\ge L\) and \(z\ge n\), ordinary noise reaches \(n\). For \(q\ge L,\ z<n\), set \(r=Q/M=(z/c)^2\). Then the expression is of order
\[
 \begin{cases}
 z\sqrt{H(n/z)},&r\le h,\\
 c h,&h\le r\le h^2,\\
 z,&r\ge h^2.
 \end{cases}                                                       \tag{8}
\]
To see this, \(z\sqrt{H(n/z)}\) increases to \(n\) for \(z\le n\) and is \(\gtrsim L\) at \(z=\sqrt L\). Also \(cH(n/c)\ge L\) for \(c\ge1\). For \(z\le c\) the first term is at most \(c\sqrt h\). For \(z>c\), \(H(n/z)=h-\tfrac12\log r\), so up to \(r=h\) the first term is at most \(c h\) and at \(r=h\) it is at least a constant times \(c h\). For \(r\ge h^2\), \(z\ge c h\).

The regime \(L\ll Q/(M b^2)\), \(Q/M\ll H(T b/M)\) is where scaling the unit observations down to amplitude \(b\) can discard the main testing cost. In (4) the imitating atom can have probability \(1-2A\) because the other atom may be at the edge of the **original** reward interval. The proof gives the same single-scale result for ordinary finite arms with mean shifts in \([0,b]\) from \(1/2\), by taking the sets to be singletons.

## Maximizing over the cloud

Use \(L_M=H(T/M),\ q_M=Q/(M b_M^2)\), \(d_M=\log(e+L_M/q_M)\). At zero budget the claim follows from maximizing \(M b_M\). For positive budget, \(M_*=(B/e_\infty)^p\) solves \(T b_M=\sqrt{M Q}\). The maximum of \(P\) is comparable to \(F\) by clipping \(M_*\) to \([2,N]\) and rounding up. A crossing below 2 gives order \(TB\) at 2. A crossing above \(N\) gives \(\sqrt{NQ}\) at \(N\).

For \(G\), if \(M_*\le N\), all \(M\ge M_*\) have \(G\le T b_M\le T e_\infty\), with the additional bound \(TB\). For \(M\le M_*\), set \(u=M_*/M\). Then
\[
 \sqrt{M Q H(T b_M/\sqrt{M Q})}
 = T e_\infty\, u^{-1/2}\sqrt{1+(1/p+1/2)\log u}\lesssim_p T e_\infty.
\]
Thus \(G\lesssim_p F\) throughout in this case. If \(M_*>N\), \(T b_M\ge\sqrt{M Q}\) and \(\sqrt{M Q H(T b_M/\sqrt{M Q})}\le T b_M\) on the whole range. Put \(u=N/M\). The square-root term is at most its value at \(N\) times \(u^{-1/2}\sqrt{1+(1/p+1/2)\log u}\). The term \(M H(T b_M/M)\) is at most its value at \(N\) times \(u^{-1}(1+(1+1/p)\log u)\). Both multipliers are bounded in \(u\ge1\). Hence \(G\lesssim_p G(N,b_N)\).

For \(C\) the first visits give \(D\) up to constants. At \(p>1\) use \(u=N/M\), so \(L_M\le L_N+\log u\), \(d_N\le d_M+|1-2/p|\log u\). The extra factors in \(L_M/d_M\) relative to \(L_N/d_N\) are at most \(O_p((1+\log u)^2)\), absorbed by \(M b_M/D=u^{-(1-1/p)}\). At \(p<1\), \(L_M\le L_1\), \(d_1\le d_M+(2/p-1)\log M+\log(1+\log M)\). The polynomial decay \(M b_M/B=M^{1-1/p}\) absorbs this increase. Taking \(M=2\) recovers the coarse endpoint within constants.

At \(p=1\), \(M b_M=B\). If \(F=\sqrt{NQ}\), then \(q_M=q_N M/N,\ d_M\ge d_N\), and \(\log(N/M)\le d_M+\log_+q_N\). Thus \(L_M/d_M\le L_N/d_N+1+2 F/B\). If \(F=T e_\infty\), write \(y=F/B\). Here \(T/M=y^3/q_M\), so \(L_M\le1+3\log_+y+d_M\). The case \(F=TB\) follows from \(M b_M L_M\le T b_M\). This proves (3). Reducing a packing's amplitude to \(\lambda b_M,\ 0<\lambda<1\), can only decrease \(P,G\). In \(C\), the denominator decreases by at most \(2\log(1/\lambda)\), absorbed by the multiplier \(\lambda\).

Finally \(N=T\) gives \(G(N,b_N)\le N b_N\le D\), and \(e_\infty\ge b_N\) gives \(G(N,b_N)\le T b_N\le F\). The same bounds cover \(E\) at \(p\ge1\). At \(p<1\), write \(y=F/B\). For \(F=T e_\infty\) use \(T^p=(B^2/Q)y^{p+2}\), and for \(N=T,\ F=\sqrt{NQ}\) use \(T=(B^2/Q)y^2\). Either gives \(L_1\lesssim_p d_1+1+y\). When \(e_\infty\ge b_N\) the crossing is at or below \(N\), so the remaining case is the trivial cap \(F=TB\). This establishes dense-cloud absorption.

## A separating sequence

Fix \(B>0\) in the allowed range and \(N\asymp T^\kappa\) for \(0<\kappa<p/(p+1)\), \(Q=N\). Then \(T b_N/N\) grows polynomially, \(F=N\), \(D+E=o(N)\), but \(G(N,b_N)\asymp N\sqrt{\log T}\). Thus even maximizing the scaled unit-reward testing expression plus ordinary noise over all packings misses a divergent factor. The example respects the expected cap against all policies. It does not assert an analogous separation under an almost-sure cap or an exogenous sequence of laws.
