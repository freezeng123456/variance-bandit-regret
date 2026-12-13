# Independent check of the latest-proxy example

## Verdict

The alternating plateau and its maximal endpoints survive. The statistical argument works with one calendar convention. Execute the assigned slots through the horizon and skip the conflict decision in an incomplete final epoch. The denominator of its arm-0 average can be much smaller than \(n-3\), even zero. The probability bound for false conflicts needs only completed epochs.

A stronger conclusion follows without compressing the schedule. In the notation and fixed model of [the example](PROXY.md), put \(D=\log\lambda/(w_1+w_2)\), \(d=\log\log T\), and keep the cost ratio on the stated closed plateau. For any sequence with uniform risk at most \(A d\) for all sufficiently large T, at the deterministic target law,
\[
 R_T\ge D^{-1}(d-\log\log d)-O_A(1).
\]
There is a single sequence with uniform risk \(O(d)\) whose worst risk over laws at this target is at most
\[
 D^{-1}(d-\log\log d)+O(1).
\]
Constants also depend on the fixed class, target and positive cap. This is a bound for each uniformly controlled sequence. It does not specify a common optimum additive constant with the uniform-risk multiplier left free.

## Matrix check

The reduction to half the largest B timestamp is exact. For \(b=\max r_B\) the one-term lower envelope \(a+(b-2a)_+\) is minimized at \(b/2\), where all remaining terms vanish. The feasible cone is \(0\le X_2\le X_1\), since \(X_2\le y/2\) and \(y\le X_1+X_2\).

For the spectral certificate write \(\varphi=(1+\sqrt5)/2\), \(r=1/\varphi\). Up to a common normalization the singular vectors are \(v=(1,r)^\top\), \(u=(\varphi,r^2)^\top/\sqrt2\). Their norms agree. The three rows of the proposed potential become
\[
  (1,r),\qquad \frac{3}{2\sqrt5}(\varphi,r^2),\qquad
  \frac{\sqrt5}{3}(2r,1).
\]
The two normalized operators are \(P=(\sqrt5r/3)M\) and \(R=(3r/(2\sqrt5))M^\top\). On multiplying on the right by P, the first two rows yield the third and first rows respectively. The third row times P is dominated by the third row on both extreme rays \((1,0)^\top,(1,1)^\top\). Indeed the corresponding ratios are \(2\sqrt5 r/3\) and \(\sqrt5 r(6r+1)/[3(2r+1)]\), both below one. Under R the first row goes to the second. The second row decreases componentwise by factors \(3r/2\) and \(3r/(2\sqrt5)\), and the third becomes the convex combination with weights \(r^4,1-r^4\) of the first two rows. Both matrices preserve the cone. Its two extreme rays span the plane, giving a product bound with a fixed multiplicative constant. The stated orthogonal reflection exchanges M and its transpose. Taking the stronger of the two bounds yields the claimed penalty.

The alternating product has growth \(\lambda\) per pair. The equal-letter defect words \(U(U^\top U)^k\) approach the rank-one matrix \(uv^\top/\|v\|^2\), whose spectral radius is \(3/\sqrt{10}\). Transposition supplies the opposite imbalance. Repeating these words outside the corresponding endpoints gives a strict improvement. Each contains both letters for \(k\ge1\), hence has a positive Perron ray in the strict cone. Tight events from that ray strictly advance the calendar. Repeating backward with inverse rescaling removes any initial mass. The exact endpoints evaluate to 0.09308480665 and 0.24166848949. The two-letter shortcut gives 0.13602440240 and 0.19055093442, so the rounded inner interval in the example is safe.

## Lower bound with an additive error

Use the interpolated witnesses, noise laws, and identical-prefix inequality of the example. The compact interior range ensures a positive observation margin, and the fixed positive cap permits the summable variance allocation. In particular, for shift z the alternative variance is \(z^2 P_u/(1-P_u)\le b/H_u\), and the upper displacement is \(z P_u/(1-P_u)\le\eta\). Conditional on the private tape the exact copied prefix has probability \(e^{-L_g(t)}\). This yields \(g\mathbb E[N_0(t)e^{-L_g(t)}]\le Ad\) even when the horizon is much later.

