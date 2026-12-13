# Critical spatial pass at p = 1

The proposed charge works with tight list sizes. Two details matter. Duplicate each tournament candidate at most once to reach a power of two. Filling to the full spatial capacity with copies of a prior reference can create a cost outside the chart bound. Use fresh uniform fillers from the **whole stage-entry list**, including resolved positions. Filling uniformly from the unresolved subset alone requires a separate count argument. Ignore all filler measurements for the stage.

## Parameters and claim

Use the [probe estimator](INTERFACE.md) and the fit, elimination rule and running best charges of [§2](SPATIAL.md). Let \(m=\nu\) denote dimension, \(M_j=2^{jm},\ \alpha_j=B/M_j\), through the last depth J with \(\alpha_J\ge g\), and \(M=B/g\). Use nested active subsets. With \(L_j\ge1\) occupied active ambient cells at level entry put \(f_j=L_j/M_j\). Take deterministic \(r,S\ge1\) within a pass and set
\[
 n_j=\lceil r f_j^{-1/2}\rceil,\qquad W_j=c S L_j n_j,\qquad C=SBr^2 .
\]
The fixed constant c covers all pivots, duplication and rounding. Since \(f_j\lesssim1\), \(W_jn_j\alpha_j\asymp C\). For the tournament with \(k_h=k_0 2^{-h}\) labels including the final singleton take
\[
 n_{jh}=\lceil n_j 2^{3h/4}\rceil,\quad W_{jh}=W_j2^{-h/4},\quad
 u_h=\alpha_j2^{-h/4}.
\]
These satisfy \(W_{jh}\ge k_h n_{jh}\) and \(W_{jh}n_{jh}u_h\gtrsim C\). The pass has conditional expected duration \(O(SrM)\) because \(L_jn_j\lesssim rM_j\). Its unconditional probe cost, including uniform fillers for \(S=1\) or excluding separately charged finite-policy fillers for general S, is
\[
 O\left(Br+\sqrt{M Q_{\rm pass}/S}+ rM Q_{\rm pass}/C\right).
\]
It is \(O(Br)\) if \(Q/C\lesssim g\). The mask charges satisfy \(\mathbb E(G+Z_i)\lesssim Q_{\rm pass}/C\) for every fixed i. All costs may be set to zero for passes never entered. Append deterministic means after T when completing a started pass for analysis. No conditional upper bound Q on entry is needed.

## Localized chart sum

In a realized pass, count only the initial pivot and candidate lists at each level. They have bounded multiplicity per cell even when fitted minima were selected adaptively. Let \(A_k\) be the sum of gaps in these lists at level k restricted to gaps at most \(C_0\alpha_k\), for any fixed \(C_0\). Then
\[
 \sum_{k\ge j}A_k\lesssim B f_j.                                      \tag{1}
\]
Choose the finite atlas in [(9)–(10)](../../BanditLab/noisy_upper.md) as compact graph charts with margins and uniformly Lipschitz maps in both directions. Each active ambient j-cell meets only a bounded number of chart j-cubes in each chart. Every later witness is in one of those cubes by nesting. Use consistent half-open assignments, taking closures for polynomial estimates. Thus all witness cubes and their marked descendants from levels \(k\ge j\) lie in a region of volume \(O(f_j)\), and at level k there are \(O(f_j M_k)\) witness cubes. This also proves \(f_k\lesssim f_j\) uniformly for all \(k\ge j\), avoiding accumulation of per-generation constants.

For each chart k-cube let u be its largest good witness gap. A chart cube meets only boundedly many ambient k-cells, so it suffices to count u once up to constants. Let E be its polynomial approximation error as in (10). The sum from \(u\le4E\) at k is at most \(O(B\sqrt{f_j/M_k})\) by Cauchy–Schwarz and (10). This sums to \(O(B f_j)\) since \(f_j\ge1/M_j\). For \(u>4E\), spread u over a fixed-depth descendant on which the absolute gap function lies between a quarter of the cube supremum and that supremum. This uses the polynomial gradient bound on the cube. The total density is \(O(B)\) pointwise as in (9). Indeed the first bounded number of levels cost \(O(B)\) each, and every later charging cube at that point lies inside the first marked descendant. Its witness gap is comparable to the absolute gap d at the point, so the remaining densities are \(O(d M_k)\) up to \(M_k\lesssim B/d\), a geometric sum. Integration over the localized region gives (1).

