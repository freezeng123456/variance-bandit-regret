# Independent audit of the bounded-reward theorem

I checked the tournament, the three lower-bound experiments and the comparison to Zhang’s preprint for all \(K\ge2\), \(T\ge1\), \(Q\ge0\). The proposed order survives the checks. The most delicate step is the survival estimate. It needs uniform moment control conditional on the priority vector of the current epoch. Merely bounding the unconditional probability that any one label is inaccurate would leave a factor depending on K.

## Scope and conventions

[Zhang, §2, pp. 3–4](https://arxiv.org/pdf/2610.26116#page=3) fixes the reward laws before interaction, assumes independence across rounds, and defines the relevant budget by the sum of per-round maximum variances. [Theorem 4.1, Eqs. (13) and (15), p. 7](https://arxiv.org/pdf/2610.26116#page=7) gives a constant lower bound multiplier and a logarithmic upper bound multiplier on \(\min(T,K+\sqrt{KQ})\) at zero mean variation. The tournament and lower bound address precisely that stationary-mean case. For fixed K and positive fixed Q the extra term grows as \(K\log\log(T/K)\), ruling out a universal constant multiplier on the earlier benchmark. This resolves neither the full positive-drift rate nor the setting where an adversary can see the probe assignments before choosing the laws.

Cap Q at \(T/4\). At \(Q=0\) each arm is deterministic and the first visits give the sharp order. For \(T<K\), use the first-visit lower bound and horizon upper bound. Otherwise rounding K up to a power of two increases K by less than a factor two, weakly decreases d, and duplicates can be sampled at disjoint times. If the rounded K exceeds T, the original K exceeds \(T/2\), so the trivial bound also works. Fix r and the slot multiplier once and for all, for instance \(r=100P+1\) and \(C_{\rm slot}=8r\), to make the implied constants universal.

## Slot randomization and moments

Fix designations before independently permuting each batch of L slots, including filler. Keep the entire batch plan unchanged until the batch ends. With \(h=(r+1)/2\), the probability that h specified groups fail is at most
\[
 (m^2 t^2)^{-h}m^h q^h/(L)_h,
 \qquad (L)_h=L(L-1)\cdots(L-h+1).
\]
Conditional on positions, random group averages use independent times. In the expansion of the product of their Chebyshev bounds, each term sees h distinct uniform slots. The sum of distinct-slot products is at most \(q^h\). All batches have \(L\ge 2h\). A union over the choices of groups and integration of the tail give the norms through \(16P\), since \(2h>16P\). For analysis, append deterministic reward vectors of the true means beyond T. This preserves every observed prefix law. Only calibrations begun by T count toward the calibration cost.

The most recent calibration, performed at epoch m, has error in epoch-n units at most \(C n\min(1,\sqrt{Q/K})/\sqrt m\) in \(L^{16P}\). For \(n\ge n_0\), \(m\ge\sqrt n\). For earlier dyadic n the minimum is at most \(C n^{-1/2}\). This proves (3). The scale \(n_0\) has \(\log n_0\asymp1+\log_+(K/Q)\). Stage zero alone in previous epochs consumes at least \(C_{\rm slot} K(n-1)\) slots, so at most \(O(1+d)\) calibrations can begin.

The fresh-estimate factor after dividing by \(b_j e\) is \(2^{-3j/16+j/8}=2^{-j/16}\). Young's inequality applied to the \(x_i^{3/4}\) term costs a fourth power, covered by the \(4P\)-norm. The cached ninth power gives exponents \(27/4-7=-1/4\) in n and \(9/8-2=-7/8\) in base-two stage factors. For the old scalar error event, Hölder uses
\[
 \tfrac1{16P}+\tfrac{15}{16P}=\tfrac1P,\qquad
 \tfrac34-\tfrac{15}{16}\tfrac78=-\tfrac9{128},\qquad
 \tfrac18-\tfrac{15}{16}\tfrac14=-\tfrac7{64}.
\]
No independence between old estimates is required. At epoch one the initial scores are zero, so \(h_i=0\), the cache test cannot fire and the scalar deviation in current units is at most one.

The first analysis mark can use future errors. At least \(k_j/4\) survivors satisfy both thresholds in the proof of (5). The thresholds increase with j, so every retained replacement mark still satisfies the later thresholds. The original maximizer is covered by its own error term. The products in (5) are uniformly bounded, and the stage sums converge since \(1/P<1/16\). With \(B_n\le C(1+A_n)\), the powers \(3/4,15/16<1\) give a finite uniform invariant bound by induction. Substitution yields \(A_n\le C(\sqrt{q_n}+n^{-1/16})\), enough for \(\sum A_n^{64}<\infty\) by dyadic summation and \(\sum q_n\le1\).

## Priority conditioning, rank and the winner

It helps to give the enlarged control a distinct name \(\bar A_n\). Use the right side of (4) with original previous unconditional controls. It bounds \(\|S_i\|_P\) conditional on the current epoch’s priorities, uniformly for each label. Old data and calibration are independent of those draws. At any reached stage the fresh slot bound holds given that stage's history. Multiply by the presence and fresh-probe indicators before taking expectations. This avoids any assertion about the law conditional on eventual survival. The same summability holds for \(\bar A_n\).

For a label of gap at least g and a competitor of gap at most \(g/4\), the normalized score advantage for the better label with priority advantage above two, on both error controls, exceeds
\[
 x_i(3/4-5\eta/4)+2(w_j-b_j)>0.
\]
If i survives, these competitors must survive with it. Among the top \(2k_j\) better priorities, at least \(k_j\) errors must exceed one, unless i's own error exceeds one or its priority is sufficiently high. Conditional Markov costs \(3\bar A_n^P\). Exponential priorities transform to uniform order statistics, giving the stated remaining term in (7). Refreshing priorities at each thinning step would invalidate this argument.

The modulo-three partition ensures each earlier band contributes all its labels to the later near-optimal count. Before the running count reaches \(k_j\), use the count over \(k_j\), allowing one straddling band. Afterward the logarithms of successive count ratios telescope. For (8) the excess over this deterministic contribution is bounded in aggregate by
\[
 \min(1,C2^j\bar A_n^P)\le C2^{j/64}\bar A_n^{128}.
\]
Uniform boundedness and the 64th-power sum suffice. This is an estimate of positive parts of **expected** fractions after subtracting the deterministic terms.

In (10) at least \(3k_j/8\) survivors qualify, including when \(k_j=2\). In the growth case the coefficient left on each qualified gap is at least \((\lambda_j-\eta b_j(2+\lambda_j))/(1+\lambda_j)>\lambda_j/3\). The common error either pays half the new marked gap or is absorbed into every qualified survivor's gap. The error series converges since \(3/32>1/128\). The low-priority series converges since \(1/32>1/64\). The high-priority series uses only the marginal exponential law after removing survival, so fresh draws across epochs are valid. At stage J, \(b_J2^{J/128}\le1\) supplies the final scalar estimate in (11).

## Cost and lower-bound checks

For all fresh probes in a stage, the expected ceiling contribution, divided by \(Ka\), is bounded by a constant times
\[
 2^{-3j/4}n^{-1/8}+2^{-j}n^{-1}
        +2^{-j(1-1/P)}n^{-1/4}.
\]
All three sums converge. In (12), \(h_i\ge .99x_i-4-(B-2)_+-2W_i\), so large gaps with \(h_i<x_i/4\) are covered by the excesses. Selection of the old error term costs \(2^{j/128}\) by Hölder. All non-ceiling costs carry \(2^{-j/2}\). The previous winner and scalar excess each gain a factor two on doubling n, covered by (11). The aggregate charge is \(O(Ka+K(1+d))\).

In LOWER, \(bZ\le W/2\), \(W\ge Q_*/16\) and \(w_t\le3/128\) keep every support inside the unit interval. The three-point law has centered-at-one-half second moment \(w_t(1+s^2)\), mean shift \(s\sqrt{w_t}\), and variance \(w_t\). Its KL in the stated direction is at most \(s^2\). In the repeated-test alternative, total variance equals \(p_tw_t+p_t/[4(1-p_t)]=w_t\), and the likelihood ratio on the low support is exactly \(1/p_t\). Thus even announcing the whole variance profile does not distinguish the models.

The skip-event kernel stops before the changed arm produces a new observation. Its binary KL is controlled by prior inferior-arm visits, with factor \(12K/(K-1)\le24\). The future weights sum to \(1/3\), giving coefficient \(2+24/3=10\) in the block sum. The additive constant in \(J\le C(1+R/K)\) is paid by first visits. Rounding the endpoints changes d by only a bounded amount after division by \(\log4\). No independence between skip events or conditioning on the past number of pulls is needed.
