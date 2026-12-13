# Independent check of the promise menu

I found no failure in the fixed-menu upper bound in [FRONTIER](FRONTIER.md). The paired proof in [THEOREM](../reconstruction/THEOREM.md) applies because the schedule is deterministic, all pair probabilities are fixed before either reward, and it uses each on-policy norm separately. The shift by \(\log A_0\) changes the intercept by \(+\kappa_i\log A_0\). Clipping is legal by norm monotonicity. In the duration comparison, flooring the reference run lengths does give a total of at most \(N\), including equality at the endpoint. No uniformity over growing menu sizes follows from that rounding argument alone.

Below is a stronger version. The auxiliary menu can have **arbitrary size**, even a known set with unattained infima, and **any positive limits** \(U_i\le T\). The strongest target remains distinguished. Infima over known sets are mathematical operations here, with no computation claim. Use \(W_i=\max(B,\log U_i)\), \(W_d=B\) and the same \(F,N,H,B\), with infima replacing minima. Write \(h=F-\mathrm{id}\), \(\ell=\log N\), \(\eta=\log B/B\). For every feasible menu the value lies between
\[
 (K-1)N-O_{K,Q}(N\eta)
 \quad\text{and}\quad (K-1)N+O_{K,Q}(N\eta+N^{3/4}).
\]
The upper bound needs no clipping of the orders. There are constants depending only on fixed \(K,Q\) such that \(\inf_{i\ne d} U_i\ge(K-1)N+C(N\eta+N^{3/4})\) suffices for feasibility and \(\inf_{i\ne d} U_i\ge(K-1)N-C'N\eta\) is necessary. Feasibility inside this window is unresolved.

## Orbit comparison

For an increasing concave map \(D=\mathrm{id}+u\) with \(u>0\) nondecreasing, linearly interpolate its orbit \(x(j)=D^j(0)\). Then \(x\) is increasing and convex and \(D(x(t))\ge x(t+1)\). Consequently a move from \(y\) to at least \(y+pu(y)\), \(0\le p\le1\), gains at least \(p\) in inverse time \(x^{-1}\). This also works for an orbit started above zero. Every map used below has these properties. We have \(B\le N\le\lceil H/B\rceil\) for large horizons by comparison to \(2y+B\) and \(y+B\), hence \(\ell\le B\).

## Upper bound

For constructing the policy assume \(U_i\ge N\). Keep the paired policy with \(\lceil\sqrt N\rceil\) warmup readings per label. Use
\[
 A_0=N^{3/4},\qquad b=\max\{1/B,e N^{-1/4}\},\qquad
 A_{j+1}=b^3\inf_i U_i^{1-\lambda_i} A_j^{1+\lambda_i},\qquad U_d=N.
\]
For \(y=\log(A/A_0)\), the update is the minimum of maps with slopes \(1+\lambda_i\) and intercepts
\[
 g_i=(1-\lambda_i)\log U_i+3\lambda_i\ell/4+3\log b
 \ge(1-\lambda_i)(\log U_i-3\ell/4)+3.
\]
Take the closure of the auxiliary parameter pairs for this minimum. Thus \(3\le g_i\le W_i\) eventually. Growth, warmup fit and total challenge probability \(\le(K-1)/A_0\) are uniform. Follow this shifted orbit up to its first value at least \(H\), which more than suffices for stopping. Its endpoint is at most \(F(H)\). Active slopes are nonincreasing with ties resolved consistently, with the top branch first if tied.

For a contiguous group of steps choose \(s\ge1\) so every active update satisfies
\[
 s y_{j+1}\ge s y_j+(1-6\eta)h(s y_j).
\]
It suffices that \(s g_i\ge(1-6\eta)W_i\). For group endpoints \(a,c\) in unscaled coordinates, steps ending at \(s y_{j+1}\le c\) number at most \((x^{-1}(c)-x^{-1}(a))/(1-6\eta)\), using the orbit of \(F\). When \(s>1\) and \(\lambda_i\ge q>0\), the remaining steps number at most \(1+\log s/\log(1+q)\). After the first remaining step the state exceeds \(c/s\).

* For \(\lambda_i N>B/8\) use one group with \(q=B/(8N)\) and \(s=4B\). If \(W_i=B\), then \(s g_i\ge B\). For larger \(W_i\) and \(\lambda_i\le1-1/B\) use \(g_i\ge(1-\lambda_i)W_i/4\). Above this order cutoff compare to the target map directly, since \(s g_i\ge B\) and \(\lambda_i\ge(1-1/B)\lambda_d\). The loss is \(O(N\eta)\).
* For \(\lambda_i N\le B/8\) one has \(g_i/W_i\ge1-4\eta-2\lambda_iN/B\). For \(W_i>B\) this follows from \(g_i\ge(1-\lambda_i)W_i-3\log B\). For \(W_i=B\) use \(g_i\ge(1-\lambda_i/4)\ell-3\log B\) and \(B-\ell\le\log B+\lambda_iN\) by \(H\le BN(1+\lambda_i)^N\). Take \(s=1\) when \(\lambda_iN\le1\). Otherwise use dyadic groups \((q,2q]\) starting at \(q=B/(16N)\) and halving, cut off at \(1/N\). Set \(s=(1-4qN/B)^{-1}\), giving \(s g_i\ge(1-6\eta)W_i\). Each of \(O(\log B)\) groups costs \(O(1+N/B)\) extra steps.

The inverse-time differences telescope to at most \(N+1\). All tails together cost \(O(N\eta)\), so the stopping level satisfies \(n\le N+O(N\eta)\).

In the notation of THEOREM, expected false switches are \(O_{K,Q}(1/(A_0b^2))=O_{K,Q}(N^{-1/4})\), and the sum of outgoing gaps in expectation is \(O_{K,Q}(N^{-1/2}+N^{-1/4})\). Hence all challenger charges including warmup cost at most \(n(K-1)+O_{K,Q}(N b+N^{3/4})\), with last-noise contribution \(O_{K,Q}(\sqrt{n/A_0})\). For each promise separately, disjoint level spends of the fixed optimal challenger and sequence Hölder give
\[
 S/U_i\le O_K(A_0/U_i)+bQ(S/U_i)^{\lambda_i}.
\]
At one the last power is interpreted as one, at infinity it is linear. Using \(y^\lambda\le1+y\) gives \(S/U_i=O_{K,Q}(N^{-1/4}+b)\) uniformly. The incumbent charge is at most \(2(1+b)S+1\). Hence for each promise
\[
 R_i\le(K-1)N+O_{K,Q}\big(N\eta+N^{3/4}+bU_i\big).
\]
This gives the target bound and the sufficient feasibility condition by moving the \(O(b)U_i\) term to the other side. Below that sufficient threshold, if any policy is feasible then \(R_d\le\inf_{i\ne d}U_i\) by class nesting. Thus the target upper bound holds there too. Nesting likewise turns the lower bound into the necessary feasibility condition.

## Matching lower bound for arbitrary menus

Relax auxiliary limits below \(H\) to \(H\) for this argument, leaving \(F,N\) unchanged. Keep the common reference and alternative construction of FRONTIER. Assume \(R_d\le KN\) and use \(U_d=N\) in the tape estimates. Retain the target plus one actual auxiliary promise within 1 of the infimum of \(W\) in each nonempty bin. Use one bin for \(\lambda\le1/(BN)\), then geometric bins of ratio \(1+1/B\) through \(\min(1,B^2/N)\), omitting higher auxiliary orders. There are \(O(B\log B)\) representatives. Let \(h_c\) be their minimum increment, including the target.

Write \(x_j=F^j(0)\). For \(y<H\), \(y\le N h(y)\) by the enclosing orbit interval. Thus \(h_c(y)\le(1+1/B)h(y)+1\) whenever the binned slope range supplies the infimum, including limits within bins. If \(B^2/N<1\), compare **all** slopes above \(B^2/N\), including the target if applicable, to all slopes below or at that cutoff. The higher range can supply the strictly smaller infimum only on an initial interval by slope ordering. On this prefix \(h(y)\ge B+(B^2/N)y\), so at most \(1+\log(1+BH/N)/\log(1+B^2/N)=O(1+N/B)\) original steps are needed to exit or hit \(H\). This argument compares infima of the two ranges directly, avoiding any need to realize a limiting promise.

On a common reference tape, with probability \(1-O_K(1/B^2)\), all retained sums of \(z\) are at most \(B^5 U_i\) by Markov and a union bound. Mark a real pull bad if some retained \(z>B^8U_i/N\). There are at most \(N/B\) bad pulls. Put \(D_0=B-\ell+C_Q\log B\) with sufficiently large constant, and use the faster map \(D(y)=y+h_c(y)+D_0\). For each retained i the FRONTIER recursion bounds the exponent after a good pull by \((1+\lambda_i)s+W_i+D_0\), since its additive term is at most \(B+\log(B+z/c)\). A bad pull costs at most an extra \(B\), since \(\log U_i\le W_i\) and \(\ell\le B\). The terminal correction is at most \(W_i+D_0\).

For \(n\) real pulls and \(m\) bad ones, follow the minimizing sequence of \(D\) for \(n+m+1\) steps. Give each good pull one step, each bad pull two and the terminal correction one. The exponent compared at each pull is that of the **last** index assigned to it. Ordered slopes and the exact survival recursion ensure it can only decrease on switching indices. On a bad pull the first step supplies at least \(B\) extra even if its index differs. Thus \(D^{n+m+1}(0)\ge H\).

Finally, interpolate the orbit of \(D\) starting at \(x_k\) just after the omitted prefix. Each original step from \(x_j\), \(j\ge k\), gains at least
\[
 h(x_j)/(h_c(x_j)+D_0)\ge1-1/B-(1+D_0)/h(x_j)
\]
in this faster orbit's inverse time. Stop at \(j=N-1\) as an endpoint, before the last original step, so the faster orbit requires at least this accumulated time to reach \(H\), also when started at zero. The total loss is \(O_Q(N\eta)\). Indeed if \(B-\ell\le4\log B\), use \(h\ge B\). Otherwise set \(a=(B-\ell-2\log B)/N>0\). While \(h(x_j)\le B^2\), every active line has \(W_i\le B^2\) and hence \(\lambda_i\ge a\) by \(H\le W_iN(1+\lambda_i)^N\), valid also in the closure. Therefore \(h(x_j)\ge B(1+a)^j\) on that initial segment. The reciprocal sum is at most \((1+a)/(Ba)+N/B^2\), and \(1+D_0=O_Q(aN)\). This proves the loss bound. Subtract the bad pulls and terminal step, integrate and sum on the reference as in FRONTIER.