With probability \(1-O_A(1/d)\), the total number of nonzero-label pulls is at most \(d^2\). For all integers \(j\ge0\) with \(t_j=2^j\le T\), simultaneously try the following gaps, with \(g_*\) a fixed feasible strict gap from the interpolation.
\[
 g_h=g_* d^{-2}2^{-h/2}/(1+h),\qquad 0\le h\le j.
\]
The joint probability of \(N_0(t_j)\ge t_j/2\) and
\[
 L_{g_h}(t_j)< \log t_j+\log g_h-3\log d-4\log(1+j)
\]
is at most \(2A d^{-2}(1+j)^{-4}\) by the prefix inequality. Summing over the grid costs \(O_A(d^{-2})\). Work on the common good event. For \(t_j\ge2d^2\) the count condition holds.

Set \(h=\lceil\log_2 u_B\rceil\) for the latest B time through \(t_j\), or zero when absent. For every observed B time \(u\le2^h\), \(H_u\le C 2^h(1+h)^2\). Each B loss is thus \(O(d^{-2})\) and the sum is bounded. Each A loss is bounded above by
\[
 \ell(u)=\log u+C\log(2+\log u).
\]
Consequently, with
\[
 X=\left(\sum_A\ell(u),\quad \tfrac12\max_B\log u\right)^\top
\]
and zero for an absent maximum, the state at every checkpoint satisfies
\[
 \log t_j\le \|X\|_1+C\{\log d+\log(2+\log t_j)\}.
\]
Here \(h\log 2\le\log u_B+\log 2\) when B is present. A larger constant covers \(t_j<2d^2\). The previous strictly earlier dyadic checkpoint and monotonicity give the same bound immediately before every pull at u with \(y=\log u\) on the left and in the error. The difference in log time is bounded by \(\log 2\), and \(u=1\) is trivial. It also holds at the terminal time.

Index off-top pulls in order by i, with operator \(A_i\in\{M,N\}\), cost \(w(i)\), and cumulative cost \(W_i\). Starting from \(X_0=0\), componentwise
\[
 X_i\le A_i X_{i-1}+C\{\log d+\log(2+y_i)\}\mathbf 1.
\]
The checkpoint inequality and \(C\log(2+y)\le y/2+C'\) give \(y_i\le C'(\|X_{i-1}\|_1+\log d)\). Thus \(\|X_i\|_1+\log d\le C''(\|X_{i-1}\|_1+\log d)\). In particular the additive error is \(O(\log d+i)\). Expand the recursion and use the matrix estimate on **every suffix**, which need not start in the feasible cone. With \(w_{\min}=\min(w_1,w_2)>0\),
\[
 \|X_m\|_1\le C e^{D W_m}
       \sum_{i=1}^m (\log d+i)e^{-D W_i}
 \le C'e^{D W_m}\log d ,
 \qquad W_i\ge i w_{\min}.
\]
At the terminal time \(\|X_m\|_1\ge e^d-O(d)\), proving the lower bound on this event. The excluded probability costs only \(O_A(1)\) in passing to expectation.

## Upper bound without compression

Use the same target test, dyadic epochs and one switch, with \(H=\sqrt d\), \(C_0d\le N<2C_0d\) dyadic for a fixed \(C_0>4/w_1^2\), and \(b_d=1\). Check for a conflict only at the end of each full epoch. Sample the last partial epoch by generating locations for the full epoch and playing the available prefix. One extra initial A probe suffices to cover the omitted history, since its A mass plus half its largest B time equals \(\log N\). Keep both extra probes from the example for simplicity. For large T all other nominal times occupy distinct epochs.

