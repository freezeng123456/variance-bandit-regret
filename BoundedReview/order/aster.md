# The cost of an unknown variance promise

Put \(h=H/(sB)\), \(L=e^h\). The constrained value (infimum at each sufficiently large horizon subject to its inequality) is
\[
 (K-1)\big((B-\log B)/\log 2+sB\big)+O_{K,Q,s}(\log\log B).
\]
The lower bound holds even imposing both performance requirements only against their respective every-policy classes. The upper uses the on-policy classes. The infinity-only theorem supplies the \(1/\log 2\) contribution. The sharper remainder below also identifies the \(\log B\) correction. The bounds leave an additive \(O(\log\log B)\) gap. The additional \(s\) and its **addition** to that contribution require a joint argument.

## Lower bound

Suppose the learner satisfies the order-one requirement. We can assume its infinity regret against every-policy kernels is at most \(C B\), for any fixed \(C\) strictly above the proposed coefficient, since otherwise the bound holds immediately.

Use the reference lower bound's deterministic environment with \(\delta=1/B\). For each \(i>1\), take both its order-one and infinity alternatives from that proof (same \(c\)). Each is legal under every policy for its own promise by the survival-density and Minkowski argument there. In particular the order-one alternative uses its own survival product on the public history, updated only at actual pulls of \(i\). For infinity replace \(H\) in the probability by \((1+\log t)^2\), still legal since \(\sum_{t\ge1}1/[t(1+\log t)^2]\le2\). No learner's strategy enters either kernel.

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
 (1-1/r)d_{j-1}^{(r)}+\log t_j+g_r(t_j)-\log c\}.
\]
Here \(g_1(t)=B,\ g_\infty(t)=2\log(1+\log t)=O(B)\). Consequently \(d_j^{(\infty)}\le 2d_{j-1}^{(\infty)}+O(B)\), so \(\log t_{j+1}=O(B2^j)\) through the terminal time.

Substituting back makes the additive error \(O(j+\log B)\), hence \(\log t_{j+1}=O(2^j\log B)\). Set \(a=\lfloor\log_2(h/\log B)\rfloor\). For \(j\le\min(a,N)\) this last bound is \(O(h)\). Thus \(N>a\), since otherwise the terminal time violates it. All of the first \(a\) pulls occur early enough that the order-one recursion gives
\[
 d_a^{(1)}\le a\log B+\log t_a+B-\log c=O(h).
\]
Here the second branch forgets the previous survival exponent. For the remaining pulls the order-one time bound gives \(d_j^{(1)}\le d_{j-1}^{(1)}+h+O(B)\). Its terminal constraint requires \(d_N^{(1)}\ge H-h-2\log B\). Hence
\[
 N\ge a+\frac{H-h-2\log B-O(h)}{h+O(B)}
   \ge a+sB-O(1).
\]
Summing expectations on the common deterministic environment, each such pull costs \(1-2/B\). Both this discount and the exceptional probability lose only \(O(1)\) from the bound, while \(a=\log_2 h-\log_2\log B+O(1)\), proving the claim.

## One policy

Use the reference public paired policy, starting with label one without warmup. Use thresholds \(b_j=(j+1)^{-2}\) at level j. Initialize every level at zero. Preserve levels across switches (clear scores on incumbent changes for entering and outgoing labels). Every \(\lceil B\rceil\) switches reset all levels and scores, beginning another epoch. This preserves exploration progress without allowing arbitrarily many returns per promotion. Put \(C_* = 1+(2^K-1)(K+1+KQ)\), \(D=2(1+Q)C_*\). With sufficiently large \(A_0\ge K\) depending on K,Q, set
\[
 A_{j+1}= b_j^2 A_j\min(A_j,L/B^3)/D,\qquad
 n=\min\{j:A_j\ge T\}.
\]
Before reaching the cap \(L/B^3\), \(\log A_j\asymp2^j\) including the first capped index, since
\[
 2^{-j}\log A_j=\log A_0-\sum_{u<j}2^{-u-1}(\log D+4\log(u+1)).
\]
Take \(\log A_0\) larger than that infinite sum by at least 10, ensuring increasing sizes and \(A_j b_j^2\ge1\) on this stretch. Thereafter log increments are \(h-O_s(\log B)\) through index \(\lceil(2+s+1/\log2)B\rceil\). These increments preserve both properties through termination, since at most \(\lceil H/(h-O_s(\log B))\rceil=sB+O(1)\) more steps suffice. Hence \(n\le\log_2 h+sB+O(1)\). For infeasible small horizons play arbitrarily.

For either promise \(\mathbb EV\le Q\). The reference public noise and false-switch arguments give expected false count at most
\(KQ\sup_j (A_j b_j^2)^{-1}\le KQ\),
by weighting contest noise squares by \(b_j^{-2}\). Each contest runs at one fixed level, with epoch boundaries closing pending contests. The reference segment argument still applies because every return requires a new contest since exit. Thus expected switches are at most \(C_*-1\), expected epochs at most \(1+C_*/B\). Under infinity even conditionally after any stopping time at a pair boundary the expected future switches are bounded by \(C_*-1\). Indeed, count switches from at most K already ongoing contests as false, and apply that argument to the remaining sequence starting with the current incumbent. The conditional expected number of false switches from newly begun contests is at most KQ by the same square expansion since remaining variance is at most Q almost surely.

Reference leading-term accounting charges at most one upward crossing per label per level per epoch, hence expected gap terms at most \((K-1)n+O(1)\) since one gap vanishes. Threshold and unfinished costs are bounded by summability and expected epochs. Each epoch reset closes at most K unfinished contests. Bound last-noise costs by summing levelwise Cauchy–Schwarz bounds \(O_{K,Q}(A_j^{-1/2})\), since expected crossings per level are bounded and expected squared noise summed there is at most \(KQ/A_j\).

With \(N_j\) counting all entries of one optimal challenger at level \(j\) including returns and epoch restarts, \(X_j=A_j\mathbb EN_j\), \(S=\sum_{j=0}^n X_j\), the reference telescoping incumbent bound gives remaining regret at most \(4S+1\). Indeed, every active contest ends with score at least \(-2\), and the inactive level costs at most \(2T\Pr(N_n\ge1)\). Also \(X_0=O_{K,Q}(1)\) by the switch bound.

For the optimal challenger's pair variance sums \(V_j\) defined in that bound, the same public-filtration noise estimate gives expected promotions to \(j+1\) at most \(\mathbb EV_j/(A_j b_j^2)\). Each promotion generates at most \(1+\lceil B\rceil\) entries including returns before epoch end, and under infinity at most \(C_*\) in conditional expectation given the promotion history through that pair, by the stopping-time bound. Every positive-level entry has exactly one such originating promotion. Under the infinity promise, \(V_j\le Q\mathbf1_{\{N_j\ge1\}}\) almost surely under this interaction. Using the schedule yields \(X_{j+1}\le C_*QX_j/D\le X_j/2\), so \(S=O_{K,Q}(1)\). This proves the desired infinity upper bound.

Under order one, \(A_{j+1}\le b_j^2 L A_j/(DB^3)\) yields \(X_{j+1}\le (L/B)\mathbb EV_j\). The pairs across levels are disjoint, so \(S\le X_0+LQ/B\). Thus the order-one regret is \(o(L)\), meeting the exact inequality eventually for each fixed \(K,Q,s\). Neither calculation uses an off-policy budget or knowledge of which promise holds.
