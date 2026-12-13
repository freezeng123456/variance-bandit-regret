# One policy under several possible variance promises

## Question and conclusion

Use the [public-history model](../reconstruction/THEOREM.md). Keep \(K\ge2,Q>0\) fixed. Let \(H=\log T,\ B=\log H\), all logs natural. Write \(R_i\) for a policy's worst expected cumulative gap under \(\|V\|_{r_i}\le Q\). Give the learner a fixed finite number of possible promises, ordered
\[
 1\le r_1\le\cdots\le r_d\le\infty,\qquad
 \lambda_i=1-1/r_i.
\]
The orders may move arbitrarily with T. They are listed in advance. The learner **does not know which applies**. Supply limits \(R_i\le U_i=e^{W_i}\) for \(i<d\), where \(B\le W_i\le H\). The cost to minimize is \(R_d\). The \(W_i\) need not be ordered. For computing a schedule only, put \(W_d=B\).

Define
\[
 f_i(y)=(1+\lambda_i)y+W_i,\quad F(y)=\min_i f_i(y),
 \qquad N=\min\{n:F^n(0)\ge H\}.                                      \tag{1}
\]
Here powers denote iteration. Then, for fixed d, the proposed sharp value is
\[
 \boxed{\displaystyle\inf_{\pi:\ R_i\le U_i,\ i<d}R_d
              =(K-1+o(1))\,N.}                                       \tag{2}
\]
The error is uniform over the indicated orders and limits. The lower bound holds if only laws valid against every policy are used for every class. The upper holds under each policy-specific promise. No identification of the realized order or estimation of the variance is necessary.

The limit range \(U_i\ge\log T\) matters. It makes the cost of testing itself negligible compared to every auxiliary limit. The top promise has no imposed limit. With just that promise this reduces to the previously verified theorem.

## Geometry of the count

Let
\[
 P_\lambda(k)=\frac{(1+\lambda)^k-1}{\lambda},\qquad P_0(k)=k .
\]
One has \(f_i^k(y)=(1+\lambda_i)^k y+W_i P_{\lambda_i}(k)\). In particular,
\[
 B\lesssim N\le\lceil H/B\rceil,\qquad
 H\le W_i P_{\lambda_i}(N)\le W_i N(1+\lambda_i)^N .                    \tag{3}
\]
The first lower bound follows by iterating the upper map \(2y+B\) supplied by the strongest order. Because every map is increasing, \(F^n(0)\) minimizes the endpoint over all sequences of n chosen maps. A minimizing sequence can be taken in order of decreasing index. Indeed at increasing arguments the slope of a minimizing affine function cannot increase. Break ties between identical maps by index. Thus it suffices to consider contiguous runs of each map, allowing zero lengths. This ordering also works for any other positive intercepts with ordered slopes.

## Common-reference lower bound

It suffices to treat policies with \(R_d\le K N\). Use \(\delta=1/B\), the deterministic reference \((1-2\delta,0,\ldots,0)\), and for a given challenger the [single-alternative construction](../reconstruction/THEOREM.md) separately at every order. It raises that arm to \(1-\delta\), returning zero on the surviving path with probability
\[
 p_{i,t}=\min\{\delta,c/(Ht S_i^{1/r_i})\},\qquad c=\min(1/2,Q/3),
\]
where \(S_i\) is survival just before t. The density identity and Minkowski prove legality under all policies. These alternatives need not satisfy each other's constraints.

Fix a private tape on the common reference. Let n be this arm's pull count and \(t_1,\dots,t_n\) its pull times, \(t_{n+1}=T+1\). Put \(s_{i,j}\) equal to minus log survival after j pulls, \(s_{i,0}=0\), and \(z_{i,j}=t_j e^{-s_{i,j-1}}\). The exact recursion is
\[
 s_{i,j}=\max\{s_{i,j-1}+\log B,\
                   \lambda_i s_{i,j-1}+\log(Ht_j/c)\}.               \tag{4}
\]
In particular \(s_{i,j}\) is nondecreasing in i for every fixed j. This is the crucial comparison. It allows the same early observations to count fully when switching to a weaker promise, without giving that promise more evidence than the stronger one has accumulated.

Write \(U_d=N\) for the lower analysis only, and \(\ell=\log N\). By the skipped-round calculation in the reference proof, for every i
\(\mathbb E_0\sum_{j=1}^{n+1}z_{i,j}=O_K(B U_i)\). With probability \(1-O_{K,d}(1/B)\) all sums are bounded by \(B^2 U_i\). Work on such a tape. If \(n\ge N\) we are done.

