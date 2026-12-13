# Independent audit of the continuum profile

I checked [the continuum calculation](continuum_test.md), [the retained-level extension](TRANSFER.md) and their linked references. After deriving the clock I checked the [two-schedule gate](order_refine.md). I found no counterexample under the stated public-kernel convention, fixed \(K\ge2,Q>0\), and simultaneous inequalities at each sufficiently large horizon. The uniform-in-horizon quantifier matters. Eventual success separately for every fixed order would not authorize the moving-grid argument.

Write \(H=\log T, B=\log H, l=\log B, u_0=l, u_1=B-2l\), and
\[
 C=\int_0^1\left(\frac1{\log(1+x)}-\frac1x\right)dx,
 \qquad M=B\left[\log\frac{B}{l+1}+C\right].
\]
All logarithms are natural except explicit base-two logs. Let \(P\) be the optimum of \(R_\infty\) subject to \(R_r\le\exp(\max(B,H^{1/r}))\) for every finite \(r\ge1\). The original policy’s upper estimate leaves an additive gap of order \(\log l\). The two-schedule gate closes it. With \(D_0=M+l/\log 2-\tfrac12\log l\),
\[
 \boxed{P=(K-1)(D_0-\log_2 l)+O_{K,Q}(1).}
 \tag{A}
\]
This identifies the coefficients of both \(\log B\) and \(\log\log B\) beyond M. The lower bound uses every-policy alternatives and the upper bound requires only on-policy promises.

## Attempts to break the existing argument

* The survival probability uses actual public pulls. Along a reference tape the density of an unrevealed history is the product S, even though the kernel evolves with past play. The variance norm bound is uniform because \(S p^r\le(c/(Ht))^r\). Drawing the second action after the first reward with probabilities fixed at pair start is sufficient to remove the mixed noise term. The second conditional variance may depend on that reward.
* A pull contributes the survival probability **before** that pull. Adding \(t_{n+1}=T+1\) is essential. With \(\delta=B^{-1}\) the skipped-round estimate gives \(O(BU)\) for the expected weighted sum. Threshold \(B^5 U\) and \(\lceil B^2\rceil\) alternatives cost \(O(B^{-2})\) simultaneously. Lower affine minimizers have nonincreasing slopes. Their incoming exponents are bounded by the outgoing ones, so the terminal minimizer needs only one additional iterate. Rounding \(u/B\) up stays strictly below 1 and leaves \(W\le y/B\) for \(B^3\le y\le H\).
* At the high-order boundary, \(1-x\ge(2l-1)/B\). The lower clock used for upper-policy growth is increasing there. The singular integral uses only the error bound extended to 1, without evaluating the clock beyond its domain. The term \(+1\) in \(l+1\) is essential. Omitting it loses order \(B/l\).
* At a stopping time just after a pair, at most K pending contests can contribute a switch using pre-boundary noise. Count all such switches as false. For new contests the weighted square estimate conditionally costs at most \(KQ\) under the pathwise cap. Cutting the incumbent sequence at false entries then gives the same constant bound on **future** switches. A promotion at a particular pair boundary generates at most one initial entry plus this many subsequent returns in conditional expectation. Sum over deterministic boundaries with the promotion indicator already measurable there. This avoids conditioning on an eventual return. A full reset erases that promotion. Under a finite moment bound use only the pathwise \(1+\lceil M\rceil\) bound per promotion within its epoch. The level variance sums are disjoint, so sequence Hölder is valid at moving orders including \(r\downarrow1\) and arbitrarily large finite r. No conditional variance-budget bound at finite r is required.
* Scores must clear when a label enters or leaves incumbency, with other challengers retaining scores unless the entire epoch resets. The leading gap account uses at most one positive crossing per label and level per epoch. Expected epochs are \(1+O_{K,Q}(1/M)\). The last-noise sum is bounded by levelwise Cauchy–Schwarz, using \(O_{K,Q}(1)\) expected crossings and \(KQ/A_j\) total expected squared increments at that level. The initial doubling and the later bound \(A_j\ge e^{B/10}\) over \(O(M)\) levels make the sum finite uniformly. This gives \(R_\infty\le (K-1)n+O_{K,Q}(1)\) for the retained policy and \(o(U_r)\) uniformly at finite orders.
* For d finite auxiliaries, \(h(v)=\min\{t_i:t_i\ge v\}\), with \(B\) added, is a staircase. On any full descending step its value never exceeds its starting value, so the integral comparison needs **no** rounding per piece. The error \(1/\log(1+h/B-B^{-2})-B/h=O(1)\) holds uniformly for \(2l\le h\le B\). The upper sum has at most \(d+1\) logarithmic pieces. Their concavity cost relative to d pieces is bounded by 1. For the opposite bound take \(D=\min(d,\lceil L_*^2\rceil), L_*=\log(B/l)\), with geometric points between l and \(u_1\). Then \(\sum_{i=1}^D1/t_i\le D/[l\log(u_1/l)]=O(1)\), even when intervals are jumped over. Truncation costs at most \(L_*^2/(2D)\) in the normalized expression when active. This verifies the worst-list threshold \(d/\log B\to\infty\). The uniform \(O(B)\) error does not identify a constant at bounded d. The separate fixed-distinct-order expression uses only fixed-order intervals and is consistent with this limitation.

