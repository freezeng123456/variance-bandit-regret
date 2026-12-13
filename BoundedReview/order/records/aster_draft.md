# The cost of an unknown variance promise

Put \(h=H/(sB)\), \(L=e^h\). The sharp constrained value is
\[
 (K-1)\big(1/\log 2+s\big)B+o(B).
\]
The lower bound holds even imposing both performance requirements only against their respective every-policy classes. The upper uses the on-policy classes. The infinity-only theorem supplies the \(1/\log 2\) contribution. The additional \(s\) and its **addition** to that contribution require a joint argument.

## Lower bound

Suppose the learner satisfies the order-one requirement. We can assume its infinity regret against every-policy kernels is at most \(C B\), for any fixed \(C\) strictly above the proposed coefficient, since otherwise the bound holds immediately.

Use the reference lower bound's deterministic environment with \(\delta=1/B\). For each \(i>1\), take both its order-one and infinity alternatives from that proof (same \(c\)). Each is legal under every policy for its own promise by the survival-density and Minkowski argument there. In particular the order-one alternative uses its own survival product on the public history, updated only at actual pulls of \(i\). No learner's strategy enters either kernel.

For this arm use the common reference times \(t_0=0,t_1,\ldots,t_N,t_{N+1}=T+1\). Write \(S_j^{(r)}\) for survival through pull \(j\) in alternative \(r\), evaluated on the reference trajectory, and \(d_j^{(r)}=-\log S_j^{(r)}\), starting at zero. Put \(U_\infty=CB,\ U_1=L\). The skipped-round estimate of the reference proof gives
\[
 \mathbb E_0\sum_{j=0}^N t_{j+1}S_j^{(r)}=O(B U_r).
\]
Indeed the skipped lengths weighted by survival cost at most \(U_r/\delta\) in expectation, and adding the starting times and one uses geometric decay by \(\delta\) at each pull. By Markov and a union bound, with reference probability \(1-O(1/B)\) simultaneously for both orders,
\[
 \log t_{j+1}\le d_j^{(r)}+\log U_r+2\log B \quad(0\le j\le N).
\]
Work on this event. The survival recursion for \(1\le j\le N\) is
\[
 d_j^{(r)}=\max\{d_{j-1}^{(r)}+\log B,\
 (1-1/r)d_{j-1}^{(r)}+\log t_j+B-\log c\}.
\]
Consequently \(d_j^{(\infty)}\le 2d_{j-1}^{(\infty)}+O(B)\), so \(\log t_{j+1}=O(B2^j)\) through the terminal time.

Set \(a=\lfloor (B-4\log B)/\log 2\rfloor\). For \(j\le\min(a,N)\) this last bound is \(O(H/B^3)=o(h)\). Thus \(N>a\), since otherwise the terminal time violates it. All of the first \(a\) pulls occur early enough that the order-one recursion gives
\[
 d_a^{(1)}\le a\log B+\log t_a+B-\log c=o(h).
\]
Here the second branch forgets the previous survival exponent. For the remaining pulls the order-one time bound gives \(d_j^{(1)}\le d_{j-1}^{(1)}+h+O(B)\). Its terminal constraint requires \(d_N^{(1)}\ge H-h-2\log B\). Hence
\[
 N\ge a+\frac{H-h-2\log B-o(h)}{h+O(B)}
   \ge (1/\log 2+s)B-o(B).
\]
Summing expectations on the common deterministic environment, each such pull costs \(1-2/B\), proving the claim.

## One policy

Use the reference public paired policy, with size parameter \(m=B\) for its warmup, \(A_0=\sqrt B\), \(b=1/\log B\). Replace the schedule by
\[
 A_{j+1}= b^3 A_j\min(A_j,L),\qquad
 n=\min\{j:A_j\ge T\}.
\]
Use any policy for small horizons where these choices are infeasible. Eventually \(b^3 A_0>1\) and the schedule increases, so the probabilities are feasible. Let \(k\) be the first index reaching \(L\). Through \(k\),
\[
 \log A_j=2^j\log(b^3 A_0)-3\log b .
\]
Thus \(k=B/\log 2+o(B)\), and after \(k\) the log increases by \(h+3\log b\) per level. Hence \(n\le k+\lceil H/(h+3\log b)\rceil\le(1/\log 2+s)B+o(B)\).

For either promise \(\mathbb EV\le Q\). The reference sections on public comparisons and leading-term accounting therefore apply unchanged to this increasing schedule. They use only the lower bound \(A_j\ge A_0\), the level count and the warmup for the switch and challenge costs. In particular, with \(N_j\) the entries of one optimal challenger at level \(j\), \(X_j=A_j\mathbb EN_j\), \(S=\sum_{j=0}^n X_j\), the total regret is bounded by
\[
 (K-1)n+O_{K,Q}(Bb+\sqrt B\,b^{-2})+2(1+b)S .
\]
The last term uses the reference telescoping incumbent bound, including \(A_n\ge T\) for the inactive level. Also \(X_0=O_K(\sqrt B)\).

For the optimal challenger's pair variance sums \(V_j\) defined in that bound, the same public-filtration noise estimate gives
\[
 b^2\mathbb EN_{j+1}\le\mathbb EV_j/A_j.
\]
Under the infinity promise, \(V_j\le Q\mathbf1_{\{N_j\ge1\}}\) almost surely under this interaction. Using \(A_{j+1}\le b^3A_j^2\) yields \(X_{j+1}\le bQX_j\), so \(S=O_K(\sqrt B)\) eventually. This proves the desired infinity upper bound.

Under order one, \(A_{j+1}\le b^3 L A_j\) yields \(X_{j+1}\le bL\mathbb EV_j\). The pairs across levels are disjoint, so \(S\le X_0+bLQ\). Thus the order-one regret is \(o(L)\), meeting the exact inequality eventually for each fixed \(K,Q,s\). Neither calculation uses an off-policy budget or knowledge of which promise holds.
