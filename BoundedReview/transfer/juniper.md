# The information cost on the leader slice

Write \(b=\max a_i,\ S=\{i:a_i=b\},\ g_i=b-a_i\) for a putative deterministic vector \(a\in\mathcal M\). Use natural logs and put
\[
 d(x,y)=
 \begin{cases}
 \log((1-x)/(1-y)),&y\ge x,\\
 \log(x/y),&y<x .
 \end{cases}
\]
The answer at \(a=\mu\) is
\[
 V(a)=\inf_{w\in[0,\infty)^{S^c}}\Big\{\sum_{i\notin S}g_iw_i:
 \sum_{i\notin S}w_i d(a_i,z_i)\ge 1/2
 \quad\forall z\in\mathcal M,\ z_S=b\mathbf1,\ \max z_i>b\Big\}.
\]
Use only strict challengers, even when the slice just touches a tie. Empty constraints give zero. This characterization applies to every class in the question. With \(R_T\) denoting expected gap regret, every admissible sequence has deterministic \(\liminf R_T/\log T\ge V(a)\). One sequence using only the horizon, class and observed rewards satisfies the uniform guarantee and, at every fixed interior deterministic instance,
\[
 R_T\le V(a)\log T+O_{K,a,\mathcal M}(\log\log(e^eT)).
\]

The constraints admit a finite list of convex minimization tests. On the slice \(F=\mathcal M\cap\{z_S=b\mathbf1\}\), retain precisely those \(k\notin S\) with \(\max_F z_k>b\). For each retained \(k\), minimize the left side over \(F\cap\{z_k=b\}\) and require the minimum to be at least \(1/2\). Indeed, moving a strict challenger toward \(a\) until \(z_k=b\) can only decrease every cost. Conversely, any such tie is approximable by mixing with a strict challenger for \(k\). The costs are continuous and convex in the second argument, as maxima of two negative logarithms plus their respective constants.

## Necessity

The greatest possible mass at \(x\) with mean \(y\) on \([0,1]\) is \(\exp(-d(x,y))\), by placing remaining mass at the appropriate endpoint. Also \(d(x,y)\ge |x-y|\). Thus \(w_i=1/(2g_i)\) is feasible and \(V\le K/2\).

For a fixed challenger \(z\), take independent coordinates and times realizing those masses. Let \(N_i\) be counts on the deterministic trajectory with the same random tape, and \(A=\{\sum_{i\in S}N_i\ge T/2\}\). The guarantee implies \(P_a(A)\to1\) since all outside gaps are fixed positive. On matching the trajectory on \(A\) the alternative incurs at least \(T(\max z_i-b)/2\). Its expected regret is \(O(\sqrt T)\), hence
\[
 O_z(T^{-1/2})\ge E_a[\mathbf1_A\exp(-\sum_i N_i d_i)]
 \ge P_a(A)\exp(-\sum_i E_a[N_i]d_i/P_a(A)),
 \qquad d_i=d(a_i,z_i).
\]
Along any subsequence attaining the deterministic liminf, take a further subsequence with all outside expected counts divided by \(\log T\) converging, possible by the guarantee. Taking logs in the probability bound gives \(\sum_i E_a[N_i]d_i\ge P_a(A)(\tfrac12\log T-O_z(1))\). Since leader costs vanish, the same limit satisfies every constraint, without needing a uniform bound on the alternative-dependent constants. This proves necessity including ties.

## A horizon policy

Write \(L=\log(eT),\ m=\lceil\log(eL)\rceil\). For \(T<K\) use the given policy. Otherwise sample each arm once to obtain \(a\). Use the given policy afresh on the suffix if either

* the closed sup-norm ball of radius \(r=1/L\) around \(a\) is not contained in \(\mathcal M\), or
* some positive gap is below \(1/m\).

On passing, choose feasible \(w\) with objective at most \(V(a)+1/L\). This can be measurable. Enumerate nonnegative rational vectors, using upward rounding for density in objective and taking the first within tolerance of the rational infimum. For fixed leader set and rational vector, existence of a violating challenger is Borel by writing both strict inequalities with margins \(1/n\) and projecting compact sets (restrict afterwards to the indicated leader set).

Freeze \(a\). For all subsequent instructions truncate at the horizon and restart the given policy afresh on the remaining suffix after the first observation differing from its frozen value, including the triggering pull in the prefix.

1. Play \(m\) probes per arm. Use fixed index order for both probe blocks.
2. Play \(\lceil L w_i\rceil\) probes of each nonleader.
3. Run epochs with even lengths
\[
 D_0=2K\lceil L\rceil,\qquad
 D_{j+1}=2\left\lceil\sqrt{TD_j}/2\right\rceil .
\]
In each, play apparent leaders cyclically on odd positions, continuing the cycle between epochs. Among even positions assign one probe per arm uniformly without replacement, independently between epochs. Fill remaining positions with any apparent leader. Schedule even the final epoch as if full.

Only \(O(\log(eL))\) epochs can start. While \(D_j<T/2\), we have \(\log(T/D_{j+1})\le\tfrac12\log(T/D_j)\) and \(D_{j+1}/D_j\ge\sqrt2\). Once \(D_j\ge T/2\), at most two epochs including that one are needed. Each started epoch after the first has a complete predecessor of length below \(T\), so the even slots always suffice.

