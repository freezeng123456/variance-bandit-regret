# A small spread of means with a full observation range

Let \(K\ge2,\ T\ge K,\ 0<b\le1\). Loss vectors in \([0,1]^K\) have a public-history law with fixed conditional means \(\mu_i\) satisfying \(\max_i\mu_i-\min_i\mu_i\le b\). The common location is unknown. The learner sees only the selected loss after a fresh independent action. Supply a bound \(\mathbb E V\le Q\) for \(V=\sum_t v_t,\ v_t=\max_i\operatorname{Var}_{t-1}(\ell_{ti})\). This is an on-policy assumption. Let
\[
 H(x)=1+\log_+ x,\quad L=H(T/K),\quad q=Q/(K b^2),\quad
 D=H(T b/\sqrt{KQ}).
\]
Then expected cumulative gap is at most a universal constant times
\[
 \min\left\{Tb,\
 Kb\left(1+\frac{L}{\log(e+L/q)}\right)+\sqrt{KQ}
 +\min\{\sqrt{KQD},\ K H(Tb/K)\}\right\}.                           \tag{1}
\]
Take the fraction and both Q-dependent noise terms as zero at \(Q=0\). The new term arises because the noise can extend beyond the interval of means. The policy needs the diameter bound and no fixed center.

## A common argument with a probability floor

Adapt the [probability-bucket policy](../BUCKET.md). Fix a working width \(a\in[b,1]\). If \(Ta^{-1}b\le K\) use the trivial \(Tb\) bound. Otherwise restrict both minimizations to simplex coordinates at least \(f=a/(Tb)<1/K\). Use regularizer
\[
 R(p)=2\beta(\sqrt K-\textstyle\sum_i\sqrt{p_i})-2c\sum_i\log(Kp_i),
 \qquad\beta\ge 8a\sqrt K,\quad c>0.
\]
Use the unhinted minimizer z for sorting into probability intervals of ratio \(\rho>1\) anchored at \(1/K\). Intersect the low intervals with \([f,1/K)\). Store the latest **raw** observation of each label in each interval it enters when selected. Run the following after one arbitrary initial play costing at most b.

1. Let C be the last actual observation, from whichever label was played. Set \(J=[C-2a,C+2a]\). In a populated interval take \(m_i\) to be the stored value projected on J. For an empty interval use \(C-2a\). Minimize again with hint m, obtaining p.
2. Play \(I\sim p\), observe its raw loss and project it on J to get X. Use the estimate \(\widehat\ell=m+e_I d/p_I\) with \(d=\max\{X-m_I,-c\}\). Update the cumulative estimated losses and store the raw loss.
3. In the special full-range configuration \(a=1\), one can instead use \(J=[0,1]\) and zero as the empty hint.

The two simplex multipliers differ, up to a constant common shift of the hints, by a quantity in \([-\max m,-\min m]\). Indeed the coordinate solutions are monotone in that multiplier, clamped from below at f, and at least one coordinate exceeds f. The derivative in log probability is \(xR_i''(x)\ge\beta/2\ge4a\). Clamping is nonexpansive in log probability. Thus \(e^{-1}z_i\le p_i\le e z_i\). The optimistic potential argument still holds with the floor, since first-order optimality on the restricted simplex gives the needed nonnegative directional derivative.

## Bias under a moving center

Let \(E_t\) denote the absolute error of the preceding raw reading about its own mean. Then \(\mathbb E\sum_{t\ge2} E_t^2\le Q\). For every label i its mean is within \(b+E_t\) of C, so its distance from J is at most \((E_t-a)_+\). For any raw loss Y on i,
\[
 |\operatorname{proj}_J Y-Y|\le(|Y-\mu_i|+E_t-a)_+
 \le ((Y-\mu_i)^2+E_t^2)/(2a).
\]
Consequently projection changes each conditional mean by at most \((v_t+E_t^2)/(2a)\). Both sides of any comparator difference together cost \(O(Q/a)\).