## Sharpening the lower bound

We may assume \(R_\infty\le K M\). Use the common deterministic reference with gap \(1-2\delta\), \(\delta=B^{-2}\), and the usual alternatives for the finite grid \(\lambda=i/\lceil B^2\rceil<1\) **and** infinity. For every alternative use
\[
 p_t=\min\{\delta,c/[t(1+\log t)^2 S^{1-\lambda}]\},\qquad c=\min(1/2,Q/3).
\]
This single time weight is summable with sum at most two after removing c. Survival density and Minkowski give legality against every policy. Write \(s_{\lambda,j}\) for minus log survival through pull j on the reference. The recursion is
\[
 s_{\lambda,j}=\max\{s_{\lambda,j-1}+2l,
 \lambda s_{\lambda,j-1}+\log t_j+2\log(1+\log t_j)-\log c\}.
\]
It is nondecreasing in \(\lambda\), including the infinity branch. For a given challenger put \(U_1=KM\) at the endpoint \(\lambda=1\) only, and \(U_\lambda=e^{W_\lambda}\) otherwise. The skipped-round bound now costs \(O(B^2 U_\lambda)\). A union bound at \(B^7U_\lambda\) gives, outside probability \(O(B^{-3})\),
\[
 \log t_{j+1}\le s_{\lambda,j}+\log U_\lambda+7l\quad(0\le j\le n),
 \qquad t_{n+1}=T+1.
 \tag{B}
\]

Set \(a=\lfloor\log_2(B^3/l)\rfloor\). At infinity (B) implies \(s_{1,j}\le C_0(2^j-1)l\) for \(j\le\min(a,n)\) and fixed sufficiently large \(C_0\). Indeed the induction hypothesis gives \(\log t_j\le C_0 B^3\), so the extra log term is at most \(7l\) eventually. The terminal bound therefore forces \(n>a\). Start \(y_a=(C_0+2)B^3\).

For \(y=y_j<H\), use
\[
 u=\log(BH/y),\quad x=(u+1)/B,\quad
 h=x-x/B+A(x^2/B+B^{-2}),\qquad y_{j+1}=y(1+h)
 \tag{C}
\]
with a sufficiently large fixed A. Let \(\lambda_j\) round \(u(y_j)/B\) up on the grid, and put \(W_j=W_{\lambda_j}\). These orders decrease weakly. Up to the first crossing of H,
\[
 e^{-1/B}y_j/B\le W_j\le y_j/B.
\]
This holds even at the crossing if needed since \(y_{j+1}\le3H\). The point of tracking the allowed log regret **together with** the survival exponent is the invariant
\[
 d_j=s_{\lambda_j,j}+W_j+7l\le y_j.
\]
It holds at a by monotonicity against infinity. For a real next pull (B) gives \(\log t_{j+1}\le y\), and the incoming exponent for \(\lambda_{j+1}\) is at most \(y-W_j\). Both branches of the recursion give
\[
 d_{j+1}\le y+\lambda_{j+1}(y-W_j)+W_{j+1}+O_Q(B).
\]
With \(g=\log(1+h)\), one has \(\lambda_{j+1}=(u-g)/B+O(B^{-2})\) and \(W_{j+1}\le y(1+h)/B\). Thus
\[
 d_{j+1}/y\le1+x-x/B+(h-g)/B+O_Q(B^{-2}).
\]
For any fixed A, eventually \(0<h\le2x\). All error constants above can be chosen independently of A subject to that inequality. Since \(h-g\le h^2/2\le2x^2\), a fixed large A closes the induction. If the schedule had not reached H by n, (B) would give \(H<\log(T+1)\le d_n\le y_n<H\), a contradiction. This handles the terminal step directly.

## Matching the discrete clock

For the retained policy let y denote \(\log A_j\). Its first stage takes \(\log_2 B+O_{K,Q}(1)\) iterations to reach \([B/10,B/5]\). In the second stage up to \(B^3\) the minimum log increment before the schedule subtraction lies between \((1-4l/B)y\) and y. In fact if \(1-\lambda\ge4l/B\) then \(W_\lambda\ge B^4\ge y\), while the remaining slopes suffice alone. The subtraction is \(O_{K,Q}(l)\) by the existing coarse count. Hence the total number of levels to \(B^3\) is \(3\log_2 B+O_{K,Q}(1)\), with at most constant overshoot in u.

