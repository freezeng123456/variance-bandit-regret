# Audit of the expected-variance result and a finite-scale extension

## Working brief

**Question.** Can a history-dependent law break either bound when the variance cap holds only in expectation? What happens when the log-time scale stays finite?

**Assumptions.** Fixed conditional means, bounded rewards or losses, independent fresh randomization, known horizon and cap on the expected sum of maximum conditional coordinate variances. The adversary may respond to public history.

**Finding.** Both bounds in [the bucket policy](BUCKET.md) and [the checkpoint lower bound](BUCKET_LOWER.md) survive. An additional sharp result holds on the open regions between successive integer scales. On each region the minimax regret approaches an integer times the number of suboptimal labels in the hard reference problem. A split within each probability interval removes logarithmic slack. A separate construction transfers the finite-scale result to fixed arm counts with independent time vectors and disclosed marginal variances.

**Obstacle.** When the horizon times a fixed power of the normalized variance budget tends to a positive finite constant, the general comparison leaves two adjacent integers as bounds. For the first boundary the lower integer remains exact on an initial interval.

**Decisive test.** At that boundary one must compare the price of one extra inspection with the cost of retaining a rare incorrect record. The endpoint analysis below separates small and large critical constants at the first boundary.

## 1. Main audit

Use \(N=T/K,\ X=\log N,\ L=1+X,\ q=Q/K,\ D=\log(e+L/q)\). Losses have fixed conditional means \(\mu_i\) and \(v_t=\max_i\mathbb E_{t-1}(\ell_{ti}-\mu_i)^2\), with \(\mathbb E\sum v_t\le Q\). Fresh randomization includes the inspection mark and the ordinary arm draw. A public-history kernel drawn before either coin satisfies the requirement. The inverse-likelihood examples of the expected-cap lower bound use the ability to react to past actions and observations. Their general rate cannot be inferred for independent, exogenous time vectors. Section 4 gives a separate construction for those vectors.

### Exposure and all bucket transitions

For a fixed label, write \(s(t)\) for the most recent play in its current bucket, where defined. For any nonnegative predictable multiplier \(H_t\) supported on populated queries,
\[
 \mathbb E\sum_t H_t=\mathbb E\sum_t H_t\mathbf1_{\{I_t=i\}}/p_{ti}.
\]
The choice \(H_t=(\ell_{s(t),i}-\mu_i)^2\) on those queries is predictable. On the right, map each actual return to its source, which is injective separately in every bucket and hence jointly. The ratio bound \(p_{s(t),i}/p_{ti}\le e^2 B\) is pathwise. Dropping the restriction that a source have a future return leaves the full sum over plays, with conditional expectation at the source equal to its coordinate variance. This covers trajectories with no return in the original left side. Conditioning on a future return before using the variance cap would be unjustified.

The multiplier shift in the hinted minimization lies in \([-1,0]\). In particular, \(\beta\ge2\) suffices for the factor \(e\) because \(xR_i''(x)\ge\beta/2\). Downward exits, upward returns, or repeated crossings of \(1/K\) cause no loss of injectivity. Below \(1/T\) the zero predictor eliminates bias and the expected count is at most \(eK\). There are exactly \(\lceil X/\log B\rceil\) nonempty low intervals per label, including zero for \(T=K\). The first high visits cost at most \(\sqrt e\,B^{-j/2}/2\) each by retaining the square-root divergence. Each actual played error can contribute once as a current error and once as a previous error. The bias and repeat cost constants therefore combine to \((9+e^2B)Q/(4c)\) as claimed.

### High-variance endpoint and the change of tuning

