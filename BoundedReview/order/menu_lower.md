# Audit of the simultaneous lower bound

I checked the lower half of [FRONTIER](FRONTIER.md) in the [stated public model](../reconstruction/THEOREM.md). I found no substantive gap. For fixed \(K,d,Q>0\) with \(K\ge2\), integer \(d\ge1\), and the stated limits, the proof gives
\[
 R_d\ \ge\ (K-1)N-O_{K,d,Q}(N\log B/B).
\]
This audit concerns the lower bound alone. It does not establish feasibility of the auxiliary caps.

## Adversaries and common tapes

Take any one policy satisfying all caps and suppose \(R_d\le KN\). The deterministic reference belongs to every class. Each alternative for arm \(a>1\) and order \(r_i\) needs only its own budget. Requiring a single alternative to obey every promise would change the question.

The active kernel depends on public observations before the action. It can draw the whole vector independently of the fresh action conditional on that past. Its elevated coordinate has conditional mean \(u=1-\delta\), and \(u/(1-p)\le1\), \(u^2p/(1-p)\le p\). Hidden rewards never affect the kernel. Given an independent private tape, the probability of following the reference through a prefix is its product \(S\) of zero probabilities on actual challenger pulls. This is true for **each** policy, even when its future choices depend on previous rewards. After revelation the variance vanishes. Thus for finite \(r_i\),
\[
 \mathbb E_{\rm alt} v_t^{r_i}\le \mathbb E_0 S p_{i,t}^{r_i}\le(c/(Ht))^{r_i}.
\]
Minkowski costs at most \(c(1+H)/H\le Q\) eventually. At infinity the summand bound holds on every path directly. This is separate legality at each order, uniformly over policies. No event under one alternative is intersected with an event under another.

For one arm let \(t_0=0\), \(S_{i,j}=\exp(-s_{i,j})\), and \(Z_i=\sum_{j=0}^n t_{j+1}S_{i,j}\). On each reference tape,
\[
 (1-\delta)Z_i\le \sum_{j=0}^n(t_{j+1}-t_j-1)S_{i,j}+(1-\delta)^{-1}.
\]
The expectation of the sum on the right is at most \(B R_i\) by regret on skipped rounds before revelation. Hence with \(U_d=N\) for this calculation, \(\mathbb E_0 Z_i=O_K(BU_i)\). Markov and a union bound on reference tapes give all \(Z_i\le B^2U_i\) except with probability \(O_{K,d}(1/B)\). The event can be chosen separately for each arm because expectations are summed on the reference.

## Weighted step and conversion

On such a tape assume \(0<n<N\). Formula (4) follows exactly by taking minus log of the two branches. At fixed pull number both branches are nondecreasing in the incoming nonnegative exponent, and the second is nondecreasing in the order. Thus \(s_{i,j}\le s_{h,j}\) when \(i\le h\). With \(g=1+\lambda_i\), substituting \(t_j=z_{i,j}\exp(s_{i,j-1})\) yields the stated affine upper step for each branch.

For a nonempty run put \(m=\max(k,\lceil N/B\rceil)\le N\). Padding the already derived affine upper bound at the end with zero \(z\)'s raises the endpoint. No new observations or survival probabilities are assumed. For \(\lambda=\lambda_i>0\) the largest normalized weight is
\[
 \frac{g^{m-1}}{P_\lambda(m)}
 =\frac{\lambda}{g(1-g^{-m})}
 \le\frac{\lambda+1/m}{g}
 \le\lambda+B/N .
\]
The first inequality uses \(g^m\ge1+m\lambda\). At zero the weight is exactly \(1/m\). Weighted Jensen on the entire padded sequence therefore gives \(g^m s_{i,a}+L_iP_\lambda(m)\). All \(z\)'s in this calculation use the actual order-specific prefix, even when an earlier run was charged to another map.

Since \(U_i\ge N\) for every branch under the lower convention,
\[
 L_i\le B+\log(U_i/N)+O_Q(\log B)+\log(1+\lambda_i N).
\]
The strongest branch cancels the first term against \(W_d=B\). For any other branch (3) gives \(B-\log N\le\log W_i+\lambda_i N\). Thus for every branch
\[
 e_i=(L_i/W_i-1)_+
 \ \le\ C_Q\,\log B/B+2\lambda_i N/B .
\]
Multiplication by \(\min(N,1/\lambda_i)\) proves (5) because \(\lambda_i\min(N,1/\lambda_i)\le1\). This holds at both endpoints and across \(\lambda_i N=1\), uniformly for moving orders and \(B\le W_i\le H\).

The extra \(u_i=\lceil e_i\min(N,1/\lambda_i)\rceil\) steps suffice because \(P_\lambda(m)/g^m\le\min(m,1/\lambda)\) and \(P_\lambda(m+u_i)-P_\lambda(m)\ge u_i g^m\). Also \(H\le s_{i,n}+\log(B^2 U_i)\), with the last term at most \(W_i+2\log B\le 3W_i\) eventually. One can take
\[
 D=\lceil N/B\rceil+\max_i u_i+3=O_Q(N\log B/B)
\]
since \(N\gtrsim B\). If \(n=0\) the strongest terminal condition is impossible for large \(T\).

## Switching and counting

Iterating \(F\) minimizes the endpoint because all maps increase. The iterates strictly increase, so an active slope cannot rise. Equal active slopes either coincide or the larger intercept never minimizes. A fixed tie rule yields at most one run per map in descending index order. If their lengths sum to \(n+dD\), then \(\sum_i(a_i-D)_+\ge n\). Allocate \(n\) pulls in chronological order up to these capacities. Empty runs can be ignored, as every map increases its argument on the nonnegative half-line.

At each occupied run's end the computed endpoint dominates that order's true exponent after the assigned prefix. For the next occupied run the incoming true exponent is no larger by (4). Applying the run bound and monotonicity proves the invariant by induction. The last occupied run has its three terminal steps included, so \(F^{n+dD}(0)\ge H\). Consequently \(n\ge N-dD\), also immediate when \(n\ge N\). Integrating, summing over arms, and applying the reference gap \(1-2/B\) gives the claimed remainder.

No monotonicity of the auxiliary limits is needed. Ties of orders, a vacuous cap \(W_i=H\), a minimal cap \(W_i=B\), and a single promise cause no change. Growing \(d\), vanishing \(Q\), and limits below the stated range are outside this conclusion.