### Cost of any contiguous run

For a run of k successive real pulls starting after a pulls, (4) implies
\[
 s_{i,a+k}\le (1+\lambda_i)^k s_{i,a}
   +\sum_{j=1}^k (1+\lambda_i)^{k-j}
            \big[B+\log(B+z_{i,a+j}/c)\big].
\]
Pad at the end of this inequality to \(k'=\max(k,\lceil N/B\rceil)\) with \(z=0\). Padding only raises the bound. The maximum normalized geometric weight is at most \(\lambda_i+1/k'\). Jensen bounds the average bracket by
\[
 L_i=B+\log\big[B+c^{-1}B^2 U_i(\lambda_i+B/N)\big].
\]
For the strongest branch,
\(L_d\le B+C_Q\log B+\log(1+\lambda_d N)\).
For the others, since \(U_i=e^{W_i}\ge H\ge N\),
\[
 L_i\le W_i+B-\ell+C_Q\log B+\log(1+\lambda_i N).
\]
By (3), \(B-\ell\le\log W_i+\lambda_i N\). Consequently, for all branches,
\[
 (L_i/W_i-1)_+\min(N,1/\lambda_i)=O_Q(N\log B/B),                    \tag{5}
\]
using \(1/0=\infty\), \(\log W_i/W_i\le\log B/B\) and \(\log(1+\lambda_i N)\le\lambda_i N\).

