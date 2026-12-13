# Audit of the bounded remainder for simultaneous orders

I find no rate or coefficient error in [the refined argument](profile_skeptic.md). I checked its common-reference induction, independently computed the discrete correction below, and checked both implementations against [the public-history model](../reconstruction/THEOREM.md). Put \(H=\log T,\ B=\log H,\ l=\log B\), and
\[
 C=\int_0^1\left(\frac1{\log(1+x)}-\frac1x\right)dx,\qquad
 M=B[\log(B/(l+1))+C].
\]
For fixed \(K\ge2,Q>0\), require at each sufficiently large horizon that a single policy satisfy every finite-order bound
\(R_r\le\exp(\max(B,H^{1/r}))\). Under either the every-policy or actual-play budget convention the supported conclusion is
\[
 \inf_{\pi\ {\rm feasible}}R_\infty
 =(K-1)\left(M+\frac{l-\log l}{\log 2}-\frac12\log l\right)
    +O_{K,Q}(1).
\]
The argument provides no limiting constant for the remainder. It needs simultaneous constraints, public kernels with fixed conditional means and draws independent of the current action given public history, and a known fixed budget for the upper tuning. In particular, success eventually for each fixed order separately would leave the moving grid unjustified.

## Can the lower bound change orders midstream?

Yes, on a common reference path. No alternative changes its own exponent. Use reference means \((1-2B^{-2},0,\ldots,0)\) with deterministic rewards. For each challenger separately take the grid in \(\lambda=1-1/r\) of mesh \(1/\lceil B^2\rceil\), including \(\lambda=1\). The zero probability before a reveal is
\[
 p_t=\min(B^{-2},c\,w_t S^{-(1-\lambda)}),\quad
 w_t=1/[t(1+\log t)^2],\quad c=\min(1/2,Q/3).
\]
Raise that challenger’s mean to \(m_*=1-B^{-2}\). It pays \(m_* /(1-p_t)\) when nonzero before revelation and \(m_*\) thereafter, so the active variance is at most \(p_t\). Only actual public pulls update S. For each policy, conditioning on its independent tape gives the surviving prefix density S relative to the same deterministic reference. Thus \(\mathbb E_{\rm alt}v_t^r\le\mathbb E_0 S p_t^r\le(cw_t)^r\) at finite r, and \(v_t\le cw_t\) pathwise at infinity. The sum of the weights is at most two. This proves legality against every policy, including policies other than the one tested.

For a candidate with \(R_\infty\le KM\), take \(U_1=KM\) at the **grid endpoint** and \(U_\lambda=e^{W_\lambda}\) elsewhere, \(W_\lambda=\max(B,H e^{-B\lambda})\). On the reference the skipped-round bound controls \(\mathbb E_0\sum_{j=0}^n t_{j+1}S_j\) by \(O(B^2U_\lambda)\). This uses \(S_j\le B^{-2}S_{j-1}\) to absorb \(\sum_{j=1}^n t_jS_j\), with \(t_{n+1}=T+1\). Markov at \(B^7U_\lambda\) and one union bound give, except with probability \(O(B^{-3})\),
\[
 \log t_{j+1}\le s_{\lambda,j}+\log U_\lambda+7l,\qquad
 s_{\lambda,j}=-\log S_j
\]
simultaneously in j and the grid. There is no union over time. The exact recursion
\[
 s_{\lambda,j}=\max(s_{\lambda,j-1}+2l,\
    \lambda s_{\lambda,j-1}+\log t_j+2\log(1+\log t_j)-\log c)
\]
is monotone in \(\lambda\) by induction because the times are common and the exponents nonnegative. The endpoint alone forces \(n>a=\lfloor\log_2(B^3/l)\rfloor\). Indeed through \(\min(a,n)\) it gives \(s_{1,j}\le C_0(2^j-1)l\) by induction, since the extra double log costs at most \(7l\) there and \(\log(KM)\le 2l\) eventually. Termination there would contradict \(\log(T+1)>H\).