With \(c=1\) there is no clipping bias. The derivative of the one-coordinate expression in (2) is
\[
 -d-2(1-1/r)-\beta\sqrt x(1-r^{-1/2})\le0\quad(r\ge2).
\]
On \(0<r\le2\), \((1-\sqrt r)^2\ge (1-r)^2/(1+\sqrt2)^2\ge(1-r)^2/8\). The resulting stability is at most \(2d^2/(\beta\sqrt x)\). The source now pays a factor \(\sqrt{p_{si}/p_{ti}}\le e\sqrt B\), with the restriction on future visits again removed first. Summing across labels gives
\[
 \mathbb E_{t-1}\frac{(\ell_{t,I_t}-\mu_{I_t})^2}{\sqrt{p_{t,I_t}}}
 \le v_t\sum_i\sqrt{p_{ti}}\le\sqrt K\,v_t.
\]
This verifies the high branch without substituting a deterministic cap for a conditional budget. The tuning switches at \(q=L\), where \(\beta=2\sqrt Q\ge2\sqrt K\) and \(D\le\log(e+1)\). The dominant term switches later, at order \(q=L^2\). In between, the price is of order \(KL\). Below \(q=L\), the function \(\sqrt{e+y}\log^2(e+y)/y\) is bounded on \(y\ge1\), as needed for (3). Zero budget permits deterministic identification. At \(T=K\) the hidden-arm bound and the trivial horizon bound already match in order.

### Lower construction and both sharp branches

The conditional variance on an agreeing prefix is \(b^2p/(1-p)\le p\) since \(1-p\ge b\). Multiplying by the likelihood of that prefix cancels the inverse-likelihood allocation. The action randomization may be fixed first in this lower construction because the constructed kernel uses independent random coins and only the public past. The prefix identity then averages over the original independent policy seed. For the covering argument the pull locations are nondecreasing, with ties allowed at zero. If a new interval starts before the preceding right endpoint, the portion up to that endpoint was covered by the preceding interval. If it starts later, its length is bounded directly by the maximum of the two increments. This also works for empty intervals. The pointwise failure guarantee integrates on one reference tape, with no common alternative law required for different checkpoints. The constants \(4+260+12=276\) check out.

When \(D,M=L/D\to\infty\), the lower uses \(k=D+O(\log D)\), \(H_0=O(\log L)\), \(\gamma\le1/D\). For \(K>D\), (3) contributes a leading \(K M(1+o(1))\), and \(K/(K-1)\to1\) uniformly on this branch. For \(K\le D\), \(Q\le O(DLe^{-D})\) gives \(n_0/M\le 1/M+O(D^9e^{-D})\). The unsafe-entry proof gives \(FQ/\tau^2=O(L/D^4)\). Each inspection event is selected by a current independent mark. The terminal phase costs at most \(T p_J\le n_J p_J\), even with no subsequent test. The ordinary comparison on a safe pilot is legitimate because safety, the active set and the clipped interval are measurable at run start. For each ordinary slot condition first on its designation, then on the fresh arm draw. The potential telescopes through any realized prefix. The clipped law need not have constant conditional means, because the comparison to a fixed center charges the expected clipping change on both sides. The restart's fixed costs acquire the restart probability, while its variance costs use the unconditional cap only. Normalizing the claimed remainder by \(KM\) gives \(O(1/D + D^3e^{-D})+o(1)\). Both sharp branches pass.

## 2. A sharp integer limit for small budgets

Let \(\mathcal R(K,T,Q)\) denote the minimax expected cumulative mean gap in this history-responsive model. For **any fixed integer** \(r\ge1\), if
\[
 N\to\infty,\qquad N q^{r-1}\to\infty,\qquad N q^r\to0,
 \tag{A}
\]
then, uniformly over sequences of arm counts,
\[
 \boxed{\displaystyle\frac{\mathcal R(K,T,Q)}{K-1}\longrightarrow r.}
 \tag{B}
\]
For \(r=1\) the first power is understood as one even if \(q=0\). In particular for \(q=N^{-\alpha+o(1)}\) with \(\alpha>0\) and \(1/\alpha\) nonintegral, the limit equals \(\lceil1/\alpha\rceil\). The lower and upper implications below each use only the corresponding one-sided condition. The zero-budget upper follows by playing each label once, so assume \(q>0\) in the upper proof.

