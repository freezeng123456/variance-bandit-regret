# Lower bound for a Matérn cloud with bounded observations

## Claim

Fix a positive-dimensional compact smooth embedded manifold of dimension \(m\) and a restricted Matérn kernel of smoothness \(\nu>0\). Put \(p=m/\nu\). The known cloud \(X\) has \(2\le N\le T\) distinct sites. The mean function is \(1/2+f\) with \(\|f\|_{\mathcal H}\le B\), where \(0<B\le B_0\) for a fixed small constant. The loss is expected cumulative regret against the best site in \(X\). Responses belong to \([0,1]\). Their vector laws are fixed exogenously and independent over time, have constant coordinate means and obey
\[
 \sum_{t=1}^T\max_{x\in X}\operatorname{Var}(Y_t(x))\le Q .
\]
Only one coordinate is seen per round. Cap the known Q at \(T/4\).

Use natural logarithms, \(H(x)=1+\log_+x\), \(b_M=BM^{-1/p}\), and
\[
 r_M=\frac{M b_M^2}{Q},\qquad
 d_M=\left[\log\frac{H(T/M)}{H(r_M)}\right]_+,\qquad 1\le M\le N.
\]
At \(Q=0\) take all \(d_M=0\). Set
\[
 \begin{split}
 D&=B N^{(1-1/p)_+},\qquad
 e_\infty=B^{p/(p+2)}(Q/T^2)^{1/(p+2)},\\
 F&=\min\{TB,\sqrt{NQ},T e_\infty\},\\
 E&=\begin{cases}D d_N,&p\ge1,\\ B d_1,&0<p<1.\end{cases}
 \end{split}
\]
For every policy, on a worst-case cloud, the worst-case expected regret is at least
\[
                         c(D+F+E).                                      \tag{1}
\]
Constants can depend on the fixed kernel and geometry. One fixed nested-grid cloud suffices for all choices of Q. The lower bound holds even if the learner knows the whole sequence of actual marginal variances in advance. All coordinates at time t can have exactly the same variance. The bound need not hold for an arbitrary prescribed cluster.

When \(N=T\) or \(e_\infty\ge b_N\), one has \(E\lesssim_p D+F\). Thus the dense-cloud lower bound simplifies to order \(D+F\) in those regimes. Equation (1) characterizes the envelope of the individual packing lower bounds below. Matching it by a policy without per-round variance data is a separate question.

## A bounded observation at every site