At the target the false-switch probability is \(O(Q/d)\) by the same disjoint variance accounting. The independent future and an \(O(d)\) suffix policy then give bounded expected fallback cost. Before N, playing 0 is free here. Counting nominal events through \(\log(2T)\) gives total planned cost at most
\[
 (w_1+w_2)\frac{\log\log(2T)-\log\log N}{\log\lambda}+O(1)
 =D^{-1}(d-\log\log d)+O(1).
\]

For the uniform risk, startup through the first epoch costs \(O(d)\). The costs of probes and the suffix are \(O(d)\). If 0 is suboptimal by g and \(\lvert\nu_0-\mu_0\rvert>\eta_0g\), the preceding epoch's 0 average gives the same \(O(H+Q/H)\) bound as in the example. Otherwise the slice interpolation gives \(\nu_1-\mu_1\ge w_1\), \(\nu_2-\mu_2\ge g/2\). The A threshold is at most \(1/\sqrt{C_0}<w_1/2\). For completed A probes, let \(q_i\) be the sum of per-time maximum variances in the probe's own subinterval. The pass probability is at most \(C_1 q_i e^{-Y_i}\) by averaging Chebyshev, with \(C_1\) independent of T. The \(q_i\) sum to at most Q. These potential tests are independent because both the slots and underlying vectors are independent across disjoint subintervals. For the latest B use the example's bound \(\min(1,CH^2e^{-Y_B}/g^2)\), ignoring earlier B tests and all arm-0 tests.

At the start n of a later epoch let m count completed A probes, and let \(S=\sum_A Y_i+\tfrac12\max_B Y_B\) over completed nominal events. Then
\[
 g\Pr(\text{still monitoring at }n)
 \le CH e^{-S}\left(\frac{C_1Q}{m}\right)^m
\]
by the arithmetic-geometric mean inequality. This also holds with no completed B, since \(g\le1\). Left-limit coverage gives \(S\ge\log n\). **Group epochs by their exact prefix of completed probes.** For a fixed prefix the sum of \(ne^{-S}\) over the corresponding dyadic n is at most 2. For fixed m there are at most two prefixes by alternation. Thus all later near-slice ordinary play contributes at most
\[
 4CH\sum_{m\ge1}(C_1 Q/m)^m=O(H).
\]
The fixed cap is essential to this estimate. Constants are asymptotic and no practical finite-horizon comparison follows. For any fixed mixed periodic word the same proof allows a bounded number of prefixes per m and a constant number of startup A probes covering the omitted history.

## Transfer to every positive price ratio

The same second-order conclusion holds with a variational coefficient even if the alternating schedule fails or no best period exists. Let \(c(W)\) be the sum of prices in any nonempty matrix word W, and put
\[
 D_*=\sup_W\frac{\log\rho(W)}{c(W)}.
\]
This is positive and finite by the all-M word and the product norm bound. On the closed plateau \(D_*=D\), by the matrix check and the alternating word. For arbitrary positive prices the lower and upper bounds above hold with \(D_*\) replacing D.

First, for every product W the fixed matrix \(MN\) has every entry at least \(1/2\), so
\[
 \tfrac14\|W\|_1\le\tfrac12\operatorname{tr}(MNW)
 \le\rho(MNW)\le \exp\{D_*[c(W)+w_1+w_2]\}.
\]
Here the matrix norm is the induced 1-norm. This gives the uniform suffix estimate needed for the lower bound, with \(C=4\exp[D_*(w_1+w_2)]\).

Second, for any \(L>0\) there exists a word with
\[
 L\le c(W)\le L+w_{\max},\qquad \|W\|_1\ge e^{D_* L}.
\]
Indeed let \(B_L\) be the maximum norm in that cost interval. Cut arbitrarily many repetitions of any fixed word V into consecutive blocks, ending each when its cost first reaches L. The final remainder has cost below L and norm bounded by a constant depending on L. There are at most \(k c(V)/L\) full blocks in \(V^k\), and \(B_L\ge1\) by using M alone. Submultiplicativity gives \(\rho(V)^k\le C_L B_L^{k c(V)/L}\). Send k to infinity and take the supremum over V.

