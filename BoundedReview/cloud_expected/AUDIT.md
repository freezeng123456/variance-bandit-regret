# Audit of the expected-cap width theorem

## Working brief

The question is the minimax cumulative gap when the mean diameter is at most \(b\) and observations occupy \([0,1]\). The [upper proof](WIDTH.md) and [checkpoint proof](LOWER.md) match in order, including the extra square root of a logarithm. The upper proof needs the expected cap on the played policy. Every alternative in the lower proof obeys the same cap for every policy. A known central interval suffices for that lower bound. An interval abutting an endpoint can change the answer even when its variance ceiling is inactive. The extension below gives the location-dependent rate. The remaining spatial issue is to produce labels of certified small mean spread without permanently discarding a better site after a rare erroneous observation. No leading constant, pathwise lower bound or empirical advantage follows.

## Result and scope

Take \(2\le K\le T\), \(0<b\le1\), \(Q\ge0\). A public-history kernel draws a loss vector in \([0,1]^K\) before the private action, with the same means \(\mu_i\) at every history and conditional independence from the fresh action randomization. Only the selected loss is revealed. Write \(v_t\) for the maximum conditional coordinate variance. For the minimax class impose \(\mathbb E_\pi\sum_t v_t\le Q\) for every policy \(\pi\). The same order holds if the supremum for each policy is taken only over kernels satisfying the cap for that policy. The horizon, budget and diameter bound are supplied.

Use the following two parameters.

* With unknown location and only \(\max_i\mu_i-\min_i\mu_i\le b\), set \(u=1,\ Q_0=\min(Q,T/4)\).
* With a prescribed containing interval \([m-b/2,m+b/2]\subset[0,1]\), set \(u=m+b/2,\ Q_0=\min(Q,Tm(1-m))\) for losses. For rewards replace \(u\) by \(1-m+b/2\) by reflecting the observations. The interval need not be attained at either endpoint. This result does not address additional information such as the exact midrange of the realized means.

Write
\[
 H(x)=1+\log_+ x,\quad n=T/K,\quad L=H(n),\quad
 q=Q_0/(K b^2),\quad z=\sqrt q,\quad c=u/b,\quad h=H(n/c).
\]
The expected minimax cumulative gap, up to universal constants, is \(Kb\) times
\[
 1+\frac{L}{\log(e+L/q)}
 +\min(n,z)
 +\min\{n,z\sqrt{H(n/z)},c h\}.                                      \tag{A}
\]
At \(Q_0=0\) only 1 remains. The first two terms total at most \(2n\), so placing a single cap \(n\) around the whole sum and removing the internal caps changes only constants. At \(m=1/2\), \(u\in[1/2,1]\) and (A) is equivalent to the unknown-location result. This also supplies a fixed-interval hard subclass for the unknown-location problem. Constants remain comparable for \(m\) bounded away from both endpoints.

## Upper proof checks and extension to a prescribed interval

For a known interval, \(\mu(1-\mu)\le2m(1-m)\) for every allowed mean. If \(\mu\ge m\), use \(\mu\le2m\) and \(1-\mu\le1-m\). If \(\mu\le m\), use \(\mu\le m\) and \(1-\mu\le2(1-m)\). Thus the true expected spend is at most \(2Q_0\). In the unknown-location case it is at most \(Q_0\).

The following checks use the [bucket potential](../BUCKET.md). Denote the regularizer's barrier parameter by \(\gamma\) to distinguish it from \(c=u/b\).

