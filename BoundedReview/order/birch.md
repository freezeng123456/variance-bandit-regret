# The simultaneous price of the mean promise

Put \(L=H/(sB)\) and \(C_s=s+1/\log 2\). For fixed \(K,Q,s\) as specified,
\[
 \inf_{\pi:R_1(\pi)\le e^L} R_\infty(\pi)
     = (K-1)(C_sB-\log B/\log 2)+O_{K,Q,s}(\log B/\log\log B).
\]
The bounds below hold horizon by horizon for large \(T\), hence also for sequences satisfying the constraint eventually. The lower bound holds even with **both** risks restricted to kernels legal for every policy. The isolated infinity theorem gives only the \(1/\log 2\) coefficient. The extra \(s\) is additive because the two promises constrain successive portions of the same sampling trajectory.

## Lower bound

Use risks restricted to universally legal kernels. Assume \(R_\infty\le K C_s B\), since otherwise the desired lower bound already holds. Use the deterministic reference of the theorem's lower bound with \(\delta=1/B\). For each \(i>1\) adapt that section’s alternatives, one with \(r=\infty\), one with \(r=1\). In each case the same public zero-prefix construction applies with \(c=\min(1/2,Q/3)\). Its variance is at most \(p_t\) while active and zero afterwards. For infinity change to \(p_t=\min\{\delta,c/[t(1+\log t)^2]\}\), summing pathwise to at most \(2c\) by integral comparison. For order one, survival density \(S\) against the deterministic reference gives \(\mathbb E_{\rm alt}v_t\le\mathbb E_0 S p_t\le c/(Ht)\). Both arguments hold for every policy.

Fix \(i\). On its reference play times \(t_1,\ldots,t_N\), set \(t_{N+1}=T+1\). Write \(a_j,d_j\) for the negative log survival after play \(j\) under the infinity and order-one alternatives respectively, starting at zero. For large \(T\), writing \(h_j=B+\log t_j-\log c\), the two kernels give
\[
 a_j=a_{j-1}+\max\{\log B,\log t_j+2\log(1+\log t_j)-\log c\},\qquad
 d_j=\max\{d_{j-1}+\log B,h_j\}.
\]


The reference theorem's skipped-round estimate and geometric absorption apply separately. For either log survival \(f\), the expectation under the reference of \(\sum_{j=0}^N t_{j+1}e^{-f_j}\) is at most \((R_r/\delta+1/(1-\delta))/(1-\delta)\), using its corresponding risk. By Markov with a factor \(B\) and a union bound, with reference probability \(1-O(1/B)\) both
\[
 \log t_{j+1}\le a_j+O(\log B),\qquad
 \log t_{j+1}\le d_j+L+O(\log B)
\]
hold for every \(0\le j\le N\).

Work on this event. The first inequality gives \(a_j\le 4a_{j-1}+O(\log B)\), hence \(a_j=O(4^j\log B)\). Thus \(\log(1+\log t_j)=O(j+\log B)\), improving the recursion to \(a_j\le2a_{j-1}+O(j+\log B)\). Dividing by \(2^j\) and summing gives \(a_j=O(2^j\log B)\). Set \(k=\lfloor(B-\log B-\log\log B)/\log 2\rfloor\). If \(N\le k\), then \(a_N=O(H/B)\), contradicting the first terminal inequality. Thus \(N>k\) and \(d_k\le h_k+k\log B=O(H/B)\). From the second inequality,
\[
 d_{j+1}\le d_j+L+B+O(\log B)\quad(j<N),
 \qquad d_N\ge H-L-O(\log B).
\]
It follows that
\[
 N-k\ \ge\ \frac{H-L-O(H/B+\log B)}{L+B+O(\log B)}
 \ \ge\ sB-O_s(1).
\]
Taking expectations and summing across arms on the deterministic reference, with each such play costing \(1-2/B\), yields \((K-1)(C_sB-\log B/\log 2)-O_{K,Q,s}(\log\log B)\).

## A single policy

Use the reference's public paired policy with warmup \(\lceil4w\rceil\) per label, switch threshold \(-w=-8\log B/\log\log B\), positive threshold \(b=2^{-K-6}\), and
\[
 D=b^2/[8(Q+1)],\quad A_0=2K/D,\quad U=e^L/(1+w),
 \qquad A_{j+1}=D A_j\min\{A_j,U\},\qquad
 n=\min\{j:A_j\ge T\}.
\]
Otherwise follow “Upper policy.” The schedule increases and \(A_0\ge K\) eventually. Use any legal policy for smaller horizons where the construction is infeasible.