### Lower via disjoint windows

Assume \(N q^{r-1}\to\infty\), truncating \(q\) above at one if needed since a smaller cap gives a lower bound. Let \(a=(N q^{r-1})^{1/r}\) and use endpoints
\[
 t_0=0,\qquad t_j=\lfloor K a^j q^{1-j}\rfloor,\quad j=1,\ldots,r.
\]
For \(r=1\) simply take \(t_1=T\). Then \(t_r=T\), and \(a\to\infty\). On the deterministic reference use rewards \((1-2\delta,0,\ldots,0)\), with \(\delta=a^{-1/(2r)}\le1/4\) eventually. Fix a label \(i>1\) and window \(j\). Use the higher mean \(b=1-\delta\) of [the checkpoint proof](BUCKET_LOWER.md), but allocate the budget uniformly over the prefix of length \(m=t_{j-1}\) on agreeing paths by taking
\[
 p_u=\min\{\delta,Q/(mP_{u-1})\}\qquad (1\le u\le m).
\]
When \(m=0\), use the deterministic alternative immediately. After disagreement or beyond \(m\) use the deterministic alternative as well. The prefix likelihood calculation bounds expected variance spend by \(Q\) under every policy.

On a reference path with fewer than \(r\) plays of \(i\) by \(m\),
\[
 P_m\ge \delta^{r-1}\min(1,Q/m),
\]
where the last factor is one for \(m=0\). Each play replaces the likelihood by \(\min(\delta P,Q/m)\), proving this by induction. If the label receives no play in the next window, agreement continues throughout the window at no further likelihood cost. Thus on the reference event \(E_{ij}\) of fewer than \(r\) prefix plays and no play in that window, worst-case risk \(W\) satisfies
\[
 W\ge \delta^r (t_j-t_{j-1})\min(1,Q/m)\Pr_0(E_{ij}).
\]
The middle product of length and minimum is at least \(K a/3\) for large \(a\), since the unrounded ratio is \(a/q\) and \(Q=Kq\). If \(W\le rK\), every such event has probability at most \(3r/\sqrt a\). Fewer than \(r\) plays by \(T\) imply one empty window. Summing over the fixed number of windows and then over labels gives
\[
 W\ge (1-2\delta)(K-1)r(1-3r^2/\sqrt a).
\]
The remaining case \(W>rK\) already satisfies the desired lower bound.

### Upper for many labels by splitting each interval

Assume only \(x=qN^{1/r}\to0\). Use this branch when \(K>\min(N,x^{-1/2})\), so \(K\to\infty\). Define
\[
 A=\min(\sqrt K,N^{1/4},x^{-r/4}),\quad B=(A^2 N)^{1/r},\quad
 c=L^{-2},\quad h=\sqrt{qB},\quad\beta=2\sqrt K A^{-1/4}.
\]
Here \(A\to\infty\), \(qB=xA^{2/r}\le\sqrt x\to0\), \(\beta\ge2\). Use the regularizer and estimator of [the bucket policy](BUCKET.md), assigning intervals by the unhinted probabilities. Change only the cutoffs and predictors.

* Below \(1/(AT)\) use zero and discard the observation.
* Partition \([1/(AT),A/K)\) into exactly \(r\) main intervals of ratio \(B\). Split each into two halves of equal log width, each of ratio \(\sqrt B\). On its first play in a main interval a label uses zero. At a query into an already populated half it uses that half's most recent raw loss. If just the other half is populated, use \(m=(\ell_{si}-h)_+\) from that other half's most recent play. Always store the raw loss in its own half.
* Above or at \(A/K\), use intervals of ratio \(\sqrt B\) and the original same-interval predictor, with zero on first use.