1. The floor \(f=a/(Tb)<1/K\) applies to both minimizations. The common multiplier can move only between the negative maximum and the negative minimum hint. Outside that interval all clamped coordinates would move weakly in one direction and at least one strictly. Integrate the derivative \(xR_i''(x)\ge4a\) along the actual displacement of each coordinate, including a zero displacement at the floor. A hint spread of \(4a\) therefore gives a factor \(e\) in either direction. Constrained first-order optimality gives the same upper bound on the potential excess as in the interior.
2. If \(E_t\) is the previous played absolute noise and \(Y\) the current potential loss on \(i\), the projection error is bounded by \((|Y-\mu_i|+E_t-a)_+\le((Y-\mu_i)^2+E_t^2)/(2a)\). The preceding raw measurement is charged once and the current second moment is conditional on the past. No conditioning on the future variance spend occurs.
3. On a populated return, project the raw source \(Z\) and the current value onto the **same** interval. The positive estimation bias is at most \(\mathbb E_{t-1}(Z-Y)^2/(4\gamma)\). For a fixed comparator label, insert \(\mathbf1_{\{I_t=i\}}/p_{ti}\) against its predictable source error. Matched source and return have probability ratio at most \(e^2\rho\). The source map is injective on each realized path. Removing the future return restriction before conditioning on the source costs at most \(e^2\rho\,\mathbb E\sum v_t\). The bound also holds for the fixed smoothed comparator by averaging. For repeated stability each played squared error is charged at most twice, now without inverse probabilities.
4. Empty hints at the lower end give \(0\le d\le4a\). The first low visits cost at most \(4aK\lceil\log(1/(Kf))/\log\rho\rceil\). High first visits cost at most \(2\sqrt e\,a\rho^{-j/2}\) each, summable uniformly for \(\rho\ge\sqrt e\). Restricting to a stopped run works when each active slot is designated before its fresh coin and the enlarged past preserves the stated kernel. The same argument on a start-measurable event charges actual restricted spend, without dividing by its probability.

These give the stated width bound (2) with \(Q\) replaced by \(O(Q_0)\). For \(0<q<L\) take \(a=b,\ J=\log(e+L/q),\ \rho=e^{J/2},\ \gamma=b/J\). The variance term relative to \(KbL/J\) is bounded by a constant times \(\sqrt{e+x}\log^2(e+x)/x\) for \(x=L/q\ge1\). If the floor would be infeasible the trivial cap applies.

For \(q\ge L,\ z<n\), let \(D=H(n/z)\) and \(a=\sqrt{Q_0/(KD)}\). Then \(a\ge b\). If \(a\le u\), \(Tb/(Ka)=(n/z)\sqrt D>1\) and \(H(Tb/(Ka))=D+\tfrac12\log D\). Taking \(\gamma=a,\rho=e\) costs \(O(\sqrt{KQ_0D})\). If \(a>u\), write \(r=Q_0/(Ku^2)>D\). Now \(h=D+\tfrac12\log r=O(\sqrt{rD})\), so the following second option suffices. If \(z\ge n\), use \(Tb\).

### Full observation range with bounded hints

When \(Tb>Ku\), set \(f=u/(Tb),\ \gamma=u,\ \rho=e,\ \beta=8\max(u\sqrt K,\sqrt{Q_0})\). Use raw observations in the estimator and memory, with hints \(m_i=\min(Z_i,u)\) on populated intervals and zero otherwise. The residual satisfies \(d=Y-m_i\ge-u\), so there is no truncation bias. The hints have spread at most \(u\), preserving probability comparability. The potential excess on any play with probability \(p\) is at most
\[
 \sup_{s>0}\{d(1-s)-2u(s-1-\log s)-\beta\sqrt p(1-\sqrt s)^2\}
 \le \frac{2d^2}{\beta\sqrt p}.
\]
Indeed the derivative is nonpositive for \(s\ge2\), and \((1-\sqrt s)^2\ge(1-s)^2/8\) for \(s\le2\). On repeats,
\[
 d^2\le2(Y-\mu_i)^2+2(Z_i-\mu_i)^2
\]
since \(\mu_i\in[0,u]\). Pairing with the previous same-interval play bounds the expected repeated charge by \(O(\sqrt K Q_0/\beta)\), using \(\sum_i\sqrt{p_i}\le\sqrt K\).

On a low first visit the excess is at most \(Y\), whose conditional expectation given the chosen label is at most \(u\). The first-visit designation is predictable for each label. On a high first visit the conditional second moment is at most \(u^2+v_t\). The \(u^2\) part sums to \(O(Ku)\) by geometric decay in the interval index. The \(v_t\) part sums to \(O(\sqrt K Q_0/\beta)\) by the same square-root probability bound. Including the regularizer and smoothing yields
\[
 O\big(Ku H(Tb/(Ku))+\sqrt{KQ_0}\big).
\]
For \(Tb\le Ku\) the trivial cap is at most this expression. Take the better applicable order bound. This proves the upper half of (A) even when the containing interval touches a boundary.

## Lower proof checks and extension

It suffices to prove the prescribed-interval case. Use \(A=b/8\). All mean changes below decrease losses from \(m\) by at most \(A\). Deterministically hide one improved label to force \((K-1)A/2\) in average regret. For \(Q_0>0\) the following two tests complete the proof.