Use the bump construction of [the predictable-proxy lower bound](../BanditLab/variance/CLB.md). A nested sequence of dyadic grids in an interior chart, listing old points first, gives a single cloud whose first M sites have separation at least \(cM^{-1/m}\) simultaneously for \(2\le M\le N\). Indeed consecutive grid sizes have bounded ratio and the chart is bi-Lipschitz on a sufficiently small closed cube. Use disjoint smooth ambient bumps \(0\le\phi_i\le1\) of radius \(c'M^{-1/m}\), with value one at center i. For \(A=c_0 b_M\le1/32\) and at most two nonzero coefficients \(0\le\theta_i\le A\),
\[
                         f=\sum_{i=1}^M\theta_i\phi_i
\]
is in the norm ball. The Sobolev order in ambient dimension s is \(\nu+s/2\). Fourier rescaling at radius h bounds each bump norm by \(C h^{-\nu}\), then restriction and the triangle inequality suffice for small fixed \(c_0\).

Fix M. For \(Q>0\) prescribe a common variance profile
\[
 W=\min(Q,T/256),\quad b=\tfrac12\min(Q/M,1/256),\quad
 z_t=(1+t/M)^{-2},\quad Z=\sum_{t=1}^T z_t,\quad
 w_t=(W-bZ)/T+bz_t .
\]
Since \(Z\le M\), \(bZ\le W/2\), \(W\ge Q/64\), and
\[
 \sum_t w_t=W,\qquad
 Q/(128T)\le w_t\le3/512,\qquad
 w_t\ge 2^{-9}\min(1,Q/M)(1+t/M)^{-2}.
\]
Use \(w_t=0\) for \(Q=0\).

The M-arm laws constructed below have means \(1/2+\theta_i\), variances \(w_t\) and \(|Y_{it}-1/2|\le A+2\sqrt{w_t}\). Arm coordinates can be taken independent. If a cloud policy requests x in support i, query i once and supply
\[
              1/2+u(Y_{it}-1/2)+\sqrt{1-u^2}\,\varepsilon_t,
       \qquad u=\phi_i(x),\qquad \varepsilon_t=\pm\sqrt{w_t}
\]
with a fresh fair independent sign. Else query an arbitrary i and use \(u=0\). The mean is \(1/2+f(x)\), the variance is exactly \(w_t\), and \(A+3\sqrt{3/512}<1/2\) ensures bounded support. Drawing all latent arm rewards and signs before play gives admissible time vectors. The arm regret is at most the cloud regret since all \(\theta_i\ge0\) and all centers are available. This transfers each lower bound even with arbitrary additional sites. The same argument allows all points of the manifold when \(M\le T\).

## Three tests at a fixed packing

**First visits.** One uniformly hidden arm has mean \(1/2+A\), all others \(1/2\). Add fair independent signs of magnitude \(\sqrt{w_t}\). Coupling to the all-low model gives probability at least \(1-t/M\) of missing the hidden arm through t. This yields \(\Omega(MA)\), including the noiseless case.

**Ordinary noise.** For \(Q>0\) use the support \(1/2-2\sqrt{w_t},1/2,1/2+2\sqrt{w_t}\) with probabilities
\[
 P_s=((1-s)^2/8,(3-s^2)/4,(1+s)^2/8).
\]
For \(|s|\le1/2\) the shift of the mean is \(s\sqrt{w_t}\), the variance is \(w_t\), and
\[
 {\rm KL}(P_0,P_s)=-\tfrac14\log(1-s^2)-\tfrac34\log(1-s^2/3)\le s^2 .
\]
Under alternative i only arm i changes from \(P_0\) to \(P_{\Delta/\sqrt{w_t}}\), with
\(\Delta=\min(A,\sqrt{MQ}/(64T))\). Then \(\Delta/\sqrt{w_t}\le\sqrt{128M/T}/64<1/2\). Averaging the adaptive chain rule over i gives transcript KL from the null to alternative i at most \(128T^2\Delta^2/(MQ)\le1/32\) on average. Pinsker and Jensen give average expected fraction of pulls on the changed arm at most \(1/M+1/8\). This yields \(\Omega(\min(TA,\sqrt{MQ}))\). Scaling the entire observation range down to A would artificially cap the available noise.

**Repeated testing.** Under the base, arm one has mean \(1/2+A/2\) and the others \(1/2\), with the same independent fair signs as in the first test. In alternative \(i\ge2\) change only arm i. Use the entire low law with probability \(s_t\) and otherwise give \(1/2+A/(1-s_t)\), where
\[
                    w_t=\frac{s_t A^2}{(1-s_t)^2}.
\]
The unique solution is in \((0,1)\). This arm has mean \(1/2+A\), variance \(s_t w_t+s_t A^2/(1-s_t)=w_t\), and
\(A/(1-s_t)=(A+\sqrt{A^2+4w_t})/2\le A+\sqrt{w_t}\).
A base pull contributes KL \(\log(1/s_t)\) against the changed arm. If \(s_t<1/2\) then \(s_t\ge w_t/(4A^2)\). Hence in all cases
\[
         \log(1/s_t)\le C+\log_+(A^2/w_t)
         \le C+\log_+(MA^2/Q)+2\log(1+t/M).                       \tag{2}
\]
The final inequality uses \(A\le1\) when \(Q/M>1\). The cost of testing thus depends on \(MA^2/Q\).

Here is the prefix argument of [the finite-arm proof](../BanditLab/bounded/LOWER.md) with this scale. Let R be the largest expected regret in the repeated-testing family and \(\rho=R/(MA)>0\). Put \(a=H(MA^2/Q)\), \(h_j=4^ja\), \(m_j=\lceil e^{h_j}\rceil\), \(m_{-1}=0\). Count the J complete blocks \((Mm_{j-1},Mm_j]\) within T. The j-th block has length at least \(M e^{h_j}/2\), and each earlier pull in block l contributes at most \(C h_l\) by (2). Let \(x_j\) be the expected number of nonfirst-arm pulls in block j under the base divided by M. Then \(\sum x_j\le2\rho\).

Average over \(i=2,\ldots,M\) the event of skipping i in block j. Its average base probability is at least \(1-2x_j\). Its probability in each corresponding alternative is at most \(4\rho e^{-h_j}\) since every pull outside i costs at least \(A/2\). The event is generated from the pre-block history by the same kernel in both experiments. Simulate the block until the first choice of i, stopping before its reward, or the block end. The average binary KL is thus at most \(C\sum_{l<j}h_l x_l\) by data processing and the chain rule. Using \({\rm kl}(u,v)\ge u\log(1/v)-\log 2\) yields
\[
             1\le2x_j+C\sum_{l<j}4^{l-j}x_l+
             \frac{\log_+(4\rho)+\log 2}{h_j}.
\]
Summation gives \(J\lesssim1+\rho\). Also \(T/M<m_J\le2e^{4^Ja}\), so \(d_M\le\log3+J\log4\) since \(a\le H(r_M)\). Combining with the first visits and ordinary noise gives a lower bound of order
\[
             M b_M(1+d_M)+\min(T b_M,\sqrt{MQ}).                     \tag{3}
\]
The term \(M b_M(1+d_M)\) is at most \(T b_M\) because \(1+d_M\le1+\log(T/M)\le T/M\).

The proxy model in CLB permits unbounded Gaussian noise with a declared sub-Gaussian scale. Here \(w_t\) is actual variance. A rare draw from the low law at a distance of order A has mass of order \(w_t/A^2\) at small variance. A sub-Gaussian proxy of order \(\sqrt{w_t}\) would force exponentially smaller mass. This explains the change from a difference of log-star terms to the difference of double logarithms.

## Maximizing (3) and checking the crossovers

At positive Q the increasing and decreasing terms inside the minimum meet at
\(M_*=(B/e_\infty)^p\), where \(\sqrt{M_*Q}=T b_{M_*}=T e_\infty\). Restricting to \([2,N]\) and rounding up changes the maximum by at most a constant factor depending on p, giving F. Indeed \(M_*<2\) gives order \(TB\) at 2 and \(M_*>N\) gives \(\sqrt{NQ}\) at N. At zero Q the noise term is zero. For repeated testing, take \(M=N\) when \(p\ge1\). For \(p<1\), \(M=2\) pays order \(B(1+d_1)\) because \(r_2\le r_1\) and \(H(T)\le H(T/2)+\log 2\). This proves (1).

In fact use just one variance profile for (1). Choose M for the repeated-testing and first-visit lower bounds, then retain its profile for the noise lower bound at the rounded \(M_*\) as well. The ordinary-noise proof uses only \(Q/(128T)\le w_t\le3/512\), independently of packing size. The cloud and announced variances are identical across all these experiments.

To check that no intermediate M in (3) is stronger, take \(Q>0\) and use \(H(xy)\le H(x)+\log_+y\). Multiplying a positive argument by a fixed constant changes \(\log H\) by at most a constant. At \(Q=0\) the conclusion follows directly from the sign of \(1-1/p\).

* For \(p>1\) put \(z=N/M\) and \(\gamma=1-1/p>0\). Then \(H(T/M)\le H(T/N)+\log z\), \(H(r_N)\le H(r_M)+|1-2/p|\log z\). It follows that \(d_M\le d_N+C_p\log(1+\log z)\). Multiplication by \(M b_M=D z^{-\gamma}\) absorbs the extra term.
* For \(p<1\), \(H(r_1)\le H(r_M)+(2/p-1)\log M\), so \(d_M\le d_1+C_p\log(1+\log M)\). Now \(M b_M=B M^{1-1/p}\) decays polynomially.
* At \(p=1\) put \(y=F/B\). If \(F=\sqrt{NQ}\), then \(T/M=(T/N)r_M y^2\) and \(r_M\ge r_N\). Thus
\[
 \frac{H(T/M)}{H(r_M)}
 \le\frac{H(T/N)}{H(r_N)}+1+2\log_+y.
\]
If \(F=T e_\infty\), then \(T/M=r_M y^3\), giving ratio at most \(1+3\log_+y\). A trivial cap \(F=TB\) pays for every scale directly. Consequently \(B(1+d_M)\lesssim B(1+d_N)+F\).
* Reducing the bump amplitude to \(u b_M\) with \(0<u<1\) can increase the double-log difference by at most \(\log(1+2\log(1/u))\). The factor u in the cost absorbs this increase. The ordinary-noise term only decreases.

For absorption, \(N=T\) gives \(d_N=0\). If \(e_\infty\ge b_N\) then \(F\ge T b_N\), which covers \(D d_N\) when \(p\ge1\). For \(p<1\) put \(y=F/B\). If \(F=T e_\infty\), then \(T^p=r_1 y^{p+2}\), hence
\(H(T)/H(r_1)\le C_p(1+\log_+y)\). If \(N=T\) and \(F=\sqrt{NQ}\), use \(T=r_1 y^2\) instead. The case \(F=TB\) is immediate, and \(e_\infty\ge b_N\) ensures \(\sqrt{NQ}\ge T e_\infty\). This proves \(E\lesssim_p D+F\) in both dense regimes. The same lower bound with effective \(N=T\) holds for a continuous domain.

## Attempts to remove the testing term

1. **At \(p=1\), two well-separated sites miss a divergent cost.** Set \(N=\lfloor T^\alpha\rfloor\), \(0<\alpha<1\), \(Q=B^2/N\). Then \(F=D=B\), \(d_1=O_\alpha(1)\), but \(r_N=1\) gives \(d_N\sim\log\log T\). The full packing witnesses the divergence.
2. **At \(p<1\), the finest packing can miss the divergent cost.** Take \(N=\lceil\log T\rceil\), \(Q=B^2/N\). For large T, \(F=D=B\), \(d_1\sim\log\log T\), yet \(N b_N(1+d_N)=o(B)\). Two sites force the growing term. Conversely \(N=\lfloor T^\alpha\rfloor\) with \(0<\alpha<p\) at the same Q gives \(F=B\), bounded \(d_1\) and divergent \(d_N\). Charging \(B d_N\) in that regime exceeds all the single-packing bounds.
3. **At small budget an unconditional double logarithm fails.** For fixed N, fixed B and \(Q=B^2 T^{-\beta}\), \(\beta>0\), all \(d_M\) stay bounded. The [finite-arm tournament upper bound](../BanditLab/bounded/TOURNAMENT.md) applied directly to the N sites also stays bounded. For fixed positive Q and fixed N the testing cost instead diverges.
