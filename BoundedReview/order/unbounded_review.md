# Independent audit of retaining actual promises

I checked ALL_ORDERS.md, FRONTIER.md and the linked public paired theorem. For fixed K ≥ 2 and Q > 0, I find no counterexample to sufficiency. Write d for the allowed number of auxiliary constraints, excluding the target. Let M(A) denote the constrained target minimax value with family A, under either budget convention. If d/log B tends to infinity, uniformly over the supplied families, one can select an actual subset S of size at most d with
\[
  1-O_{K,Q}(\varepsilon+1/\log B)\le M(S)/M(A)\le1,
  \qquad
  \varepsilon=\max\{\sqrt{\log B/d},\ \log B/\sqrt B\}.
\]
The selected constraints can depend on the entire family. The bound concerns minimax values. A policy for S need not satisfy every constraint of A. The synthetic list used for simultaneous feasibility plays a separate role.

## Size and cumulative errors

Use the same cutoffs \(\varepsilon/N\) and \(\alpha=B/(\varepsilon N)\) as ALL_ORDERS with the new epsilon. The number m of nonempty bins is at most
\[
  2+\frac{\log(B/\varepsilon^2)}{\log(1+\varepsilon)}
  \le 2+4\log B/\varepsilon.
\]
For truncated ranges use just the initial bin if needed. Thus \(m/d=O(\varepsilon)\), \(m=O(\sqrt B)\), and \((1+m)\log B/B=O(\varepsilon)\). The same conclusions hold if d counts the target too. It is important to use m in the finite theorem, since d itself could exceed B.

For a compressed count L, \(L\gtrsim B\) and \(L\le\lceil H/B\rceil\). The lower Markov failure probability on the common deterministic reference is \(O_K((m+1)/B)\). Each survival recursion uses the same c and cap, so the exponent is nondecreasing in order even on a tape shared across all branches. The run padding, Jensen bound and terminal correction in FRONTIER give a common allowance of \(O_Q(1+L\log B/B)\) per branch. The decreasing sequence of active slopes uses each branch at most once. The same per-branch estimate on duration and rounding applies to the upper count. The total relative count loss is therefore \(O_{K,Q}(\varepsilon)\).

In the upper duration comparison, replacing \(\lambda>1-1/B\) by \(1-1/B\) decreases the numerator for any fixed positive intercept and interval. The relative denominator loss is \(O(1/B)\) on durations \(O(B)\), including at infinity. For a clipped auxiliary branch the new intercept is at least \(W/B\) eventually, so reducing it costs at most \(O(\log B)\) additional steps. Clipping only weakens the required moment order. The target branch uses its own uniform count bound. The paired-policy estimates after scheduling apply to one law at a time with no union over orders. The simple tuning leaves a relative regret error \(O_{K,Q}(1/\log L+(\log L)^2/\sqrt L)=O_{K,Q}(1/\log B)\). The count error alone does not justify an \(O(\varepsilon)\) regret remainder.

## Why actual members suffice

The target is always present. Empty auxiliary families give equality. In each nonempty bin take an actual member with intercept within \(\varepsilon B\) of its infimum. This exists by definition. Its line exceeds any line in its bin by at most \(\varepsilon B+\varepsilon\lambda y\) in a geometric bin or \(\varepsilon B+\varepsilon y/N\) in the initial bin. Since \(h(y)\ge\max(B,y/N)\) on \([0,H]\), taking the infimum over retained bins and the target yields \(\bar h\le(1+2\varepsilon)h\) wherever these suffice. This does not require a minimizing line.

If \(\alpha<\lambda_*\), the map with increment \(B+\alpha y\) reaches H in \(k\le1+O(B/\alpha)=O(\varepsilon N)\) steps. Otherwise take k zero. For \(F^k(0)\le y<H\) in the clipped case, \(h(y)\ge B+\alpha y\) would imply the same inequality on \([0,y]\) by concavity. This forces \(F^k(0)\ge H\), a contradiction. Even an infimum approached by slopes strictly above alpha is thus excluded there. Interpolating the orbit of the compressed update from \(F^k(0)\) gives \(N-k\le(1+2\varepsilon)\bar N+1\), with \(\bar N\le N\). The interpolated orbit is convex in time, while its update is concave in state, giving the claimed comparison before crossing H.

For the full-family upper bound use the synthetic bins from ALL_ORDERS. Infimal intercepts and left endpoint slopes dominate the promised classes and limits. The synthetic target has slope \(\min(\lambda_*,\alpha)\). If clipped, its line is active for at most the first k steps by slope ordering. The other synthetic increments are at least \((1-\varepsilon)h\), and the synthetic count is at most \(k+\lceil N/(1-\varepsilon)\rceil\). The full target and discarded higher orders are covered by this target's guarantee since \(N=o(H)\). The finite lower bound on S and the synthetic upper bound on A yield the displayed ratio. Both arguments also work for a single slope, repeated orders, and the endpoint orders one and infinity.
