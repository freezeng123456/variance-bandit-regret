# The simultaneous price of the mean promise

Put \(L=H/(sB)\) and \(C_s=s+1/\log 2\). For fixed \(K,Q,s\) as specified,
\[
 \inf_{\pi:R_1(\pi)\le e^L} R_\infty(\pi)
     \sim (K-1) C_s B.
\]
The bounds below hold horizon by horizon for large \(T\), hence also for sequences satisfying the constraint eventually. The lower bound holds even with **both** risks restricted to kernels legal for every policy. The isolated infinity theorem gives only the \(1/\log 2\) coefficient. The extra \(s\) is additive because the two promises constrain successive portions of the same sampling trajectory.

## Lower bound

Use risks restricted to universally legal kernels. Assume \(R_\infty\le K C_s B\), since otherwise the desired lower bound already holds. Use the deterministic reference of the theorem's lower bound with \(\delta=1/B\). For each \(i>1\) take both alternatives from that section, one with \(r=\infty\), one with \(r=1\). In each case the same public zero-prefix construction applies with \(c=\min(1/2,Q/3)\). Its variance is at most \(p_t\) while active and zero afterwards. The infinity bound follows pathwise from \(p_t\le c/(Ht)\). For order one, survival density \(S\) against the deterministic reference gives \(\mathbb E_{\rm alt}v_t\le\mathbb E_0 S p_t\le c/(Ht)\). Both arguments hold for every policy.

Fix \(i\). On its reference play times \(t_1,\ldots,t_N\), set \(t_{N+1}=T+1\). Write \(a_j,d_j\) for the negative log survival after play \(j\) under the infinity and order-one alternatives respectively, starting at zero. For large \(T\), writing \(h_j=B+\log t_j-\log c\), the two kernels give
\[
 a_j=a_{j-1}+h_j,\qquad
 d_j=\max\{d_{j-1}+\log B,h_j\}.
\]
Consequently \(d_j\le a_j\) by induction.

The reference theorem's skipped-round estimate and geometric absorption apply separately. For either log survival \(f\), the expectation under the reference of \(\sum_{j=0}^N t_{j+1}e^{-f_j}\) is at most \((R_r/\delta+1/(1-\delta))/(1-\delta)\), using its corresponding risk. By Markov with a factor \(B\) and a union bound, with reference probability \(1-O(1/B)\) both
\[
 \log t_{j+1}\le a_j+O(\log B),\qquad
 \log t_{j+1}\le d_j+L+O(\log B)
\]
hold for every \(0\le j\le N\).

Work on this event. The first inequality gives \(a_j\le 2a_{j-1}+B+O(\log B)\), hence \(a_j=O(2^j B)\). Set \(k=\lfloor(B-2\log B)/\log 2\rfloor\). If \(N\le k\), then \(a_N=O(H/B)\), contradicting the first terminal inequality. Thus \(N>k\) and \(d_k\le a_k=O(H/B)\). From the second inequality,
\[
 d_{j+1}\le d_j+L+B+O(\log B)\quad(j<N),
 \qquad d_N\ge H-L-O(\log B).
\]
It follows that
\[
 N-k\ \ge\ \frac{H-L-O(H/B+\log B)}{L+B+O(\log B)}
 \ \ge\ sB-O_s(1).
\]
Taking expectations and summing across arms on the deterministic reference, with each such play costing \(1-2/B\), yields \((K-1)C_sB-O_{K,Q,s}(\log B)\).

## A single policy

Use the reference's public paired policy with warmup \(\lceil\sqrt B\rceil\) per label,
\[
 b=B^{-1/8},\qquad A_0=\sqrt B,\qquad
 A_{j+1}=b^3 A_j\min\{A_j,e^L\},\qquad
 n=\min\{j:A_j\ge T\}.
\]
All scores, switches, probabilities and inactivation are as in “Upper policy.” The schedule increases and \(A_0\ge K\) eventually. Use any legal policy for smaller horizons where the construction is infeasible.

Up to and including the first index with \(\log A_j\ge L\),
\[
 \log A_j=(2^j/8+3/8)\log B .
\]
That index is at most \(B/\log 2+O_s(1)\). Thereafter log increments equal \(L-(3/8)\log B\), so at most \(\lceil H/(L-(3/8)\log B)\rceil=sB+O_s(1)\) further steps suffice. Hence \(n\le C_sB+O_s(1)\).

Under either on-policy promise, \(\mathbb E V\le Q\). The reference's public comparison and leading-term accounting arguments use only this expectation, the warmup, \(A_j\ge A_0\), and the crossing limit \(n\) for the costs other than incumbent loss. In particular, with \(S=\sum_{j=0}^n A_j\mathbb E N_j\) for one optimal challenger as in “The cost of a wrong incumbent,” they give
\[
 R(\pi,P)\le (K-1)n+O_{K,Q,s}(B^{7/8})+2(1+b)S.
\]
Indeed the outgoing-gap error is \(O(n B^{-1/2} b^{-2})\), the threshold error \(O(nb)\), and the last-noise error \(O(\sqrt{n/A_0})\), with \(O(\sqrt B+1)\) warmup and leftover cost. The pairwise score telescoping including inactivity accounts for the displayed \(S\) term.

Use the reference's level inequality **before** summation, writing \(X_j=A_j\mathbb E N_j\), \(X_0=O_K(\sqrt B)\). Under infinity, \(V_j\le Q\) almost surely and vanishes off entry. Thus
\[
 X_{j+1}\le b^{-2}Q(A_{j+1}/A_j^2)X_j\le b Q X_j .
\]
Hence \(S=O_{K,Q}(\sqrt B)\), giving the claimed infinity upper bound to leading order. Under order one,
\[
 X_{j+1}\le b^{-2}(A_{j+1}/A_j)\mathbb E V_j
       \le b e^L\mathbb E V_j .
\]
Disjointness gives \(S\le X_0+bQ e^L\). Since \(b\to0\) and \(B=o(e^L)\), the uniform regret bound is \(o(e^L)\), meeting the exact eventual constraint. No order information enters the policy.