On \([u_0,u_1]\) put
\[
 q=\log(1+x-x/B),\qquad
 g_+=\log(1+h),\qquad
 g_-=\log(1+x+\log(1-x)/B-B^{-2}).
\]
The lower schedule has decrements \(g_+\) by (C). The upper policy has decrements at least \(g_-\) by the continuum proof. For either g, define the increasing function
\[
 F_g(u)=\int_{u_0}^u\frac{ds}{g(s)}
       -\frac12\log\frac{g(u)}{g(u_0)} .
\]
Uniformly, \(g\asymp x,\ |g'|=O(1/B)\), and \(|g''|=O(B^{-2}+1/(Bl^2))=O(\epsilon)\) since \(B(1-x)\ge 2l-1\). Each full step of length \(g(u)\) changes \(F_g\) by \(1+O(\epsilon)\). Indeed, along \(s=u-tg(u)\) for \(0\le t\le1\),
\[
 g(s)/g(u)=1-tg'(u)+O(\epsilon),\qquad
 g'(s)=g'(u)+O(\epsilon).
\]
Integrating \(g(u)(1-g'(s)/2)/g(s)\) cancels the first-order term. A last truncated step costs \(O(1)\). Thus this potential counts the lower schedule to \(O(1)\) and bounds the number of upper-policy levels from above to \(O(1)\), because \(B l\epsilon=O(1)\). The two starting u values differ from \(u_1\) by \(O(1)\), in a range with g bounded away from zero.

Replacing g by q in the integral costs \(O(1)\). The absolute error is bounded by a constant times
\[
 \int_{(l+1)/B}^{1}\frac{x^2-\log(1-x)-x+1/B}{x^2}\,dx=O(1).
\]
The endpoint correction is \(-\tfrac12(l-\log l)+O(1)\). To compute the integral, let \(x_0=(l+1)/B, x_1=1-(2l-1)/B\). Taylor expansion of the reciprocal log gives
\[
 \int_{u_0}^{u_1}\frac{du}{q(u)}
 =B\int_{x_0}^{x_1}\frac{dx}{\log(1+x)}
   +\int_{x_0}^{x_1}\frac{x\,dx}{(1+x)\log^2(1+x)}+O(1).
\]
The second-order remainder is bounded by \(O(B^{-1}\int_{x_0}^{x_1}dx/x)\). The first integral with its B factor equals \(M-l/2-2l/\log2+O(1)\) by the two endpoint expansions. The second integral is \(l-\log l+O(1)\). Combining,
\[
 F_g(u_1)=M-2l/\log2-\tfrac12\log l+O(1).
\]
Adding the two startup counts gives
\[
 (K-1)(D_0-\log_2 l)-O_{K,Q}(1)\le P\le (K-1)D_0+O_{K,Q}(1).
\]
The reference discount \(2/B^2\) and exceptional probability cost \(o(1)\) in total. The retained-policy regret overhead on the almost-sure class is \(O_{K,Q}(1)\). The discrepancy is precisely the initial \(\log_2 l\) saving allowed by the infinity budget in (B).

## Closing the gap with the two-schedule gate

Use [the gate proof](order_refine.md) with its two separate sets of levels and scores, common incumbent, first-slot empirical records, and constants \(C_*,D=2(1+Q)C_*,c_0\) for two schedules. Use the **continuum** recurrence from [TRANSFER](TRANSFER.md) in each schedule, with its own index k of first reaching \(B/10\) in log size. Start fast at \(c_0\) and slow at \(c_0\sqrt B\). Reset all scores and levels every \(d=\lceil M\rceil\) switches, preserving first-slot records. At every pair inspect the incumbent's earlier first-slot empirical mean and select fast for empty records or means below \(1/4\), slow otherwise. Only that schedule updates on the pair. On a switch erase both scores of the two affected labels, retaining all levels except on a full reset.

The initial identity
\[
 2^{-j}\log A_j=\log A_0-\sum_{m<j}2^{-m-1}[\log D+4\log(m+1)]
\]
shows that fast needs \(\log_2 B+O(1)\) levels to reach the first cutoff and slow needs \(\log_2 B-\log_2 l+O(1)\). Each first cutoff lies in \([B/10,B/5]\), and the same coarse and refined counts above apply thereafter. Thus
\[
 n_f\le D_0+O(1),\quad n_s\le D_0-\log_2 l+O(1),\quad n_f,n_s=\Theta(M).
\]
For the matching lower order of growth, in the bulk the continuous choice \(\lambda=u/B\) gives at most \(\log(1+x)\) decrement. The integral comparison from the lower proof therefore gives \(\Omega(M)\) steps for each schedule.

Write \(G=\sum_i\Delta_i\). For either schedule a, let \(W_a\) be expected cumulative incumbent gap over its pairs, and \(R_a\) expected regret on both slots. The gate proof gives \(R_a\le2W_a+n_aG+O_{K,Q}(1)\), since \(n_a/d=O(1)\). Suppressing a schedule inserts predictable zero increments into its contests. A pending contest erased on an intervening switch contributes at most one unfinished score per affected label and schedule. The gate's switch bound applies at every pair boundary under the pathwise cap, counting at most \(2K\) pre-existing contests as false. Therefore the per-schedule promotion account gives \(W_f=O(1), W_s=O(\sqrt B)\) under infinity.

At finite r, for each schedule the initial contribution through k is \(O(H^{1/5}\log B)=o(H)\), also for slow. Its variance sums are disjoint within that schedule. With its own \(S=\sum_j A_j\mathbb EN_j\), the transfer proof gives
\[
 S/U\le o(1)+\frac{(1+d)Q}{D M^2}(S/U)^\lambda.
\]
Hence \(W_a\le 2S=o(U)\) separately and uniformly. Their sum and \(O(M)\) challenger terms satisfy the exact inequalities for all sufficiently large horizons.

Under infinity a record error exceeding any fixed positive threshold occurs on \(O_{K,Q}(1)\) pairs in expectation by the gate's stopped second moment estimate. An empty record is inspected at most once per label. If \(\mu_*\le3/8\), then \(G\le3(K-1)/8\) and both schedules together cost at most \(3(K-1)(n_f+n_s)/8+O(\sqrt B)\), strictly below the bound eventually. Otherwise fast pairs with incumbent mean at most \(5/16\) are controlled by \(16W_f\), and the rest by an empty record or error of at least \(1/16\). Thus \(R_f=O(1)\). If a second label has mean at least \(1/8\), then \(G\le K-1-1/8\), and the saving absorbs \(2W_s\). Otherwise every wrong slow incumbent has record error at least \(1/8\), so \(W_s=O(1)\). In each case \(R_\infty\le(K-1)(D_0-\log_2 l)+O_{K,Q}(1)\), including a last unpaired slot. This proves (A).

## Independent simplification with only the slow schedule

The following alternative uses one reading of every arm as warmup and picks the largest as initial incumbent, with deterministic tie-breaking. Then run only the slow schedule as above. The finite-order estimate is unchanged. To handle infinity, fix an optimal label \(*\) and let
\[
 \eta=(K-1)-G=(K-1)(1-\mu_*)+\sum_{i\ne *}\mu_i.
\]
The initial incumbent differs from \(*\) with probability at most \(2\eta\), by a union bound at reward \(1/2\). Before the first switch from \(*\) all negative crossings are false. At levels \(j\ge1\) their expected count is \(O_{K,Q}(A_0^{-2})\) by the weighted square bound. Indeed \(A_1=A_0^2/D\), and \(A_jb_j^2\gtrsim A_0^2\) through the first cutoff by the doubling recurrence. After that \(A_j\ge e^{B/10}\) and \(n=O(M)\) suffice.

At level zero, before the first switch, any challenger would promote within two comparisons if both differences were at least \(1/2\), because \(b_0=1\). Given a pre-pair history with \(*\) still the initial incumbent and conditional on selecting challenger i, the expected value of \(1-Y_*+Y_i\) from these slots is \(1-\mu_*+\mu_i\le\eta\). The draw has the same probabilities after every first reward. Thus the chance of a difference below \(1/2\) is at most \(2\eta\) conditional on selection. Sum over pairs with pre-pair indicators for fewer than two previous comparisons of i and no earlier switch, multiplying by the selection probability. The expected sum of these probabilities is at most two per label, since the corresponding selected count is bounded pathwise. Hence the probability of a level-zero first switch from \(*\) is \(O_K(\eta)\).

Stop immediately after warmup if the incumbent differs from \(*\), otherwise at the first switch, if one occurs. The event of such a stop costs \(O_{K,Q}(\eta+A_0^{-2})\) in probability. Before that boundary \(*\) has no challenger entries. Conditional on a stop, the expected number of level-zero entries starting at that boundary is bounded by a constant via the conditional future switch estimate. Thus \(X_0=O_{K,Q}(A_0\eta+A_0^{-1})\). The pathwise-cap contraction gives \(W_s\le4X_0\). Since \(A_0=o(n_s)\), the saving \(n_s\eta\) in \(n_sG\) absorbs this cost. This yields (A) with a single score and level per label, subject to the same public-kernel assumptions.