The comparator exposure proof applies separately to ordinary repeats and to queries into an empty half with its sibling populated. Among actual plays the latter can happen only once per main interval per label. Its source map is injective in this category, and the ratio is at most \(e^2B\). When \(\ell_{si}<h\) the shifted predictor has zero bias. Otherwise its bias satisfies
\[
 \mathbb E_{t-1}(m-\ell_{ti}-c)_+
 \le\frac{(\ell_{si}-\mu_i)^2+v_t}{4(c+h)}.
\]
The total expected comparator bias is bounded by
\[
 \frac{Q(1+e^2\sqrt B)}{4c}
 +\frac{Q(1+e^2 B)}{4(c+h)}=o(K),
\]
since \(q\sqrt B/c=(qB)L^2/\sqrt B\to0\) and \(qB/h=h\to0\).

A shifted play costs at most \(h\) extra stability relative to using its source raw loss. Indeed the shift raises the clipped residual \(d\) by at most \(h\), and the scalar upper bound \(f(d)=d-2c\log(1+d/(2c))\) has derivative at most one on \(d\ge-c\). Applying \(f(d)\le d^2/(2c)\) to the unshifted residual, each played square error enters once at its current slot and at most once in each of the two source categories. Repeats and shifted plays together therefore cost at most \(3Q/c+hrK=o(K)\).

The first main visits cost at most \(rK\). The first high visits cost at most
\[
 \frac{K\sqrt e}{2 A^{1/4}(1-B^{-1/4})}=o(K)
\]
by the square-root stability bound. The cutoff contributes at most \(eK/A\) in expectation. Smooth the comparator with mass \(1/(AT)\) per label, at total regret cost at most \(K/A\). Its regularizer is at most \(4KA^{-1/4}+2cK\log(AN)=o(K)\). This proves \(rK+o(K)=(r+o(1))(K-1)\) on this branch.

### Upper for the remaining labels by a finite number of inspections

Now \(K\le\min(N,x^{-1/2})\). Thus \(T\le N^2\), \(Q N^{1/r}=Kx\le\sqrt x\). Set
\[
 \tau=(Kx)^{1/4}+N^{-1/(10r)},\qquad n_j=N^{j/r}\quad(1\le j\le r).
\]
Take a deterministic pilot, one visit per arm. Then perform \(r-1\) inspection epochs, each inspecting every label in sequence with fresh mark probability \(1/n_j\) per slot until that inspection. The phase after the last inspection lasts to the horizon. Use the safe-set definition, conflict threshold, restart and clipping interval of [the sharp bucket proof](BUCKET.md), stopping every instruction at \(T\). Visits in the pilot and inspections cost at most \(r(K-1)\) pathwise. The expected sum of squared diagnostic errors is at most \(Q\), so restart probability is at most \(4Q/\tau^2\).

Let \(p_j\) be the probability of unsafe entry into phase \(j\), with phase \(r\) terminal. Then \(p_1\le Q/(4\tau^2)\) from the pilot, and \(p_{j+1}\le\mathbb E V_j/(n_j\tau^2)\) from predictable marking in each inspection epoch. The expected unsafe ordinary cost is at most
\[
 K\sum_{j=1}^r n_jp_j\le \frac{5K N^{1/r}Q}{4\tau^2}=o(K),
\]
since the terminal length is bounded by \(T=Kn_r\). This includes \(r=1\).

For either ordinary run on \(k\) labels use the original unmodified bucket policy with nominal horizon \(T\), \(B_0=N^{1/(2r)},\ c=L^{-2},\ \beta=2\sqrt k\). With a single label just play it. Its expected cost on a start-measurable event of probability \(p\), against a fixed label in normalized losses, is bounded by
\[
 O_r\!\left(Kp+ B_0 L^2\, \mathbb E\sum_{t\text{ in run}}\mathbf1_{\rm event}\max_i\mathbb E_{t-1}(Y_{ti}-a_i)^2\right)
 \tag{C}
\]
for normalized observations \(Y\) and fixed run-start centers \(a_i\). Here take conditional moments just after designation of the ordinary slot. To see this, repeat the proof of (3), replacing the bias numerator by \(2[(m_i-a_i)^2+\mathbb E_{t-1}(Y_{ti}-a_i)^2]\). This needs no mean stationarity of the normalized observations. The number of low intervals is at most \(\lceil 4r\rceil\) since \(T\le N^2\), and the other fixed costs are \(O_r(K)\). All comparator and source restrictions are removed within the designated run, conditional only on its start information. Taking total expectations gives (C).