Group j by dyadic bands of \(f_j\), starting each band's estimate at its first occurrence, even if levels in the band are nonconsecutive. For \(t/2<f_j\le t\) the weighted sum in that band is \(O(Br\sqrt t)\) by (1). Summing gives \(\sum_j n_j A_j\lesssim Br\) pathwise. The terminal level is included.

## Halving with random list sizes

Let \(D_h\) be the average true gap at one tournament stage and \(e_h\) the average absolute score error there. Pairing retained and rejected labels gives \(D_{h+1}\le D_h+e_h\). The best-label loss is at most its own error plus \(2e_h\). Conditional on stage entry each position receives \(O(n_{jh})\) expected probes. For \(S=1\) it also receives \(O(W_{jh}/k_h)=O(n_{jh})\) expected uniform fillers. Therefore the expected cost is bounded by the expectation of a constant times
\[
 L_j n_j D_0 + \sum_h L_j n_j 2^{-h/4} e_h .
\]
Here we used the tower property before the deterministic geometric summation. The first term reduces to the initial candidate gap sum times \(O(n_j)\). The pivot list gives the same bound for its own initial gaps. For the second term, conditional on stage entry the estimator and Jensen give
\[
 \mathbb E[e_h^2\mid\mathrm{entry}]\le
 \frac{\mathbb E[\sum_{t\in jh} v_t\mid\mathrm{entry}]}{W_{jh}n_{jh}} .
\]
The squared weight divided by \(W_{jh}n_{jh}\) is \(O(L_j 2^{-h}/S)\). Taking expectations and Cauchy–Schwarz across stages and levels gives total \(O(\sqrt{M Q_{\rm pass}/S})\). Conditioning on the *eventual* survivor list would invalidate the estimate.

## Bad initial gaps

Let \(Z_{j,U}\) be the fit excess in cell U, a constant times the sum over its pivots of \((|\mathrm{error}|-\alpha_j)_+\). For absent cells use zero. Writing \(Q_j\) for the expected variance spent on level j, the estimator gives
\[
 \mathbb E\sum_U Z_{j,U}^2
 \lesssim M_j\alpha_j Q_j/C = B Q_j/C.
\]
This follows by conditioning before the fit, using the bounded pivot count and \((W_j n_j)^{-1}\lesssim\alpha_j/C\). For any fixed cell and the true best entrant's cell the corresponding first moment is \(O(Q_j/C)\) by dividing the squared errors by \(\alpha_j\). The analogous tournament excesses at thresholds \(u_h\) sum in expectation to \(O(Q_j/C)\) by the product bound above. The elimination proof thus gives a shared cumulative charge \(G\) with \(\mathbb EG\lesssim Q_{\rm pass}/C\), and the asserted mask bounds.

Take \(C_0\) large enough to include the root oscillation and twice the deterministic parent allowance expressed at the child scale. Every remaining bad initial gap at level j is at most a constant times \(G+Z_{j-1,\mathrm{parent}}\). The shared part costs \(O(rM\mathbb E G)\). Each parent has boundedly many children and initial positions per child. Pathwise,
\[
 n_j\sum_{\text{initial positions}} Z_{j-1,\mathrm{parent}}
 \lesssim r\sqrt{M_j\sum_U Z_{j-1,U}^2}.
\]
Taking expectations and summing gives \(O(\sqrt{M Q_{\rm pass}/S})\). This step accommodates selection of a very small surviving subset correlated with large parent errors.

## Parameter checks

For a first pass take \(S=1\), \(r=\max(1,\sqrt{M Q}/B)\). With \(g=\max(b,e_*)\le B\) this costs \(O(B+\sqrt{M Q})\), and committing to its reference costs \(O(Tg)\). For finite-mask initialization with \(g=b\), the same choice gives \(C\asymp W_0 n_0 b\) when \(1\le n_0\lesssim1+\sqrt{KQ}/B\), with duration \(O(W_0)\). For later rebuilds take \(r=n_0,\ S=W_k/(K n_0)\), so \(C=W_k n_0 b\) and each rebuild costs \(O(B n_0)\) apart from finite-policy fillers. At zero noise, one pass and an exact scan of survivors costs \(O(B)\). These are spatial pass checks only. They do not establish the independent finite-policy regret calculation.