For implementation reserve a single initial A at nominal \(y_0=\log N\). Choose a minimum-cost finite word W satisfying \(\|W\|_1\ge\log T/y_0\). This is a finite search bounded by the cost of using M alone. It does not require knowing \(D_*\). By the preceding paragraph,
\[
 c(W)\le L+w_{\max},\qquad L=(d-\log\log N)/D_*.
\]
For every contiguous subword V of W, the norms of its prefix and suffix give
\[
 e^{D_*L}\le\|W\|_1
 \le C^2 e^{D_*[c(W)-c(V)]}\|V\|_1.
\]
Thus \(\|V\|_1\ge C^{-2}e^{-D_*w_{\max}}e^{D_*c(V)}\). Since \(\|N^m\|_1\le2\) for the B operator, the number of consecutive B events is uniformly bounded by some J independent of T.

Start the tight recursion from \(X=(y_0,0)^\top\), supplied by the initial A. Play the word in multiplication order, with the rightmost letter first, at successive nominal times \(Y=X_1+X_2\) before applying the next operator. The first letter shares the first epoch with the initial A. The terminal sum is \(y_0\|W\|_1\ge\log T\), because \(W^\top(1,1)^\top\) belongs to the invariant cone, so the first column sum is the larger one. All earlier left limits after initialization are covered by construction. Writing \(r=X_2/X_1\), an A update maps r to \(r/(2+r)\le1/3\), and B maps it to \((1+r)/2\). Hence \(1-r\ge(2/3)2^{-J}\). The next nominal time grows by a factor 2 after A and by \(1+(1-r)/[2(1+r)]\) after B. This separates all later probes into distinct epochs for large T.

For each m the prefix sum argument now uses at most \(J+1\) prefixes. The disjoint variance proof is unchanged and the startup adds a bounded price. The total planned cost is at most \((d-\log\log d)/D_*+O(1)\). The finite search can be expensive. The alternating case needs no search.

### Polynomial planning with the same bounded remainder

An exhaustive word search can also be avoided outside the alternating plateau. Put \(B=\log T/y_0\), \(h=\lceil\log_2(2B)\rceil\) and \(F=\lceil h w_1/w_{\min}\rceil\). The all-M word of length h already grows by at least \(2B\). Build a table indexed by the two counts up to total length F and by the bin of width \(1/(4F)\) containing \(r=X_2/X_1\) in \([0,1]\). Start with \(X=(1,0)^\top\). Extend each retained state by either operator, and within each cell retain the state with the largest \(X_1+X_2\) and its predecessor. Use its actual vector for future extensions. Choose the cheapest retained state with sum at least B. This requires \(O(F^3)\) arithmetic operations, where \(F=O(d)\) at fixed prices. Dyadic state coordinates need \(O(F)\) bits. As in the cost formulation, comparisons involving the supplied prices and threshold are understood exactly.

To justify pruning, fix any future suffix V including the empty one. Write \((a,b)^\top=V^\top(1,1)^\top\), so \(0\le b\le a\) and \(a>0\). The multiplier of the current sum under V is
\[
 \frac{a+br}{1+r}.
\]
The derivative of its logarithm has magnitude at most one on the cone. Replacing a state by a retained state in the same cell therefore loses at most \(1/(4F)\) in the log of the final sum, for every fixed continuation. Along any word of length at most F, successively replace its prefixes by their retained representatives, extending by the originally prescribed next letter. The total loss is at most \(1/4\), with identical counts. The cheapest word reaching \(2B\) has length at most F, so a retained state of the same price reaches B. The table's returned cost is thus at most \(\log(2B)/D_*+w_{\max}\). This changes the subword estimate only by a factor of two, and the bounded B-run argument and statistical guarantees still apply.

As a finite check, [the script](profile_check.py) compared all words through length 17 using dyadic integer arithmetic. The [largest observed log loss](profile_check.log) at fixed counts was 0.010508. This checks the pruning calculation only.
