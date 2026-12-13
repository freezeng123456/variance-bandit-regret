# A probability-bucket policy for predictable laws with an expected variance cap

## Working brief

**Question.** Does the proposed order survive when the maximum conditional variance budget holds only in expectation, uniformly in growing arm count?

**Assumptions.** Bounded bandit losses, known horizon and expected budget, constant conditional means, fresh actions independent of the current vector given the past.

**Evidence.** One-sided clipping of optimistic FTRL lets a missed negative residual hurt only the fixed comparator. Storing the previous observation separately for each arm and probability interval turns comparator exposure into a linear variance charge. First observations in high-probability intervals have a summable square-root cost. No quota, stopping-time completion, priority, or pathwise budget is used.

**Obstacle.** Choosing the interval from the sampling probability would make the predictor implicit. Use the unhinted FTRL probabilities for intervals. Square-root curvature bounds their ratio to the actual probabilities.

**Next decisive test.** Independently verify the same-interval exposure identity under adaptive kernels, and the first-visit charges at both endpoints. This note proves an upper bound only. It makes no priority or empirical claim.

## Model and claim

Let \(2\le K\le T\). Use losses \(\ell_{ti}\in[0,1]\) with fixed conditional means \(\mu_i\), and write
\[
 v_t=\max_i\mathbb E_{t-1}(\ell_{ti}-\mu_i)^2,
 \qquad \mathbb E\sum_{t=1}^T v_t\le Q .
\]
The pre-action filtration includes all past action and observation history. Each current vector is conditionally independent of the fresh action coin. No independence between coordinates or across time is required. Set \(L=\log(eT/K)\) and \(q=Q/K\). The policy below gives
\[
 \mathbb E\sum_t(\mu_{I_t}-\min_i\mu_i)
 = O\!\left(\min\!\left\{T,\ K\left(1+\frac{L}{\log(e+L/q)}\right)+\sqrt{KQ}\right\}\right)
\]
with the fraction set to zero at zero budget.