On a safe pilot, project into the interval of width \(10\tau\) and use the transformed true means as centers. Projection reduces squared errors and changes either expected loss by at most \(v_t/\tau\). Undoing the scaling in (C) costs \(O_r(K\tau+B_0L^2Q/\tau+Q/\tau)\). The raw restart costs \(O_r(KQ/\tau^2+B_0L^2Q)\). Both are \(o(K)\), since \(Q\le\sqrt x\,N^{-1/r}\) and \(\tau\ge N^{-1/(10r)}\). This completes (B) without a conditional cap after any rare start.

## 3. Partial resolution at the first boundary

At \(N q^r\to\lambda\in(0,\infty)\), the one-sided implications of Section 2 give lower coefficient \(r\) and upper coefficient \(r+1\). The lower construction with \(r+1\) windows already proves a coefficient strictly above \(r\) for all sufficiently large fixed \(\lambda\). Indeed \(a\to\lambda^{1/(r+1)}\), and its explicit lower bound, divided by \(K-1\), tends to \(r+1\) as this limiting \(a\) increases. For example at \(r=1\) and \(\lambda\ge10^8\) the two-window argument gives a limiting lower bound at least \(2(1-2/10)(1-12/100)>1.4\).

In the opposite direction, for \(N\to\infty\) and \(\limsup TQ\le1/1024\),
\[
 \frac{\mathcal R(K,T,Q)}{K-1}\longrightarrow1.
 \tag{D}
\]
For fixed \(K\) this includes a positive interval \(0<\lambda\le1/(1024K^2)\) at the first boundary \(Nq=TQ/K^2\). The constant is only sufficient. The lower bound is the one-window construction.

Use rewards, fix a best label \(*\), and write \(\Delta_i=\mu_*-\mu_i\). One deterministic pilot in label order has cost \(K-1-S\), with slack
\[
 S=\sum_{i\ne *}(1-\Delta_i)=(K-1)(1-\mu_*)+\sum_{i\ne *}\mu_i.
\]
For pilot observations \(a_i\), retain \(U=\{i:a_i\ge\max_j a_j-1/4\}\). The pilot's expected sum of squared errors is at most \(Q\). We claim
\[
 \Pr(*\notin U)\le512QS.\tag{E}
\]
If \(S\ge1/8\), exclusion requires some error of magnitude at least \(1/8\), of probability at most \(64Q\). If \(S<1/8\), the true best mean is above \(7/8\) and every other mean is below \(1/8\). Exclusion then requires \(a_*<3/4\) and some other \(a_i>1/4\), hence at least two errors of magnitude above \(1/8\). Stop after the first pilot error of magnitude at least \(1/8\), an event of probability at most \(64Q\). At least one of the two required threshold events must still occur strictly later. By conditional Markov and the union bound, the chance of any such later event is at most
\[
 4(1-\mu_*+\sum_{i\ne *}\mu_i)\le4S.
\]
The order is deterministic, so each later coordinate has its original conditional mean given the stopping history by the tower property. This proves (E) even for history-dependent spending.

On retained labels use the two-visit inspection policy of Section 2, counting their original pilot values as the first observations. Explicitly, inspect only the retained labels once more, in sequence at mark probability \(T^{-1/2}\). Apply the same conflict test, near-best filter, clipped ordinary run and restart within \(U\), with reward signs reversed for the loss implementation. Use \(\tau=T^{-1/20}\) and ordinary parameters \(B_0=T^{1/4},\ c=(\log(eT))^{-2},\ \beta=2\sqrt k\). If \(U\) is a singleton, play that label directly.