For each fixed interior deterministic vector, the tests eventually pass, no discrepancy occurs, and the second block has length \(O_K(mL)\) because \(\sum w_i\le m(K/2+1)\). The apparent gap cost, also the true deterministic cost, is bounded by
\[
 K+Km+L(V(a)+1/L)+K+O_K(\log(eL)).
\]
This gives the claimed limsup. The bound is uniformly \(O_K(L)\) even on interrupted schedules as a bound on apparent gaps.

## Uniform control

Charge \(K\) for initialization and condition on those observations. The unused independent vectors retain their original laws. The restart costs \(O_{K,\mathcal M}(L+\sqrt Q)\) by conditioning on the stopping history. On passing the tests, write \(\delta=(\max_i\nu_i-b)_+\). Each prefix regret after initialization is bounded by
\[
 g_{I_t}+|a_{I_t}-\nu_{I_t}|+\delta.
\]
The middle terms sum to at most one in expectation, since each is bounded by the conditional discrepancy probability on a reached pull. Only the last term remains. Suppose \(\delta>0\) and fix a true best arm \(k\), so \(h=\nu_k-a_k\ge\delta\).

The first block costs at most \(Km\) in this term. Reaching the second requires all \(m\) probes of \(k\) to match, of probability at most \(\exp(-m\delta)\). Thus its contribution is \(O_K(mL\delta e^{-m\delta})=O_K(L)\), regardless of probe order.

Put \(\lambda=\max_{i\in S}|\nu_i-b|\). If \(r\delta\le\lambda\), the odd cycle controls the entire epoch phase. Its realized length is at most \(2K(N+1)\) where \(N\) counts odd plays of a leader attaining \(\lambda\). Since \(\lambda E N\le1\) by the discrepancy charge, the expected contribution is \(O_K(1/r)=O_K(L)\).

If \(r\delta>\lambda\), then \(k\notin S\). For \(\lambda>0\) let \(a'\) equal \(a\) except on \(S\), where \(a'_i=b-r(\nu_i-b)/\lambda\). Convexity and the ball test give
\[
 z=(r\nu+\lambda a')/(r+\lambda)\in\mathcal M,\quad
 z_S=b\mathbf1,\quad z_k-b\ge(r\delta-\lambda)/(r+\lambda)>0.
\]
For \(\lambda=0\) take \(z=\nu\). Outside \(S\), \(z_i\) lies between \(a_i\) and \(\nu_i\). Consequently the second block alone gives survival probability at most
\[
 \exp(-L\sum_{i\notin S}w_i d(a_i,\nu_i))\le e^{-L/2}
 \le 1/\sqrt T.
\]

Charge \(D_0=O_K(L)\) for epoch zero. To reach epoch \(j\ge1\) also requires matching arm \(k\) in epoch \(j-1\). Expose hypothetical independent schedules without stopping. At time \(s\), the match probability is at most \(v_s/(v_s+h^2)\) for \(v_s=\operatorname{Var}(Y_{sk})\), by Cauchy–Schwarz on the discrepancy event applied to \(Y_{sk}-a_k\). Averaging over the single uniform even slot and using concavity gives at most
\[
 \big(1+D_{j-1}\delta^2/(2Q)\big)^{-1},
\]
interpreted as zero for \(Q=0\). The probe slot is averaged on the hypothetical schedule, without conditioning on survival. Its match and all second-block matches involve disjoint times and independent scheduling randomness conditional on initialization, so their probability bounds multiply.

For \(Q>0\) put \(x_j=\delta\sqrt{D_{j-1}/(2Q)}\). Using \(D_j\le 2\sqrt{TD_{j-1}}\) for \(j\ge1\), the remaining expected contribution is at most
\[
 \sum_{j\ge1}\frac{\delta D_j}{\sqrt T(1+x_j^2)}
 \le 2\sqrt{2Q}\sum_{j\ge1}\frac{x_j}{1+x_j^2}
 =O(\sqrt Q),
\]
where both sums range only over epochs that would start without stopping. For predecessors below \(T/2\) the \(x_j\) grow by at least \(2^{1/4}\), so \(\min(x_j,1/x_j)\) sums geometrically on either side of one. At most one further term occurs. For \(Q=0\) the previous probe bound already gives zero. This proves the uniform guarantee. Taking each next length near the geometric mean of the preceding length and the horizon keeps this variance charge summable with just one probe per arm per epoch.

## Two effects of structure

**Shared evidence.** In \([1/4,3/4]^3\) impose \(|z_2-z_3|\le\varepsilon\) and take an interior \(a=(b,x,x)\), \(0<\varepsilon<g=b-x\). On the slice, when arm two rises to \(b\), arm three must reach at least \(b-\varepsilon\). The cheapest such tie has values \((b,b,b-\varepsilon)\), with the reversed pair for arm three. Put \(D=d(x,b)\) and \(D'=d(x,b-\varepsilon)\). Adding the two constraints yields \((D+D')(w_2+w_3)\ge1\), attained by equal weights. Thus \(V=g/(D+D')\), approaching half the unrestricted box coefficient \(g/D\) as \(\varepsilon\downarrow0\).

**A slice that just touches.**

In \([1/4,3/4]^2\) impose \(z_2\le 2z_1-1/2\). At the interior point \((1/2,3/8)\), arm two can tie on the leader slice but cannot win there, giving coefficient zero even though it wins elsewhere in the class. At \((b,3/8)\) for \(1/2<b<3/4\), the coefficient is \((b-3/8)/(2d(3/8,b))\), by approaching a tie from above. Replacing strict improvement by weak improvement would erase this discontinuity and overcharge the first instance.