Residual truncation adds a nonnegative conditional bias, zero on empty intervals. For a populated interval with raw source value Z, projection is nonexpansive and
\[
 (m_i-\operatorname{proj}_JY-c)_+\le (Z-Y)^2/(4c).
\]
Only a fixed comparator must pay this bias. Conditional on the past the square has expectation at most \((Z-\mu_i)^2+v_t\). The [exposure identity](../BUCKET.md) applies unchanged because the stored value is raw. For a fixed i, weight each actual return by \(1/p_{ti}\) and pair it with its previous actual play in that same interval. Each source is used at most once and \(p_{\rm source}/p_{\rm return}\le e^2\rho\) pathwise. Drop any requirement for a future return before taking expectations at the source. Thus the total expected bias for any fixed simplex comparator is at most \((1+e^2\rho)Q/(4c)\) in addition to projection bias.

## Stability and tuning

On a populated return \(d^2\le (Y-Z)^2\), so the repeated stability cost is at most \(2Q/c\) by charging each played squared error at most twice. On a first play in an interval \(0\le d\le4a\). At low probabilities pay \(4a\) per first play. At high probabilities the square-root divergence gives \(d^2/(\beta\sqrt{p_I})\le 2\sqrt e\,a\rho^{-j/2}\) at high index \(j\ge0\). The smoothed comparator \(u=(1-Kf)e_*+f\mathbf1\) costs at most \(TKfb=Ka\) in true regret. Its regularizer is at most \(2\beta\sqrt K+2cK\log(1/(Kf))\). With \(\rho\ge\sqrt e,\ \beta=8a\sqrt K,\ L_a=H(Tb/(Ka))\), the total is
\[
 O\!\left( Ka[1+L_a/\log\rho]+cK L_a+Q/a+\rho Q/c\right).            \tag{2}
\]
These calculations hold also through stopped prefixes, with the comparator and floor fixed for the nominal horizon. The variance terms charge actual run slots. On any run-start measurable event satisfying the width hypothesis the deterministic costs acquire that event's probability while the variance costs use the actual spend restricted to that event. For interleaved runs the preceding raw reading means the preceding one in the same run. Slots must be designated before the run's fresh action coin by a policy whose augmented past leaves the current public kernel unchanged.

* **Small noise, \(0<q<L\).** Take \(a=b,\ J_0=\log(e+L/q),\ \rho=e^{J_0/2},\ c=b/J_0\). The bound (2) is \(O(Kb(1+L/J_0))\) using boundedness of \(\sqrt{e+x}\log^2(e+x)/x\) on \(x\ge1\).
* **Larger noise, \(q\ge L\).** If \(Tb\le\sqrt{KQ}\) the trivial bound suffices. Otherwise \(D=H((T/K)/\sqrt q)\le L\). Take \(a=\sqrt{Q/(K D)}\ge b\) when this is at most one. With \(c=a,\ \rho=e\) one has \(L_a=D+\frac12\log D\le 3D/2\). Thus (2) is \(O(\sqrt{KQD})\). If \(a>1\), then \(Q>K D\), and \(H(Tb/K)=D+\frac12\log(Q/K)\). This is \(O(\sqrt{(Q/K)D})\), so the full-range option below suffices.
* **Full-range option.** If \(Tb\le K\), use the deterministic cap. Else set \(a=c=1,\ \rho=e,\ \beta=8\max(\sqrt K,\sqrt Q)\) with fixed interval \([0,1]\). There is no projection or residual bias. The square-root bound for repeated plays in the high-noise proof of [BUCKET](../BUCKET.md) is \(O(\sqrt K Q/\beta)\) using \(\sum_i\sqrt{p_i}\le\sqrt K\). Together with the floor this costs \(O(K H(Tb/K)+\sqrt{KQ})\).

In the larger-noise case choose the better applicable order bound using supplied parameters. This proves (1). For zero budget one observation per label suffices. The policy uses the raw measurement in its memory even though it clips the value entering its estimated loss. Storing a historical projection could repeatedly charge the source's earlier center error.