Up to and including the first index with \(A_j\ge U\),
\[
 \log(DA_j)=2^j\log(2K).
\]
That index is at most \((B-\log B)/\log 2+O_s(1)\). Thereafter log increments equal \(L-O_{K,Q}(\log(1+w))\), so at most \(sB+O_{K,Q,s}(1)\) further steps suffice. Hence \(n\le C_sB-\log B/\log 2+O_{K,Q,s}(1)\).

Under either on-policy promise, \(\mathbb E V\le Q\). By “Why the public comparisons suffice,” false switches satisfy \(\mathbb EF\le KQ/(A_0w^2)\), hence \(\mathbb EM\le2^{K+1}\) eventually and expected total outgoing gap is \(o(1)\) by warmup and the same segment argument. In particular, with \(S=\sum_{j=0}^n A_j\mathbb E N_j\) for one optimal challenger as in “The cost of a wrong incumbent,” the incumbent contribution is \(\le2(1+w)S\) since terminal scores exceed or equal \(-1-w\).

Use the reference's level inequality **before** summation, writing \(X_j=A_j\mathbb E N_j\), \(X_0=O_{K,Q}(1)\). Under infinity, \(V_j\le Q\) almost surely and vanishes off entry. Thus
\[
 X_{j+1}\le b^{-2}Q(A_{j+1}/A_j^2)X_j\le X_j/8 .
\]
Hence \(S=O_{K,Q}(1)\). Under order one,
\[
 X_{j+1}\le b^{-2}(A_{j+1}/A_j)\mathbb E V_j
       \le DU b^{-2}\mathbb E V_j .
\]
Disjointness gives \(S\le X_0+U/8\). Expected positive crossings number at most \(n(K-1+\mathbb EM)=O(B)\), each scoring at most \(1+b\). Thus by “Accounting for the leading term,” including warmup, unfinished scores and leftover, \(R_1\le e^L/4+O(B)\le e^L\) eventually.

For infinity sharpen the crossing cost. If two labels have gaps \(\le1/2\), initial challenger gaps sum to at most \(K-1-1/2\). The reference's last-increment accounting bounds expected positive scores by
\[
 n[K-1-1/2+o(1)+b(K-1+2^{K+1})]+O(\sqrt n)
 \le n(K-1)
\]
using the outgoing-gap estimate and expected total squared noise increments \(\le KQ/A_0\).

Otherwise only the optimum has gap \(\le1/2\). Warmup misselection has probability \(O(B^{-4})\), and each newly started contest conditionally ends falsely switching with probability \(O(B^{-4})\). Indeed, equivalently privately predraw each challenger before slot one, revealing it only to the analysis until slot two. Conditional independence and unchanged probabilities preserve the public law. Contest noise then sums selected signed centered slot increments, predictable selection in this enlarged filtration, with cumulative conditional variance at most \(Q\) pathwise. For either sign, \(\theta=\log w\), \(e^{\theta x}\le1+\theta x+wx^2\) on \([-1,1]\) by series expansion. Thus exponentiating \(\theta\) times cumulative noise minus \(w\) times cumulative conditional variance gives a nonnegative supermartingale from contest start through closure. The conditional tail at \(w\) is bounded by \(\exp(wQ-w\log w)=B^{-8+o(1)}\). Apply at \(w\) for false switches and at one-quarter warmup length per label for warmup errors, union bounding labels.

Expected contest starts are \(O(B)\) by crossing and switch counts. Thus \(\mathbb EF=O(B^{-3})\), and \(\mathbb EM=O(B^{-3})\) by the segment bound since correct initialization without false switches precludes switching. Positive crossings spanning incumbent changes number at most \(KM\). Any remaining crossing scoring above one needs multiple challenges against unchanged drift. If drift exceeds \(1/2\), first noise has magnitude \(\ge1/2-b\), otherwise last noise exceeds \(1/2-b\). Thus expected excess above one summed over crossings is \(O(1)\) by disjoint charging to squared increments and the switch estimate. Expected positive scores are again at most \(n(K-1)+O(1)\).

Including incumbent cost and warmup proves \(R_\infty\le(K-1)(C_sB-\log B/\log 2)+O_{K,Q,s}(w)\), matching through the second term.