On the pilot-measurable event \(*\in U\), the extra cost apart from the inspection itself is \(o(K)\) in unconditional expectation. For clarity the unsafe pilot and unchecked terminal charges sum to at most \(O(K\sqrt T Q/\tau^2)\). The restart probability is at most \(4Q/\tau^2\). The fixed costs and normalized-noise terms from (C) sum to
\[
 O\!\left(K(\tau+Q/\tau^2)+T^{1/4}\log^2(eT)Q/\tau+Q/\tau\right)=o(K).
\]
This argument uses the unconditional error sum of the entire pilot even though the retained set is random. On the exclusion event charge at most \(T\) for all remaining play.

When every pilot error is at most \(1/24\), each retained label has gap at most \(1/3\). Thus the second inspections cost at most \(\sum_{i\in U,\ i\ne *}\Delta_i\le S/2\). On the complementary event bound their expected cost by \(576 KQ=o(K)\). Combining the charges gives
\[
 \mathbb E R_T\le K-1-S+S/2+512TQ S+o(K)\le K-1+o(K).
\]
This proves (D). The full boundary function, including how its small-constant range depends on growing \(K\), remains open. These mathematical comparisons make no empirical performance claim.

## 4. Transfer to all moment caps and to independent time vectors

The window argument extends to the [moment model](MOMENTS.md). For \(1\le p\le\infty\), assume \(\|\sum_t v_t\|_p\le Q\). Set
\[
 \theta=1-1/p,\qquad f_0=0,\qquad f_j=1+(1+\theta)f_{j-1}.
\]
For fixed integer \(r\ge1\) and fixed \(K\ge2\), the sharp coefficient in (B) holds whenever
\[
 N\to\infty,\qquad N q^{f_{r-1}}\to\infty,\qquad N q^{f_r}\to0.\tag{F}
\]
The moment order may depend on the horizon. The lower implication holds for arbitrary \(K\). For \(p=\infty\), \(f_j=2^j-1\), and **independent time vectors even with all actual marginal variances revealed in advance** suffice for the lower bound. Thus this sharp result applies to the [original bounded problem](../BanditLab/bounded/LOWER.md). For \(p=1\), \(f_j=j\), and Section 2 already supplies the upper implication for arbitrary \(K\).

### Lower via the first missed cumulative count

Use the lower condition only and replace \(Q\) by \(\min(Q,K)\) throughout this lower argument, so \(q=Q/K\le1\). Put
\[
 a=(Nq^{f_{r-1}})^{1/(1+f_{r-1})},\quad U=a/q,\quad
 t_j=\lfloor K a U^{f_{j-1}}\rfloor\quad(1\le j\le r).
\]
Then \(a\to\infty\), \(t_0=0\) by convention, \(t_r=T\), and every length \(t_j-t_{j-1}\ge K a U^{f_{j-1}}/3\) eventually. For zero budget only the one-window lower is needed. Write \(\delta=a^{-1/(2r)}\) and use the deterministic reference and alternative means from Section 2. In window \(j\), let
\[
 w_j=Q/(r t_j)\ge U^{-1-f_{j-1}}/r.
\]
On agreement give the raised label zero reward with probability \(\min(\delta,w_j P_{u-1}^{-1/p})\), otherwise compensate to maintain its mean. After disagreement use deterministic alternative means. For finite \(p\), the agreement identity gives \(\mathbb E v_u^p\le w_j^p\). Thus \(\|\sum v_u\|_p\le\sum_j(t_j-t_{j-1})w_j\le Q\) by Minkowski. For \(p=\infty\) the same cap holds pointwise, and a stronger independent construction follows below.