Replacing the increment \(L_i\) by \(W_i\) therefore costs at most \(O_Q(N\log B/B)\) extra iterations of \(f_i\). Explicitly, if \(e=(L_i/W_i-1)_+\), then for integer u,
\[
 P_{\lambda_i}(k'+u)-P_{\lambda_i}(k')
 \ge u(1+\lambda_i)^{k'},\qquad
 \frac{P_{\lambda_i}(k')}{(1+\lambda_i)^{k'}}\le\min(k',1/\lambda_i).
\]
Take \(u=\lceil e\min(k',1/\lambda_i)\rceil\). The initial nonnegative term can only grow in these extra steps. Also \(H\le s_{i,n}+\log(B^2 U_i)\) by the terminal term. This terminal correction costs at most three extra iterations of the last map, since \(\ell\le B\). Thus for some common integer \(D=O_Q(1+N\log B/B)\), each nonempty run of k real pulls advances its exponent by no more than \(k+D\) iterations, including room for the terminal correction on the final run.

### Combining the runs

Consider a minimizing sequence of maps of total length \(n+dD\). Delete up to D positions per map, leaving capacity at least n, and allocate n actual pulls to the remaining positions in order. Formally a run of length a can receive up to \((a-D)_+\) actual pulls. Skip empty runs, which only reduces the computed endpoint. Within each occupied run the preceding bound holds. At each switch (4) ensures that the incoming exponent is at most the outgoing one. At the last run include the terminal correction. Hence even this minimizing sequence reaches H. If \(n=0\), the terminal constraint for d would require \(H\le\ell+2\log B\), impossible for large T.

It follows that \(n\ge N-dD\) on these tapes. Integrate and sum over the \(K-1\) challengers on the same deterministic reference. This proves the lower bound in (2).

## Common policy

Use the [paired policy](../reconstruction/THEOREM.md) with \(m=N,\ b=1/\ell,\ A_0=\sqrt N\) and the same warmup, score resets and stopping index n. In this section take \(U_d=N\) and \(U_i=e^{W_i}\) otherwise. Replace its schedule by
\[
 \kappa_i=\min(\lambda_i,1-1/B),\qquad
 A_{j+1}=b^3\min_i\left\{U_i^{1-\kappa_i} A_j^{1+\kappa_i}\right\}.    \tag{6}
\]
As in the reference, use any policy before the construction is feasible. To see growth, write \(y_j=\log(A_j/A_0)\). Its affine updates have slopes \(1+\kappa_i\) and intercepts
\[
 g_i=(1-\kappa_i)\log U_i+\kappa_i\ell/2-3\log\ell
       \ \ge\ \ell/2-3\log\ell .
\]
All are positive eventually. The clipping in (6) only weakens the assumed order. It prevents near-infinite auxiliary orders from receiving a vanishing fraction of a large allowed log risk.

### Counting comparisons uniformly

For \(0\le y\le z\le H\), the real number of iterations of the affine map with slope \(1+\lambda\) and intercept c needed to go from y to z is
\[
 t_{\lambda,c}(y,z)=
 \frac{\log[(c+\lambda z)/(c+\lambda y)]}{\log(1+\lambda)},
 \quad t_{0,c}=(z-y)/c.
\]
We show, uniformly for every branch and subinterval,
\[
 t_{\kappa_i,g_i}(y,z)
       \le t_{\lambda_i,W_i}(y,z)+O(N\log B/B).                     \tag{7}
\]
The slope replacement with unchanged intercept costs \(O(1)\). When active, the numerator decreases, the denominator loses a relative \(O(1/B)\), and the original duration is \(O(B)\). The positive part of the additional cost from changing intercept is largest on \([0,H]\) because duration is additive over adjacent intervals and increasing c shortens every interval.

For \(i<d,\ \kappa_i\le1/2\), one has \(g_i/W_i\ge1-\kappa_i-O(\log B/B)\). If positive, the relative excess in inverse intercept is \(O(\kappa_i+\log B/B)\). Concavity of log-one-plus bounds the increase in the numerator on \([0,H]\) by this quantity times \(\min(1,\kappa_i H/W_i)\). Dividing by \(\log(1+\kappa_i)\), the \(\kappa_i\) term costs \(O(1)\), and the remainder is at most \(O(\log B/B)\) times the original duration, which is at most N by (3). Use continuity at zero. For \(i<d,\ \kappa_i>1/2\), \(g_i\ge(1-\kappa_i)W_i\) eventually. The numerator increases by at most \(\log B\) and the denominator is bounded below.

For \(i=d\), \(g_d=(1-\kappa_d/2)\ell-3\log\ell\). Put \(m_* = t_{\kappa_d,B}(0,H)\le N+O(1)\). If \(\kappa_d>1/2\), \(g_d\ge1\) gives \(O(\log B)\) additional steps. Otherwise there is no clipping and \(m_*\le N\). The function \(u\mapsto(1-\kappa_d/2)u-3\log u\) is increasing for large u. We may replace \(\ell\) by \(\log m_*\) in the lower estimate for \(g_d\). The uniform count in the [reference](../reconstruction/THEOREM.md) gives \(t_{\kappa_d,g_d}(0,H)\le m_*[1+O(\log B/B)]\). This uses its direct comparison of \(B/g_d\) inside the logarithm, before integer rounding. Thus (7) holds in all cases.

To apply (7) take a minimizing trajectory of the actual updates, in the order of decreasing index as before. Truncate its last step upon reaching H. For each occupied run its number of steps up to rounding equals the duration for its map on that subinterval. The sum of the original-map durations along **any** such subdivision is at most \(N+d\). Indeed floor these durations, compose the corresponding original maps in the same order and start at zero. Inductively each rounded run ends no higher than its subdivision endpoint. The minimum over all compositions of this total integer length is therefore at most H. Strict growth implies this integer length is at most N, so the sum of real durations is at most \(N+d\). This latter rounded bound suffices. Consequently \(n\le N+O_d(1+N\log B/B)\), since reaching H in this shifted coordinate more than suffices to reach T.

### Regret for each possible promise

The switch bound and terminal-score account of the paired theorem need only \(\mathbb EV\le Q\). They apply to the new schedule with cumulative challenger contribution at most
\[
 n(K-1)+O_{K,Q}(Nb+\sqrt N\,b^{-2}),
\]
including the warmup. Fix promise i and the associated norm order \(1/(1-\kappa_i)\le r_i\). With \(S=\sum_{j=0}^n A_j\mathbb E N_j\) for the optimal challenger as in the reference, (6), disjoint level spends and Hölder give
\[
 S\le O_K(\sqrt N)+bQ U_i^{1-\kappa_i} S^{\kappa_i},\qquad
 S/U_i\le O_K(N^{-1/2})+bQ(S/U_i)^{\kappa_i}.
\]
Thus \(S=o(U_i)\) uniformly, and the remaining expected incumbent cost is at most \(2(1+b)S+1\). For the strongest promise this proves the upper coefficient. At every other promise \(N=O(H/B)=o(U_i)\), so the entire regret is \(o(U_i)\). This gives the actual inequalities simultaneously for all sufficiently large T, establishing (2).
