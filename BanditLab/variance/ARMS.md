# A precision index for a changing noise budget

Let K ≥ 2 arms have fixed values with range at most B. For a horizon T, a known \(V>0\), consider centered errors that are conditionally sub-Gaussian with proxy \(v_t\), announced at the round before choosing an arm. Require \(\sum_t v_t^2\le V\) almost surely. Proxies can depend on the history. The conclusion concerns expected cumulative gaps against the best true mean. For \(T<K\), a trivial \(TB\) bound suffices. Suppose \(T\ge K\). Define
\[
 u=\sqrt{V/K},\quad R=T/K,\quad
 L(x)=\begin{cases}0&x\le1,\\1+L(\log x)&x>1.\end{cases}
\]
Use \([z]_+=\max(z,0)\). An index policy has expected cumulative gap at most a universal constant times
\[
 \min\left\{TB,\ \sqrt{KV}+KB\left(1+[L(R)-L(B/u)]_+\right)\right\}.       \tag{1}
\]
A more precise upper bound replaces the second term inside the sum by
\(\sum_{i:\Delta_i>0}\Delta_i(1+[L(R)-L(\Delta_i/u)]_+)\)
where \(\Delta_i\) is the true gap. At V = 0 play each arm once before committing. This note handles \(V>0\).

## Rule

For each arm retain the precision \(P_i=\sum_{s<t:I_s=i} v_s^{-2}\), and the mean \(M_i\) weighted proportionally to the precisions. A zero proxy sets the mean to the exact value and the precision to infinity forever. Put
\[
 \delta_t=\max\{u/R,\,v_t^2/u\},\qquad
 U_i=M_i+\sqrt{\frac{A}{P_i}\log_+\frac{1}{P_i\delta_t^2}},
 \quad A=128,
 \qquad \log_+ x=\max(0,\log x).
\]
Use infinite index for zero precision and the exact value for infinite precision. Choose a maximal index. Since \(\sum_t\delta_t\le 2Ku\), gaps bounded by a fixed multiple of the current \(\delta_t\) are affordable. No assumption about independence of proxy choices is needed.

## An upper index can fail at many precisions

Let \(\mu_*=\max_i\mu_i\). For each nonempty band \(d\le\Delta_i<2d\), with d on the dyadic grid starting at B and descending, let \(m_d\) be the number of arms with gap at most \(d/4\). If the selected index is below \(\mu_*-d/2\), every one of these \(m_d\) indices is below its own mean by at least \(d/4\). For each integer \(k\ge1\) consider rounds with
\[
             2^k\le d/\delta_t<2^{k+1}.
\]
Writing \(S_i=P_i(M_i-\mu_i)\), one such failure for a given near-optimal arm entails
\[
  -d S_i\ge x/4+\sqrt{A x\log_+(4^k/x)},\qquad x=P_i d^2.
\]
The probability of ever crossing this boundary is small. For \(2^j\le x<2^{j+1}\), \(j\in\mathbb Z\), lower bound the right side by
\[
 b_j=2^j/4+\sqrt{A\,2^j(2k-j-1)_+\log2}.
\]
For a fixed j the exponential process
\(\exp(-\lambda d S_i-\lambda^2 x/2)\)
with \(\lambda=b_j/2^{j+1}\) is a nonnegative supermartingale starting at one. At the stated crossing it is at least \(\exp(b_j^2/2^{j+2})\). Stop accumulating before any noiseless observation of this arm and consider crossings only while its finite precision is positive.

For any chosen j for each of the \(m_d\) arms, multiply the corresponding exponential processes stopped upon crossing their respective boundaries. Only one selected arm updates at each step, with conditional exponential moment at most one. The product is itself a nonnegative supermartingale. Therefore the probability all these crossings occur is at most the product of the reciprocal thresholds, even under adaptive selection. Sum over the countable choices of the j's. The probability of ever selecting a low index in this d,k band is at most \(p_k^{m_d}\), where
\[
 p_k=\sum_{j\in\mathbb Z}
 \exp\{-2^j/64-(A/4)(2k-j-1)_+\log 2\}\le C2^{-6k}.
\]
For the inequality, take \(j\le k\) and sum the linear exponent geometrically, then sum the doubly exponential tail for \(j>k\). For a single low index round all the requisite crossings have already occurred. No time union is needed.