For each fixed changed label define \(j\) as the first index with \(N_i(t_j)<j\), if one exists. On this event there were exactly \(j-1\) plays before window \(j\), none in it, and the \(h\)th play occurred by \(t_h\) for \(h<j\). Write \(P^{(h)}\) for the matching likelihood just after that play. Since \(w_j\) is nonincreasing, induction gives
\[
 P^{(h)}\ge\min\{\delta P^{(h-1)},w_h (P^{(h-1)})^\theta\}
 \ge\delta^h U^{-f_h}.
\]
Indeed \(1+f_{h-1}+\theta f_{h-1}=f_h\), and \(\delta\le 1/r\) eventually. The likelihood through the missed window is at least \(\delta^{j-1}U^{-f_{j-1}}\). Its product with the window length and the alternative gap is at least \(K\sqrt a/3\). If worst risk is at most \(rK\), the probability of each possible first miss on the reference is at most \(3r/\sqrt a\). No miss implies at least \(r\) pulls. This gives the lower coefficient exactly as in Section 2, uniformly over \(K,p\).

### Independent construction with known variances

At \(p=\infty\) take the same windows but use \(w_j\) as the common actual variance for every coordinate in window \(j\). In the independent construction one may replace \(w_j\) by \(Q/(r K a U^{f_{j-1}})\), avoiding rounding. Its total remains at most \(Q\) and the required lower bound on \(w_j\) holds with equality. In particular \(w_j\le1/(ra)\le\delta^2\). All coordinates and time vectors are independent. Use mean \(g=1-2\delta\) on label one and \(d=\delta\) elsewhere, each perturbed by independent symmetric signs of magnitude \(\sqrt{w_j}\).

In alternative \(i>1\), change only coordinate \(i\) to mean \(b=1-\delta\). With probability \(z_j\), copy its entire low law, otherwise give the constant \((b-z_jd)/(1-z_j)\), where
\[
 w_j=z_j(b-d)^2/(1-z_j)^2.
\]
The unique solution in \((0,1)\) satisfies \(z_j\le4w_j\le\delta\) eventually, hence the constant is at most one and \(z_j\ge w_j\). The variance is \(z_jw_j+z_j(b-d)^2/(1-z_j)=w_j\). Every alternative has precisely the same marginal variance profile as the reference. Coupling with the reference on all low-law copies gives the same likelihood lower bound with \(\theta=1\). The reference gap is now \(1-3\delta\to1\). This supplies the claimed independent lower bound even with the announced profile. The zero-budget one-window case uses deterministic means.

### Fixed-arm upper for any supplied moment order

Use only \(N q^{f_r}\to0\) and fixed \(K\). Thus \(x=Q T^{1/f_r}\to0\), uniformly since \(r\le f_r\le 2^r-1\). Use the deterministic pilot and the next \(r-1\) inspection epochs of Section 2 with
\[
 n_j=T^{f_j/f_r},\qquad \tau=x^{1/4}+T^{-1/(10f_r)}.
\]
Let \(s_j\) denote unsafe-entry probability and \(y_j=n_js_j\). As before \(y_1\le x/(4\tau^2)\). Hölder applied to the variance spend on unsafe entry gives
\[
 s_{j+1}\le\frac{s_j^\theta Q}{n_j\tau^2},\qquad
 y_{j+1}\le\frac{x}{\tau^2}y_j^\theta,
\]
where \(s_j^0=1\) suffices at \(p=1\). Since \(x/\tau^2\to0\), each \(y_j\to0\) uniformly, including \(n_r=T\). The total expected unsafe ordinary charge is \(o(K)\). For the safe and restart runs take \(B_0=T^{1/(2f_r)}\), \(c=\log^{-2}(eT)\) in (C). The number of low intervals is at most \(2(2^r-1)+1\) and \(Q B_0\log^2(eT)/\tau\to0\). Also \(Q/\tau^2\to0\), so the same clipping and restart proof gives \(o(K)\) total ordinary cost. This proves (F).

For example with fixed \(K\), \(q=N^{-2/5}\) gives coefficient two for independent time vectors and coefficient three for a history-responsive law constrained only in expectation. This separates the models even where both regret orders stay bounded.
