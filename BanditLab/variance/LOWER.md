# A lower bound from repeated testing at increasing precision

Let \(K\ge2\), \(T\ge1\), \(B>0\), and let the K stationary means lie in \([0,B]\). The variance proxies are announced before each action and \(\sum_{t=1}^T v_t^2\le V\). Let \(L(x)\) for \(x>0\) count the natural logarithms needed to reach a value at most one, with \(L(x)=0\) on \((0,1]\). For \(V>0\) put
\[
 a=\max(1,KB^2/V),\qquad d=[L(T/K)-L(a)]_+.
\]
Set \(d=0\) at \(V=0\).

**Claim.** Every policy has worst-case expected cumulative regret at least a universal constant times
\[
 \boxed{\min\{BT,\ \sqrt{KV}+BK(1+d)\}} .
 \tag{1}
\]
One deterministic variance sequence with independent Gaussian errors gives all three lower bounds. The policy can know that sequence in full. In particular for fixed \(K\ge2\), B and positive V, a uniform bound of order \(BK+\sqrt{KV}\) is impossible. The dependence on tiny V matters. If \(L(a)\) reaches \(L(T/K)\), the additional term vanishes.

## One deterministic schedule

For \(V>0\), take
\[
 Z=\sum_{t=1}^T(1+t/K)^{-2}\le K,\qquad
 v_t^2=\frac{V}{2T}+\frac{V}{2Z}(1+t/K)^{-2}.
 \tag{2}
\]
The bound on Z follows by comparison to the integral starting at zero. The budget is exactly V. At time t the chosen arm's observation is Gaussian with its fixed mean and this variance, independently of the history given the arm. The constant half of the schedule supplies the usual stochastic lower bound. The decreasing half keeps the cumulative information at any prefix polynomial in its length.

**First visits.** On a zero-mean trajectory, at most t distinct arms have been seen through time t. Choose a uniformly hidden arm and raise its mean to B. Couple observations and policy coins until the hidden arm is first played. For \(t\le\min(T,\lfloor K/2\rfloor)\), the probability of no hit through t is at least one half, so the expected regret is \(\Omega(B\min(T,K))\). This applies also at \(V=0\), when only this bound is needed.

**Ordinary noise.** Write \(P_0\) for the all-zero model, and \(P_i\) for the alternative with mean \(\Delta\) at arm i alone. Let \(N_i\) count its pulls. The Gaussian chain rule and (2) give
\[
 {1\over K}\sum_i {\rm KL}(P_0,P_i)
 \le {\Delta^2 T\over KV}\sum_i\mathbb E_0 N_i
 = {\Delta^2 T^2\over KV}.
\]
By total variation, Pinsker and concavity of the square root,
\[
 {1\over K}\sum_i\mathbb E_i(N_i/T)
 \le {1\over K}+{\Delta T\over\sqrt{2KV}} .
\]
Take \(\Delta=\min(B,\sqrt{KV}/(4T))\) to obtain \(\Omega(\min(BT,\sqrt{KV}))\).

## An arm that looks inferior must be checked again

Now use a different base model. Arm one has mean \(B/2\) and all others have mean \(B/4\). Alternative i, for \(2\le i\le K\), raises only arm i to \(3B/4\). Reuse \(P_0,P_i\) for these new laws. Write R for the largest expected cumulative regret among them and \(r=R/(BK)\).

Consider a block of \(K b\) consecutive pulls starting immediately after time \(K m\), with integer \(m\ge0\), \(b\ge1\), and fitting inside T. Let \(E_i\) be the event of skipping arm i throughout this block. On the alternative every such pull costs at least \(B/4\), hence
\[
 P_i(E_i)\le4r/b.
 \tag{3}
\]
The binary divergence of the two probabilities of \(E_i\) is bounded by the KL divergence of the **prefix ending at time \(Km\)**. Given the prefix, simulate the policy through the block only until it chooses i or the block expires. No observation of i in the block is needed to compute the event, and all other arm laws are identical in the two models. This simulation gives the same probability kernel from prefixes to the event under both laws. Data processing therefore applies. Equivalently, use the stopped experiment just before the first observation of i during the block.

