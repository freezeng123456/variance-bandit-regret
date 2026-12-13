# A finite list can cover an arbitrary family of variance promises

The [finite result](FRONTIER.md) extends to arbitrarily many simultaneous constraints, including a continuum. The number of possible promises may depend on T. The learner is given the family, including the target order, and can compute the infima below. No efficient oracle is claimed for arbitrary implicit descriptions.

## Statement

Use fixed \(K\ge2,Q>0\), \(H=\log T,\ B=\log H\). The policy minimizes worst expected regret at a target order with \(\lambda_*=1-1/r_*\). Every auxiliary promise is specified by a pair \((\lambda,W)\in[0,\lambda_*]\times[B,H]\), requiring regret at order \(r=1/(1-\lambda)\) at most \(e^W\). Insert \((\lambda_*,B)\) for scheduling. Define
\[
 h(y)=\inf_{(\lambda,W)}(W+\lambda y),\qquad
 F(y)=y+h(y),\qquad
 N=\min\{n:F^n(0)\ge H\}.
\]
Then the constrained minimax value is \((K-1+o(1))N\), uniformly over these families. The two budget conventions are the same as in the finite result. One can implement this guarantee with \(O(\sqrt B)\) supplied or synthesized constraints, a number that grows very slowly with T.

## Reducing the family

Put \(\varepsilon=\log B/\sqrt B,\ \alpha=B/(\varepsilon N)\). Work at sufficiently large horizons. The function h is nondecreasing and concave, \(h(0)=B\), and
\[
 B\le h(y),\qquad y/N\le h(y) \quad (0\le y\le H).
\]
Indeed all N increments on the original trajectory are at most \(h(H)\), so \(H\le N h(H)\), and concavity gives the assertion. As before \(B\lesssim N\le\lceil H/B\rceil\).

Group auxiliary slopes at most \(\alpha\) into one initial bin below \(\varepsilon/N\), then geometric bins with ratio \(1+\varepsilon\) up to \(\min(\alpha,\lambda_*)\). Include the right endpoint in the last bin if necessary. The ratio of the two cutoffs is at most \(B/\varepsilon^2\). Only \(O(\log B/\varepsilon)=O(\sqrt B)\) bins are needed.

Two elementary facts suffice.

1. The finite result holds uniformly for \(d=O(\sqrt B)\). In its lower proof the failure probability is \(O_K(d/B)\), and the common integer D costs \(O_Q(1+N\log B/B)\) per branch. In the upper proof the time discrepancy (7) and rounding have those same per-branch bounds. Everything after scheduling in the paired algorithm concerns one true promise at a time, with constants independent of d. Thus the total count error is \(O(N\varepsilon)\). The regret terms outside that count are still \(o(N)\).
2. Let \(G(y)=y+g(y)\) for any nonnegative, nondecreasing, concave g. Linearly interpolate its orbit from any starting point, writing x(t) for the result. Then x is convex, since its increments increase weakly. Concavity yields \(G(x(t))\ge x(t+1)\). If another increasing update L obeys \(L(y)\ge y+c\,g(y)\) on the remaining interval with \(0<c\le1\), then \(L(x(t))\ge x(t+c)\) by convexity. Thus its hitting time is at most \(1/c\) times G's integer hitting time, rounded up. Continue the interpolated orbit beyond H if needed, checking the inequality only until H is reached.

## Lower comparison using actual constraints

Take the true target and one actual constraint from each nonempty bin with W within \(\varepsilon B\) of the bin infimum. Write \(\overline F\) for this smaller list's update. It is at least F. Wherever slopes at most \(\alpha\) or the target suffice to attain or approximate h, one has
\[
 \overline F(y)-y\le(1+2\varepsilon)h(y).
\]
For a geometric bin the selected slope is at most \(1+\varepsilon\) times any slope in the bin. In the initial bin the extra slope costs at most \(\varepsilon y/N\). The excess intercept costs at most \(\varepsilon B\).

If \(\lambda_*\le\alpha\), this comparison holds everywhere. Otherwise let k be the number of steps needed for \(y\mapsto(1+\alpha)y+B\) from zero to reach H. Since \(\alpha\le1\) in this case,
\[
 k\le 1+\frac{\log(1+\alpha H/B)}{\log(1+\alpha)}
    =O(1+\varepsilon N).
\]
Once \(y\ge F^k(0)\) and \(y<H\), discarded high slopes cannot be needed. Otherwise \(h(y)\ge B+\alpha y\). By concavity the same inequality would hold throughout \([0,y]\), forcing \(F^k(0)\ge H\), a contradiction.

Start the comparison at \(F^k(0)\), with k zero when no slopes were discarded. Fact 2 with \(G=\overline F,L=F,c=(1+2\varepsilon)^{-1}\) gives \(N-k\le(1+2\varepsilon)\overline N+1\), where \(\overline N\) is the compressed count from zero. Thus \(\overline N\ge(1-O(\varepsilon))N\). The finite lower bound for this actual subset is a lower bound for the full task. The argument never takes a probability union over infinitely many laws.

## Upper comparison using stronger constraints

Set the synthetic target slope to \(\min(\alpha,\lambda_*)\), with scheduling intercept B. For each nonempty bin take its lower endpoint and the infimum of its W values. These are legitimate design parameters even if no single original law has those parameters. Smaller moment order enlarges the class. Smaller W tightens the allowance. Meeting a synthetic bin's requirement therefore covers every member of that bin. The synthetic target includes all discarded higher orders, and a regret of \(O(N)=o(H)\) for that target satisfies their allowances.

Each synthetic bin line is at least \((1-\varepsilon)h(y)\). For geometric bins use the factor \(1/(1+\varepsilon)\) before taking the infimum. For the initial bin subtract at most \(\varepsilon y/N\). The target line is exact if no slopes were discarded. Otherwise the additional line \(B+\alpha y\) can minimize only in an initial segment because it has the largest slope. It costs at most k steps while selected. Thereafter apply Fact 2 to \(G=F\), with L the synthetic update and \(c=1-\varepsilon\). The total synthetic count is at most \(k+\lceil N/(1-\varepsilon)\rceil=(1+O(\varepsilon))N\). Run the finite-list policy with that synthetic target and those bins. This proves the upper bound and actual simultaneous feasibility.

The reduction uses neither disclosure of realized variances nor random selection among promises. It does require a known family. Sending T to infinity with a fixed grid can give a different answer.