Start \(y_a=(C_0+2)B^3\), and set
\[
 u=\log(BH/y),\quad x=(u+1)/B,\quad
 h=x-x/B+A(x^2/B+B^{-2}),\quad g=\log(1+h),\quad y'=y(1+h).
\]
Round \(u/B\) upward to \(\lambda\) on the grid. The next grid point \(\lambda'\) is weakly smaller. At the start \(s_{\lambda,a}+W_\lambda+7l\le y_a\) by endpoint monotonicity. Given this invariant at j, the incoming exponent of the **next** order is at most \(y-W_\lambda-7l\) and \(\log t_{j+1}\le y\) for a real next pull. Both branches give
\[
 \frac{s_{\lambda',j+1}+W_{\lambda'}+7l}{y}
 \le 1+\lambda'(1-W_\lambda/y)+(1+h)/B+O_Q(B^{-2})
 =1+x-x/B+(h-g)/B+O_Q(B^{-2}).
\]
Here \(W_\lambda/y=B^{-1}+O(B^{-2})\), \(W_{\lambda'}/y\le(1+h)/B\), and \(\lambda'=(u-g)/B+O(B^{-2})\). The floor at B is harmless since \(y/B\ge B^2\). The extra log costs \(O_Q(B/y)\). With \(0<h\le2x\) eventually, all error constants can be taken independently of the fixed A. Thus \(h-g\le2x^2\) lets one choose A large enough. If the clock still has \(y_n<H\), the terminal inequality at the current finite \(\lambda_n\) gives \(H<\log(T+1)\le y_n\), a contradiction. Dropping the exceptional tapes and multiplying by the reference gap \(1-2B^{-2}\) together cost \(o(1)\) in the final lower bound.

## Independent discrete calculation using a single smooth potential

On \(l\le u\le B-2l\), put \(q(u)=\log(1+(1-1/B)x)\). The lower schedule decrements u by \(g_+=g\) above. The [retained upper schedule](TRANSFER.md) decrements it by at least
\[
 g_-=\log(1+x+B^{-1}\log(1-x)-B^{-2}).
\]
For the latter bound, if \(\lambda<x\), minimize \(B\lambda+(1-x)e^{u-B\lambda}\) over all real \(\lambda\). This gives \(u+1+\log(1-x)\). For \(\lambda\ge x\) the linear term suffices. The subtraction in the log recurrence is \(O_{K,Q}(l)\) through index \(2M\), hence at most \(y/B^2\) for \(y\ge B^3\).

Define
\[
 F(u)=\int_l^u\frac{ds}{q(s)}-\tfrac12\log\frac{q(u)}{q(l)}.
\]
This F is increasing, with \(q\asymp x,\ q'=O(B^{-1}),\ q''=O(B^{-2})\). On a step of length q,
\[
 F(u)-F(u-q(u))
 =\int_0^1\frac{q(u)}{q(u-tq(u))}
       [1-q'(u-tq(u))/2]\,dt=1+O(B^{-2}).
\]
The first-order term integrates to zero since it is \((t-1/2)q'(u)\). For this local comparison extend q and F by one unit below l if necessary.

It is enough to use this same F for both clocks. With \(E(x)=x^2-\log(1-x)-x+B^{-1}\), each \(g_\pm\asymp x\) satisfies \(|g_\pm-q|\lesssim E(x)/B\). On a full \(g_\pm\) step the resulting potential error is \(O(E(x)/(Bx))\). It sums to \(O(1)\) even on an irregular trajectory of upper-policy decrements. In fact, take the initial segment of length \(g_\pm\) of each such step. These segments are disjoint. Along each segment the new argument z lies in \([x(1-2/B),x]\) and \(E(z)\asymp E(x)\). For \(x\le1/2\) use \(E(x)\asymp x^2+B^{-1}\). Above \(1/2\), \(1-x\ge(2l-1)/B\) gives \(E(x)-E(z)=O(1/l)\) and \(E(z)\) is bounded below. Consequently the total error is bounded by a constant times
\[
 \int_{(l+1)/B}^{1}\frac{E(x)}{x^2}\,dx=O(1).
\]
The extension of this integral to one is legitimate since the log singularity is integrable. The final truncated lower step costs bounded potential, and the last upper step costs one count. The \(O(B^{-2})\) per-step error can be absorbed as a multiplicative \(1+O(B^{-2})\) on the total count, hence \(o(1)\) in absolute cost. The same estimate through index \(2M\) verifies termination before then. Constant factors in the starting y near \(B^3\) change the initial potential by \(O(1)\).

For a direct endpoint calculation put \(z=(1-1/B)x\). The integration limits are \(z_0=(1-1/B)(l+1)/B\) and \(z_1=1-2l/B+(2l-1)/B^2\). Therefore
\[
\begin{aligned}
 \int_l^{B-2l}\frac{du}{q(u)}
 &=\frac{B}{1-1/B}
 \left[\log(1/z_0)+C-\frac{z_0}2-\frac{1-z_1}{\log 2}
      +O(z_0^2+(1-z_1)^2)\right]\\
 &=M+\tfrac12 l-\log l-2l/\log 2+C+\tfrac12+o(1).
\end{aligned}
\]
The endpoint log in F contributes \(-l/2+(\log l)/2-(\log\log 2)/2+o(1)\). This independently gives \(F(B-2l)=M-2l/\log 2-(\log l)/2+O(1)\). The constant in this integral alone cannot identify the bounded regret remainder.

The lower startup adds \(a\) steps. For either upper schedule the first cutoff is reached when \(y=\log A_j\) enters \([B/10,B/5]\). The doubling identity in [the gate proof](order_refine.md) gives \(\log_2 B+O(1)\) steps for fast and \(\log_2 B-\log_2 l+O(1)\) for slow. From there through \(B^3\) the y multiplier lies in \([2-O(l/B),2]\), since \(1-\lambda\ge4l/B\) implies \(W_\lambda\ge B^4\), and smaller \(1-\lambda\) gives the linear bound directly. This adds \(2\log_2 B+O(1)\). The slow startup thus matches a to bounded error.

## Implementation and conditioning checks

* The two schedules share an incumbent and preserve levels independently. On every switch the entering and leaving labels erase scores in **both** schedules. Other labels retain their scores unless the epoch resets. The selected schedule and challenge probabilities are fixed at pair start, with fresh challenger draw after the first reading. Then for each challenger i with probability p, the centered difference multiplied by its selection indicator has pre-pair conditional second moment at most \(p(v_1+\mathbb E[v_2\mid\mathcal H_{\rm start}])\). This uses the fixed conditional mean of the second reward given its label and the history after slot one. Its variance may depend on the first reward. An unselected schedule adds predictable zeros.
* At any post-pair boundary under the almost-sure cap, charge all winners from unfinished contests to at most \(2K\) exceptional entries. For new contests the sum of expected squared terminal noises divided by \(b_j^2\), conditionally at this boundary, is at most \(2KQ\) by the weighted martingale square identity and \(A_j b_j^2\ge1\). Cut the incumbent sequence at each exceptional or false entry. Every repeated label inside a segment has an intervening strictly worse incumbent since its last exit, so each segment has length at most \(2^K-1\). This proves the claimed conditional bound on future switches. Apply it at the boundary of each promotion, multiplying by its already measurable indicator. A later return need not be conditioned on. At finite orders only the pathwise \(1+d\) entries per promotion in its epoch are used.
* In each schedule count entries even if there is no future pair in it. A reset reinitializing a challenger counts as a new entry. A label at its inactive level can still enter incumbency via the other schedule and return at the inactive level. These returns are included in the promotion bound. A switch in the other schedule can terminate a score without a crossing. Its bounded terminal value costs at most a constant per erased score, with \(O_{K,Q}(1)\) expected switches. The usual estimate \(W_a\le2\sum_j A_j\mathbb E N_j\) follows by summing the optimal challenger's expected increments over pairs in schedule a. At inactive levels use \(T\Pr(N_n\ge1)\). The contraction under infinity and disjoint-variance Hölder argument at finite r now apply separately, including the endpoint \(r=1\) with exponent zero read as one. They give \(W_f=O(1), W_s=O(\sqrt B)\) at infinity and both \(o(U_\lambda)\) uniformly at finite r. Nothing requires conditional finite-moment control after a rare boundary.
* For the leading gap term each label can promote through a given level only once per epoch in each schedule. Epochs have expectation \(1+O(1/M)\). A last-noise charge at crossings is controlled by Cauchy–Schwarz using the bounded expected count per level and the unconditional squared-increment sum there. The resulting cost is \(O(\sum_j A_j^{-1/2})=O(1)\). Hence \(R_a\le2W_a+n_a\sum_i\Delta_i+O(1)\). Every inspected record of a given length is immediately incremented. Stopping its centered sum at that length or the horizon gives the unconditional \(Q/(m^2\epsilon^2)\) error probability, summable over positive lengths m. Empty records cost at most K pairs. This validates the gate proof's cases, including the saving from a second label of mean at least \(1/8\). That saving absorbs \(O(\sqrt B)\) since \(n_s\gtrsim B\) even by the doubling upper limit on y growth.

The one-schedule simplification also passes. With \(\eta=(K-1)-\sum_i\Delta_i\), the chance warmup fails to select a fixed optimum is at most \(2\eta\). While that optimum remains the initial incumbent, a first switch at level zero requires a deficit in at least one of the winner's first two comparisons. Conditional on the pre-pair history and challenger selection, \(1-Y_*+Y_i\) has expectation \(1-\mu_*+\mu_i\le\eta\). Sum the probability of a value above \(1/2\) over pre-pair indicators for at most one prior comparison, weighted by that pair's selection probability. Their expected weight is at most two per label. At positive levels the first switch is false and costs probability \(O(A_0^{-2})\) since \(A_j b_j^2\gtrsim A_0^2\) there. Stop on a wrong warmup choice or the first switch, counting the boundary entry itself. The conditional future-switch estimate then gives \(X_0=O(A_0\eta+A_0^{-1})\), absorbed after contraction by the saving \(n_s\eta\) since \(A_0=c_0\sqrt B=o(n_s)\). Thus the bounded-error statement need not depend on implementing two interleaved schedules.