**Ordinary noise.** Put \(s^2=Q_0/(2T)\), take \(d\) equal to \(s\) clamped into \([s^2/(1-m),m]\), and set \(e'=s^2/d\). The support \(m-d,m+e'\) is feasible and \(\min(d,e')\ge\min(s,m,1-m)\). Under the null the lower atom has probability \(e'/(d+e')\). Under alternative \(i\) increase only its probability on label \(i\) by \(\delta/(d+e')\), where \(\delta=\min(A,s\sqrt{K/T}/8)\). Both probabilities change relatively by at most \(1/4\). The new variance is \((d-\delta)(e'+\delta)\le5s^2/4\), within budget even pathwise. Null-to-alternative KL per affected observation is at most \(4\delta^2/(3s^2)\) by the chi-square bound. The transcript KL averaged over the changed label is at most \(1/48\) by the chain rule. Pinsker and Jensen give average optimal pull fraction at most \(1/K+1/\sqrt{96}\). This forces order \(\min(Tb,\sqrt{KQ_0})\).

**Adaptive testing.** In the [checkpoint argument](LOWER.md) use singleton sets, reference means \(m-A/2,m,\ldots,m\), and for each changed label \(i>1\) use the atoms \(m,\ m-A/(1-p_j)\) with probabilities \(p_j,1-p_j\). Take the same weights and matching-prefix likelihood \(P\), with
\[
 v=\frac{Q_0 w_j}{A^2P_{j-1}},\qquad
 p_j=\min\{1-A/m,v/(1+v)\}.
\]
The second atom is nonnegative, the fixed mean is \(m-A\), and the variance on the prefix is at most \(Q_0 w_j/P_{j-1}\). Off the prefix or past the checkpoint use deterministic alternative means. A missed changed label leaves the public prefix intact even if the unobserved draw was exceptional. The update of \(P\) occurs after the action. No current action enters the kernel.

For any policy, fix its independent private seed and follow its resulting deterministic reference path. The probability that the observed history agrees through \(j-1\) is exactly \(P_{j-1}\) on that path. Thus expectation cancels the reciprocal probability in the variance charge **for each policy**. Averaging the seed and summing the weights, whose total is at most one, gives the prescribed cap. This proof neither supplies nor needs an almost-sure bound. The learner cannot be given the conditional variances as extra observations in this argument.

For clarity, write \(R\) for worst regret, \(\lambda=R/(KA)\ge1/4\), \(q_A=Q_0/(KA^2)\), \(a_0=\log(16\lambda)\), \(X=\log n\). At checkpoint \(t=\lfloor K e^x\rfloor\), the reference and alternative costs imply \(t\mathbb E_0P_t\le4R/A\). Hence \(1/P_t\ge e^{x-a_0}\) with probability at least \(1/2\). For a fixed reference path with visit times \(s_j\), put \(x_j=\log((s_j\vee K)/K)\). The reciprocal update on a visit is
\[
 W_j=\max\{W_{j-1}/(1-A/m),\,W_{j-1}+2e^{(x_j+x)/2}/q_A\}.
\]
For \(x\ge a_0\), the recursion for \(e^{a_0-x/2} W_j\) is dominated by the same recursion with initial value \(e^{a_0/2}\) and additive increment \(2e^{a_0+x_j/2}/q_A\). Denote these dominating endpoints by \(Y_j\). Coverage requires \(x\in[x_j,2\log Y_j]\) at the last visit. Starting with \([0,a_0]\), the union gains length at most
\[
 2\max\{-\log(1-A/m),\log(1+32\lambda/q_A)\}
\]
per visit by dividing \(Y_j\) by \(\max(Y_{j-1},e^{x_j/2})\). A gap between consecutive intervals only reduces this increment. Integrating over \(x\) uses a common reference distribution, even though each checkpoint defines a separate alternative. Summing reference costs over \(i>1\) gives
\[
 \log_+(n/(16\lambda))
 \le16\lambda\max\{-\log(1-A/m),\log(1+32\lambda/q_A)\}.                \tag{B}
\]

If \(\lambda\ge n/32\), (A) already follows. Otherwise the left side is comparable to \(H(n/\lambda)\). For \(\lambda<L\) this is at least \(L-\log L\gtrsim L\), and the maximum in (B) is \(O(\log(e+L/q_A))\). This gives the testing fraction, immediate also for \(\lambda\ge L\). If the first entry wins, \(A/m\le1/4\) and \(m/A\asymp c\), giving \(H(n/\lambda)\lesssim\lambda/c\). Then \(H(n/c)\le H(n/\lambda)+\log_+(\lambda/c)\lesssim\lambda/c\). If the second wins, \(H(n/\lambda)\lesssim\lambda^2/q_A\), hence \(H(n/\sqrt{q_A})\lesssim\lambda^2/q_A\) by the same inequality. Since \(q_A=64q\), rescaling back to \(b\) changes only constants. These alternatives force the final minimum in (A). Taking the maximum over the three tests bounds their sum up to a universal factor.

## Crossover checks

The following orders are in units \(Kb\).

* At zero budget the answer is 1. For \(0<q\le L\), put \(y=L/q\ge1\). Then \(z\sqrt{H(n/z)}\le L\sqrt{(1+\tfrac12\log y)/y}\). Multiplying the square root by \(\log(e+y)\) gives a bounded function. The order is \(1+L/\log(e+L/q)\).
* For \(q\ge L,\ z\ge n\), ordinary noise attains \(n\). For \(q\ge L,\ z<n\), put \(r=Q_0/(Ku^2)=(z/c)^2\). The orders for \(r\le h,\ h\le r\le h^2,\ r\ge h^2\) are respectively \(z\sqrt{H(n/z)},\ c h,\ z\). Indeed \(z\sqrt{H(n/z)}\) increases to \(n\) and is already \(\gtrsim L\) at \(z=\sqrt L\). Also \(ch\ge L\). When \(z\le c\), monotonicity gives at most \(c\sqrt h\), using the cap \(n\) if \(c>n\). When \(z>c\), the square-root expression is \(c\sqrt{r(h-\tfrac12\log r)}\). At \(r=h\) it is comparable to \(ch\), and at \(r=h^2\) the ordinary term \(z\) reaches \(ch\). If \(h=1\) the middle interval collapses.
* For fixed \(K,\ b=T^{-1/3},\ Q=4K b^2 L^2\), the variance ceiling is inactive both at \(m=1/2\) and at \(m=b/2\). The central interval forces order \(Kb L^{3/2}\). The known loss interval \([0,b]\) costs order \(Kb L\) because \(u=b\). Thus the location issue persists even after allowing for the maximum feasible variance.

## Spatial boundary

The checkpoint proof for a Matérn packing uses observed support membership and unchanged public means. Its cap argument remains valid for a policy querying noncenter sites. At fixed packing size \(M\), the width result matches the three scalar terms of the packing bound. In particular \(Q=M,\ b=B M^{-1/p}\) and polynomial \(Tb/M\) with polynomially growing \(M\) give order \(M\sqrt{\log T}\).

For the envelope over packings, \(M_*=(B/e_\infty)^p\) balances \(Tb_M\) and \(\sqrt{MQ}\). Above the crossing \(Tb_M\) decreases. Below it the logarithmic noise term relative to its value at the crossing is bounded by \(s^{-1/2}\sqrt{1+(1/p+1/2)\log s}\) for \(s=M_*/M\). If the crossing exceeds \(N\), use \(s=N/M\) and the second cap's multiplier \(s^{-1}(1+(1+1/p)\log s)\). The testing endpoint follows from the power \(M^{1-1/p}\) absorbing squared logarithmic ratios away from \(p=1\). At \(p=1\), \(q_M=QM/B^2\) gives \(\log(N/M)\le\log(e+L_M/q_M)+\log_+q_N\) when \(F=\sqrt{NQ}\), or \(T/M=(F/B)^3/q_M\) when \(F=Te_\infty\). These checks agree with the endpoint and dense-cloud reductions in the lower note.

The first unproved transfer is obtaining a small-diameter comparison set with controlled loss to the global optimum. The packing amplitude \(b_M\) bounds the chosen alternatives, whereas a general norm-ball function can vary by order \(B\) across the cloud. A local diameter bound alone does not compare distant cells. A label that switches representatives within a cell need not have a fixed conditional mean, and an erroneous elimination may cost \(TB\) times its probability. The stopped-run estimate only compares to a label retained in that run. A spatial proof must account for approximation, changes in representatives and loss from absent comparators using actual expected spend. For \(\nu>1\), even deterministic nearest-site substitution need not have error \(O(B\,\mathrm{radius}^{\nu})\) on an arbitrary cloud, since a smooth function can have nonzero first derivative. The sharp spatial upper rate remains open under this reduction.