Let \(P^n\) denote a prefix law. Since the changed arm differs by \(B/2\), the average prefix divergence satisfies
\[
 \begin{aligned}
 {1\over K-1}\sum_{i=2}^K {\rm KL}(P_0^{Km},P_i^{Km})
 &= {B^2\over8(K-1)}\mathbb E_0
        \sum_{t\le Km}{\mathbf1\{A_t\ne1\}\over v_t^2}\\
 &\le {B^2\over8(K-1)} K m\,{2K\over V}(1+m)^2
 \le {a\over2}(1+m)^3.
 \end{aligned}
 \tag{4}
\]
Averaging over alternatives is important for the scale \(KB^2/V\). For \(b>4r\), the binary inequality \(\mathrm{kl}(x,y)\ge x\log(1/y)-\log2\), together with (3)–(4), gives
\[
 {1\over K-1}\sum_{i=2}^K P_0(E_i)
 \le {\tfrac a2(1+m)^3+\log2\over \log(b/(4r))}.
 \tag{5}
\]
The first-visit lower bound on this family also ensures \(r>0\), since the same first action cannot be optimal on all these models.

Define integers
\[
 m_0=0,\quad b_j=\left\lceil\exp\{8a(1+m_j)^3\}\right\rceil,
 \quad m_{j+1}=m_j+b_j,\quad
 J=\max\{j:K m_j\le T\}.
\]
Suppose \(J\ge1\) and \(r<J/32\). In each of the disjoint blocks \(\lfloor J/2\rfloor\le j<J\), one has \(m_j\ge j\) and \(4r<J/8\le\exp(4a(1+m_j)^3)\). The denominator in (5) is at least \(4a(1+m_j)^3\). Its right side is below one half. Under the base model at least \((K-1)/2\ge K/4\) distinct inferior arms are played in expectation in each such block. This costs at least \(BK/16\) per block and at least \(BKJ/32\) in total, contradicting the supposition. Thus
\[
 R\ge BKJ/32 .
 \tag{6}
\]

## Counting the blocks, including tiny V

For \(x=\max(a,m_j,1)\),
\[
 m_{j+1}\le\exp(66x^4)\le\exp^{\circ4}(x).
\]
Indeed \(8a(1+m_j)^3\le64x^4\), and the extra summand and rounding fit inside the first inequality. For the second, \(\log(66x^4)\le9x\le\exp(\exp x)\) for \(x\ge1\). Hence \(L(\max(a,m_{j+1}))\le L(\max(a,m_j))+4\). Since \(m_{J+1}>T/K\),
\[
 L(T/K)\le L(a)+4(J+1).
\]
For \(T\ge K\), the first-visit lower bound and (6) yield \(\Omega(BK(1+d))\). For \(T<K\) the first-visit argument alone gives \(\Omega(BT)\). Combining with ordinary noise proves (1). If the iterated logarithm is instead expressed as the number of iterations needed to get from \(T/K\) to a value at most a, that count differs from d by at most one. This follows by applying L to the last value above a and the first value at most a.

The obstruction comes from small positive variances. With exactly noiseless observations an arm's first observation fixes its mean. With positive variance, an event of omitting an arm during a long future block can still have measurable probability under an alternative in which that arm is optimal. Increasing the later block length can overcome the smallness of this probability. All prefix comparisons above allow the policy to depend on the full horizon.

With \(u=\sqrt{V/K}\), the upper-bound normalization uses \(L(B/u)\). It is equivalent here. For \(x\ge1\), \(x\le x^2\le e^x\) implies \(L(x)\le L(x^2)\le L(x)+1\), while both counts vanish for \(0<x\le1\). Thus replacing \(L(a)\) by \(L(B/u)\) changes d by at most one.

For an obstruction on a single infinite schedule, drop the constant component of (2) and use \(v_t^2=(V/K)(1+t/K)^{-2}\) for every \(t\ge1\). Its total variance is at most V. The prefix bound (4) improves by a factor of two. The first-visit and repeated-testing bounds therefore apply simultaneously to this same schedule at any horizon, even for policies tuned to T. This last observation only concerns the repeated-testing obstruction. The constant component of (2) supplied the separate ordinary-noise bound.