Order the occupied gap bands from small to large. Each band counts the optimal arm plus one arm from every occupied band three or more octaves below it. In particular each band of rank r starting at one satisfies \(m_d\ge\max(1,r-2)\). For large k with \(p_k\le1/2\) we obtain
\[
              \sum_{\text{occupied } d}p_k^{m_d}\le 4p_k.
\]
In a fixed k band the total gap, pathwise, is at most \(2^{k+2}\sum_t\delta_t\). Multiplying by the probability bound above and summing large k gives \(O(Ku)\) for all such low-index pulls. All ratios below the fixed cutoff cost \(O(Ku)\) without any probability argument. This use of all nearly optimal arms avoids a union bound that would grow with the number of distinct gap scales.

## When the chosen index is high

Fix a suboptimal arm with \(\Delta_i=\Delta\). Consider only the remaining pulls, where \(\delta_t\le\Delta\) and \(U_i\ge\mu_*-d/2\ge\mu_i+\Delta/2\). Set
\[
        x=P_i\Delta^2,\qquad \theta=\Delta/u .
\]
Each such pull increases x by at least \(\theta\Delta/\delta_t\ge\theta\), or makes the arm exact. Before any pull in this class, x is finite. Therefore at most \(1+1/\theta\) pulls occur with \(x<1\).

For \(n\le x<n+1,\ n=1,2,\ldots\), a positive empirical deviation of at least \(\Delta/4\) ever occurring has probability at most \(\exp[-n^2/(32(n+1))]\). This follows with the preceding exponential process, reversing the sign, using \(\Delta\) for d and \(\lambda=n/(4(n+1))\). There are at most \(1+1/\theta\) relevant pulls in this unit interval. Summation charges \(O(\Delta+u)\) in expectation to the arm.

Every remaining pull has radius at least \(\Delta/4\). For \(x\ge1\) this gives
\[
 \frac{x}{16A}\le\log\frac{\Delta^2}{x\delta_t^2},\qquad
 x_{\rm next}-x\ge \theta\sqrt{x}\exp(c x),\qquad
 x\le c^{-1}\log_+(\theta R),\quad c=1/(32A).
\]
Other pulls in between can only increase precision. The following elementary count explains the extra term. The first step with positive precision contribution among all relevant pulls ensures \(x\ge\theta\) for later ones. Up to \(x_0=C_c(1+\log_+(1/\theta))\), the number of radius-dominated pulls at \(x\ge1\) is bounded by
\(\sum_{n\le x_0}(1+\theta^{-1}e^{-cn})\le C(1+1/\theta)\).
Choose \(C_c\) large enough so that for \(x\ge x_0\), \(y=cx/2\) satisfies \(y_{\rm next}\ge\exp(y)\). Thus L(y) increases at least one per remaining step. For the first such step after a previous relevant pull, \(L(y)\ge L(\theta)-C\), and throughout, \(L(y)\le C+\max\{L(\theta),L(R)\}\). These comparisons use only that multiplying an argument by a fixed positive constant or squaring an argument greater than one changes L by a bounded amount, immediate from \(z^2\le e^z\) for large z. The total cost for this arm is consequently
\[
              O\left(u+\Delta(1+[L(R)-L(\Delta/u)]_+)\right).
\]
For \(0<\Delta\le B\), use \(L(B/u)\le C+\max\{L(\Delta/u),L(B/\Delta)\}\) and the boundedness of \(L(z)/z\) for \(z\ge1\). This gives (1).

The initial positive-precision step at small x and the possible single pull in each subsequent large precision jump are essential. A continuous accounting of information would omit the iterated logarithm.