For \(Q=0\), visit each label once and commit. The construction below covers all positive budgets. It uses the [weighted policy's](WEIGHTED.md) potential with fixed coefficients but a different loss estimate and predictor.

## Policy

Fix an interval ratio \(B>1\) and a clipping width \(c>0\). Let \(\beta\ge2\sqrt K\) and use
\[
 R(x)=2\beta\left(\sqrt K-\sum_i\sqrt{x_i}\right)-2c\sum_i\log(Kx_i),\qquad
 P(a)=\arg\min_{x\in\Delta_K}\{\langle a,x\rangle+R(x)\}.
\]
The minimizer is unique and interior. Let \(A_0=0\). At each step compute \(z=P(A_{t-1})\). For each arm, assign \(z_i\) to one of
\[
 [B^j/K,B^{j+1}/K),\ j\ge0,\qquad
 [B^{-j-1}/K,B^{-j}/K)\cap[1/T,1/K),\ j\ge0,
\]
or the region \(z_i<1/T\). Ignore empty intervals. Each arm stores the most recent raw loss separately in each interval. Use that value as \(m_i\), using zero if empty or below \(1/T\). Draw \(I_t\sim p=P(A_{t-1}+m)\), set
\[
 d=\max\{\ell_{t,I_t}-m_{I_t},-c\},\qquad
 \widehat\ell_t=m+e_{I_t}d/p_{I_t},\qquad A_t=A_{t-1}+\widehat\ell_t .
\]
Store the raw loss only for the played arm's current interval, discarding observations from below \(1/T\).

## Why the intervals are predictable

The change of the simplex multiplier on adding \(m\in[0,1]^K\) lies between \(-1\) and zero, with the multiplier added to the objective gradient. Outside that interval all coordinates would change strictly in the same direction. Hence the change in each separable regularizer derivative has magnitude at most one. Since
\[
 x R_i''(x)=\frac{\beta}{2\sqrt x}+\frac{2c}{x}\ge1,
\]
integration gives \(e^{-1}z_i\le p_i\le e z_i\). In fact \(e\) can be replaced by \(e^{1/\sqrt K}\), but the weaker version suffices.

## Comparator exposure

Conditional on the past,
\[
 \mathbb E_{t-1}\widehat\ell_{ti}=\mu_i+b_{ti},\qquad
 b_{ti}=\mathbb E_{t-1}(m_i-\ell_{ti}-c)_+\ge0 .
\]
This bias vanishes at empty intervals and below the cutoff. In a populated interval it is at most
\[
 b_{ti}\le\frac{(m_i-\mu_i)^2+v_t}{4c}
\]
by \((u-c)_+\le u^2/(4c)\). Only the comparator pays this nonnegative bias in a regret upper bound.

Fix one label \(i\). Write \(H_t\) for its current interval being populated and \(D_t=(m_i-\mu_i)^2\). Both are predictable, so
\[
 \mathbb E\sum_t\mathbf1_{H_t}D_t
 =\mathbb E\sum_t\mathbf1_{H_t}\frac{\mathbf1_{\{I_t=i\}} D_t}{p_{ti}}.
\]
On the right, pair each such visit \(t\) with its preceding visit \(s\) to the same interval for that arm. This is injective on every realized sequence. We have \(D_t=(\ell_{si}-\mu_i)^2\) and \(p_{si}/p_{ti}\le e^2 B\), so the right side is at most
\[
 e^2 B\,\mathbb E\sum_s\frac{\mathbf1_{\{I_s=i\}}(\ell_{si}-\mu_i)^2}{p_{si}}
 \le e^2 B Q .
\]
The last inequality conditions at \(s\), after dropping all restrictions on the future. This charges even the exposure after an observation with no later play on a given realized path. There is no conditional independence assumption on the subsequent waiting time. Consequently every fixed probability vector \(u\) satisfies
\[
 \mathbb E\sum_t\langle u-p_t,b_t\rangle\le(1+e^2 B)Q/(4c). \tag{1}
\]

## Stability and first observations

The optimistic FTRL potential \(\Phi(a)=\min_x\{\langle a,x\rangle+R(x)\}\) has \(\Phi(0)=0\). Put \(y=P(A_t)\). The per-round excess of \(\langle p,\widehat\ell_t\rangle\) over \(\Phi(A_t)-\Phi(A_{t-1})\) is at most
\[
 \langle p-y,\widehat\ell_t-m\rangle-D_R(y,p).
\]
Indeed, evaluate the past objective at \(p\) instead of its minimizer and use stationarity for the hinted objective. Dropping the other coordinates' nonnegative divergences gives the upper bound at \(x=p_{I_t}, r=y_{I_t}/x\)
\[
 d(1-r)-2c(r-1-\log r)-\beta\sqrt x(1-\sqrt r)^2. \tag{2}
\]

* For a repeated visit to a populated interval, dropping the power divergence and optimizing over \(r>0\) gives \(d-2c\log(1+d/(2c))\le d^2/(2c)\). This uses \(d\ge-c\) and \(w-\log(1+w)\le w^2\) for \(w\ge-1/2\). Across repeated visits, \(d^2\le(\ell_{ti}-\ell_{si})^2\le2[(\ell_{ti}-\mu_i)^2+(\ell_{si}-\mu_i)^2]\). Each played noise square enters at most twice. Thus total expected repeated stability is at most \(2Q/c\).
* For the first visit to any interval, or below the cutoff, \(0\le d\le1\). Expression (2) is at most one. The number of first visits below \(1/K\) and at least \(1/T\) is at most \(K\lceil\log(T/K)/\log B\rceil\). The expected count of plays below the cutoff is at most \(eK\), by \(p_i\le e z_i\).
* For a first visit in a high interval \(j\ge0\), use \(1-r\le2(1-\sqrt r)\) in (2) and optimize the quadratic to give \(d^2/(\beta\sqrt x)\le \sqrt e\,B^{-j/2}/2\). This sums to at most \(K\sqrt e/[2(1-B^{-1/2})]\). This is where a possible extra \(K\log K\) is removed.

## Bound and tuning

First take \(\beta=2\sqrt K\). Set \(u=(1-K/T)e_{i_*}+\mathbf1/T\) for a fixed mean minimizer. The smoothing cost is at most \(K\), and \(R(u)\le4K+2cK\log(T/K)\). Telescoping the potential, using \(\Phi(A_T)\le\langle u,A_T\rangle+R(u)\), then (1) and the stability charges, gives
\[
 \mathbb E R_T\le K\left[5+e+\left\lceil\frac{\log(T/K)}{\log B}\right\rceil
 +\frac{\sqrt e}{2(1-B^{-1/2})}+2c\log(T/K)\right]
 +\frac{9+e^2 B}{4c}\,Q .\tag{3}
\]
Here \(R_T\) denotes cumulative mean gap. This inequality itself holds at every positive \(B>1,c>0\), including for large budgets.

For \(0<q<L\), use that choice and let \(H=\log(e+L/q)\), \(B=e^{H/2}\), \(c=1/H\). The first bracket is \(O(1+L/H)\). For \(x=L/q>1\), \(\sqrt{e+x}\log^2(e+x)/x\) has a finite supremum, so \(QBH=O(KL/H)\).

For \(q\ge L\), use the same policy with \(c=1\), \(B=e\) and \(\beta=2\sqrt Q\ge2\sqrt K\). Now there is no clipping bias, \(R(u)\le4\sqrt{KQ}+2K\log(T/K)\), and the first-visit bounds are unchanged. On a repeat, (2) is at most \(2d^2/(\beta\sqrt x)\). Indeed the derivative is nonpositive at \(r\ge2\) since \(d\ge-1\), and on \(0<r\le2\) the power divergence is at least \(\beta\sqrt x(r-1)^2/8\). Pairing previous visits again, the total expected repeated cost is at most
\[
 \frac{4(1+e\sqrt B)}{\beta}
 \mathbb E\sum_t\frac{(\ell_{t,I_t}-\mu_{I_t})^2}{\sqrt{p_{t,I_t}}}
 \le \frac{4(1+e\sqrt B)}{\beta}\sqrt K Q
 = O(\sqrt{KQ}).
\]
The inequality uses \(\sum_i\sqrt{p_{ti}}\le\sqrt K\). As \(\log(e+L/q)\le\log(e+1)\), the \(O(KL)\) terms are affordable. The deterministic bound \(R_T\le T\) completes the claim.

## A sharp coefficient when both scales diverge

Suppose \(D=\log(e+L/q)\to\infty\) and \(M=L/D\to\infty\). There is a policy with regret at most
\[
 (1+o(1))(K-1)M
\]
uniformly in \(K\). This is the upper counterpart of the [checkpoint construction](BUCKET_LOWER.md). In this section \(q=L/(e^D-e)=O(Le^{-D})\), and hence \(\sqrt{KQ}=o(KM)\).

**Growing arm count.** For \(K>D\), take \(\beta=2\sqrt K\), \(B=e^D/D^5\) and \(c=D^{-2}\) in (3). The ceiling term equals \((1+o(1))M\). The barrier costs \(O(KL/D^2)\). The variance charge is \(O(KL/D^3)\) and the remaining terms are \(O(K)\). As \(K/(K-1)\to1\), this proves the claim on this branch.

**Smaller arm count.** For \(K\le D\) use the inspection argument of [MOMENTS](MOMENTS.md), changing the tuning and using the simple bucket policy for ordinary slots. Set
\[
 \tau=D^{-2},\qquad n_0=1+QD^7,\qquad F=e^D/D^9,\qquad n_j=n_0F^j.
\]
All statements concern sufficiently large \(D,M\), so \(F>1\). Since \(Q\le Dq\), we have \(n_0=o(M)\). Let \(J\) be the first \(j\ge0\) with \(n_j\ge T\). Then \(J\le1+\log(T)/\log F\le(1+o(1))M\), since \(\log T=L-1+\log K\le L+\log D\).

For a pilot, inspect each label once in order. At each slot use a fresh mark of probability \(1/n_0\) until the next inspection, and fill other slots arbitrarily. Store the raw inspected losses \(a_i\). Next, in epochs \(j=0,\ldots,J-1\), inspect each label once in order with fresh mark probability \(1/n_j\). Stop inspecting at the first conflict \(|\ell_{ti}-a_i|>\tau\), and restart on all arms. Before conflict, use one uninterrupted ordinary run on
\[
 U=\{i:a_i\le a_{\min}+4\tau\},\qquad a_{\min}=\min_i a_i,
\]
on all noninspection slots after the pilot, including after all inspection epochs finish. End every instruction at the horizon. Pilot cost is at most \(Kn_0\) in expectation. The inspections after the pilot cost at most \((K-1)J\) pathwise, since each reached epoch inspects each arm at most once.

The mark probability never exceeds \(1/n_0\). Thus the expected sum of squared noise on all inspections, including the pilot, is at most \(Q/n_0\). Any conflict implies an error above \(\tau/2\), so restart probability is at most \(4Q/(n_0\tau^2)\le4D^{-3}\).

Call a pilot unsafe if some \(|a_i-\mu_i|>2\tau\). Write \(p_j\) for the probability of unsafe entry into epoch \(j\), including the terminal uninspected phase \(J\). Fix the first offending arm at pilot completion. Reaching the next phase without conflict requires this arm to have been inspected on an error above \(\tau\) in the current epoch. Predictable marking gives
\[
 p_{j+1}\le\mathbb E V_j/(n_j\tau^2),
\]
where \(V_j\) counts the actual variance spend in epoch \(j\), zero if unstarted. A reached epoch has expected remaining length at entry at most \(K n_j\), and the terminal phase lasts at most \(T\le n_J\). The expected unsafe ordinary cost before restart is at most
\[
 K\sum_{j=0}^J n_jp_j\le K(n_0+FQ/\tau^2)=o(KM),
\]
using \(FQ/\tau^2=O(L/D^4)\). No conditioning on a rare path's future budget occurs.

For both ordinary runs on \(k\) arms use \(B=e,c=1,\beta=2\sqrt k\) with the nominal horizon \(T\). For one arm simply play it. In the initial run, clip losses to \([a_{\min}-3\tau,a_{\min}+7\tau]\) and affinely rescale this interval to \([0,1]\). On a safe pilot, \(U\) includes a minimizer and all its means lie at least \(\tau\) inside the clipping interval. Projection weakly decreases squared deviation from each arm's center. The expected change in loss from clipping is bounded in magnitude by \(v_t/\tau\), since it occurs only on a deviation of at least \(\tau\). The restarted run uses raw losses.

For precision, the \(c=1\) proof of (3) through a stopped run has zero estimator clipping bias. It bounds expected comparison to the fixed best label by \(O(k\log(eT))\) plus twice the expected sum of played squared deviations about the respective fixed centers, in normalized units. The first-visit counts and potential bound hold through every prefix. Each ordinary slot is designated before its own fresh action draw, so unbiasedness applies on that slot, including on a run-start event. Arbitrary fixed centers suffice for the paired-repeat inequality, without stationarity of the clipped laws. Thus after undoing the interval scaling and paying both clipping biases, the safe ordinary cost plus the full restart cost is
\[
 O\!\left(K(\tau+D^{-3})\log(eT)+Q/\tau+Q\right)=o(KM).
\]
Combining the four costs gives the claimed coefficient. This branch choice addresses the leading factor only. The earlier single policy already attains the uniform order.

No empirical advantage over MOSS follows from these bounds.
