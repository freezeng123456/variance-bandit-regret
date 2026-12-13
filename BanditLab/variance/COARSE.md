# A queue with variable precision

Use the fixed smooth-manifold cloud model of [the common proxy proof](../noisy_upper.md). Let \(v_t\) be nonnegative and predictable before choosing the next arm, with \(\sum v_t^2\le V\) almost surely. The conditional observation error is centered and \(v_t\)-sub-Gaussian. This construction uses m and V. Let \(p=m/\nu\), \(a_j=B2^{-j\nu}\), \(H=\min(T,N)\) and \(D=B H^{(1-1/p)_+}\). Write \(M_j\) for the full-cloud occupied count. For an integer J choose \(b=a_J\) and \(K_b=(B/b)^p\). The following estimate works even on a predictable subsequence of calls with a deterministic bound n on its length, allowing gaps and pauses in that subsequence. Assume \(K_b\le C H\). Then the expected cumulative gap of the queue on those calls is at most
\[
                C\{D+n b+\sqrt{V K_b}\}.                               \tag{1}
\]
Constants can depend on the fixed geometry, kernel and smoothness. At V = 0 the square root term vanishes. H deliberately uses the full horizon. The subsequence need not use its entire allowance.

## Precision rather than repetition counts

Use the same best-first queue, with spatial depth at most J, local pivot designs, within-cell filtering, successor priorities and fresh terminal fits on each revisit. Each completed batch uses a fresh block for every pivot. The target precision per pivot at depth j and terminal counter l is
\[
              P_{jl}=2^l a_j^{-2}(1+\log(a_j/b)),
\]
with l zero before J. For each call take weight \(w_t=\min\{v_t^{-2}, P_{jl}-\sum_{s<t}w_s\}\) until reaching this target. Sums in this rule are local to the current block. At zero proxy take the entire residual. Divide the weighted sum of observations by the target. Never use an incomplete fit. A batch can be paused and resumed.

For a pivot,
\(\sum w_t^2 v_t^2\le \sum w_t\le P_{jl}\).
The conditional exponential process of the weighted noise, stopped when the pivot completes or at the horizon, gives
\[
 \Pr(\text{completed and }|\widehat f_i-f_i|>x\mid\text{batch start})
                  \le 2\exp(-P_{jl}x^2/2).
\]
The weights and choice of the next pivot are predictable at each step. Completion itself can depend on observed noise. This is a joint probability bound, with no conditioning on completion. The same statement holds if another procedure interrupts between calls. For a pivot with r paid calls and squared-proxy expenditure \(V_i\), every call except possibly the last has uncapped inverse variance weight. Cauchy–Schwarz gives
\[
                        r\le 1+\sqrt{V_i P_{jl}}.                    \tag{2}
\]
This includes incomplete pivots.

The linear interpolation bound and a sufficiently large fixed margin \(d_j=C_0 a_j\) yield the following for \(h=1,2\), writing \(z_G=(\sup_G|S-f|-d_j)_+\) on completion and zero otherwise,
\[
 \mathbb E[z_G^h\mid\text{batch start}]
      \le C a_j^h (b/a_j)^8 \exp(-4\,2^l).                            \tag{3}
\]
This follows by integrating the preceding tail over the bounded number of pivots, increasing the margin constant to cover the interpolation error and give the stated exponent. Exactly the same bound holds for the excess over *half* the margin after a further constant increase.

## Accounting with a random block length

By the marked-path proof in the common-proxy note, at every call
\[
             g(x)\le C_1 a_j+3Z+z_{\rm parent}.
\]
Here Z sums excesses on the marked path and has expectation \(O(b)\) by (3). Indicators of a marked start are predictable, and at most one such start occurs per \((j,l)\). Therefore the Z term costs \(O(n b)\).

For the parent term, the ones in (2) produce at most a fixed multiple of \(\sum_G z_G\) over selected parents, since a parent has a bounded number of immediate child pivots. Its expectation is \(O(n b)\) by (3) and at most n starts. For the square roots in (2), pathwise Cauchy–Schwarz and the bounded ratio of child to parent precision give a bound
\[
                   C\sqrt{V\sum_G P_{jl} z_G^2}.
\]
The expected inner sum is \(O(K_b)\). Indeed there are at most \(M_j\le C K_b(b/a_j)^p\) spatial starts for each j and l, and multiplying (3) by \(P_{jl}\) gives the summable factors
\(2^l e^{-4\,2^l}(b/a_j)^8(1+\log(a_j/b))\). Jensen's inequality gives the square root term in (1). This avoids conditioning on the length of a child block.

Call a gap good if \(g(x)\le 2C_1 a_j\), so excessive gaps are already covered by twice the preceding error terms. Good terminal calls cost \(O(n b)\). For good preterminal first visits within each pivot block apply the first-visit bound from [the queue](../noisy_upper.md), including its chart-volume estimate at \(p=1\). This costs \(O(D)\). The extra good calls before J cost at most
\[
         C\sqrt{ V\sum_{j<J} M_j (1+\log(a_j/b))}\le C\sqrt{V K_b}
\]
by (2) and geometric summation. This proves (1).

## Two applications

Set \(w_\infty=B^{p/(p+2)}(V/T^2)^{1/(p+2)}\). When \(w_\infty\ge B\) the oscillation bound suffices. Otherwise choose J so that \(b\) is within a factor \(2^\nu\) above \(\max(B H^{-1/p},w_\infty)\).

* If \(H=T\) or \(w_\infty\ge B N^{-1/p}\), use the full horizon. Then \(T b\le C(D+T w_\infty)\) and \(\sqrt{V K_b}\le T w_\infty\). If H = T and \(w_\infty< B H^{-1/p}\), even \(T w_\infty\le D\). These bounds give the sharp ordinary cumulative order for the box and the large-cloud regime. On a continuous box use a finite grid as in the earlier proof, with at least T points. For a continuous compact smooth manifold take a sufficiently fine finite net and use the same uniform modulus from ambient extension.
* If \(N<T\) and \(w_\infty<B N^{-1/p}\), put \(u=\sqrt{V/N}\) at V positive. Here \(b=a_J\) denotes the rounded queue target. Use the exact cutoff \(b_0=B N^{-1/p}\), so \(b_0\le b<2^\nu b_0\). The rounds with \(v_t^2/u\ge b_0\) number at most \(Nu/b_0\), so on just those rounds the estimate gives \(C(D+\sqrt{VN})\). The other rounds require greater precision and use the separate [finite-arm index](ARMS.md) with staged interpolation.

All bounds are for the fixed objective. In particular no Gaussian prior on that objective is imposed.

