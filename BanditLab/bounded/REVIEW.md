# Referee note on the persistent-priority tournament

I checked the proof in `outputs/BanditLab/bounded/TOURNAMENT.md`, SHA-256 `55a1920d880ecd7d0e31425aef3f2adc277c0f6f44e9a34c28d72a2368b4ff4e`, against the model and crossover in `LOWER.md`. I find the claimed upper bound supported under independent time vectors, fixed means, private randomization and the known total variance bound. I found no defect requiring a change of policy. This is a mathematical review of the displayed proof.

## 1. Adaptive survival and conditioning

The crucial operation in (7) is to condition on **all priorities of the current epoch**, leaving earlier estimates and calibration random. The stage lists can depend on the conditioned priorities. The fresh permutation at the start of each stage still gives (2) for each present fixed label, conditionally on the stage history. In particular no label needs observations assigned in counterfactual stages that it would not enter.

Let \(\mathcal P_n\) be the sigma-field of these priorities. With \(A_n^0=\max_i\|S_i\|_P\), define \(\bar A_n\) to be the first right side of (4) with \(A^0_{n/2}\) and the unconditional \(B_{n/2}\). The preceding scores and the calibration have their original marginal moments given \(\mathcal P_n\). In the fresh term use the conditional moment calculation on the event that the label is present and probed. For the cached term the pointwise upper bounds hold regardless of presence, so there is no independence assumption between old scores and calibration. Consequently \(\mathbb E[S_i^P\mid\mathcal P_n]\le\bar A_n^P\) for each i almost surely. The unconditional induction and summation continue to hold for the enlarged bounds. The enlargement already in the manuscript is important. The conditional bound by \(A_n^0\) alone would not follow.

Given the priorities, the \(2k_j\) competitors used in (7) are a fixed subset. If i survives with \(S_i\le1\), every one of these competitors whose priority exceeds \(P_i+2\) and whose error control is at most one must survive. Their pairwise score advantage in normalized units is strictly positive because \(b_j\le w_j\) and \((1-\eta b_j)x_i-(1+\eta b_j)x_l\ge(3/4-5\eta/4)x_i\) for \(x_l\le x_i/4\). This comparison applies at **every earlier thinning stage**, using the same priorities. If \(P_i<U-2\), then at least \(k_j\) of the \(2k_j\) competitors have error controls above one, or i has such an error. Conditional Markov costs at most \(3\bar A_n^P\). The complementary event costs at most \(e^2 2k_j/(m_g+1)\) by the uniform order statistic of the transformed competitor priorities. The competitors exclude i. No score-error independence after selection is invoked.

## 2. Occupied gap bands

Fix j. Let \(p_{ng}=k_j^{-1}\mathbb E|I_j\cap[g,2g)|\), using the intersection to denote labels by gap. The exact count restrictions and (7) yield
\[
 p_{ng}\le\min(1,h_g/k_j,C h_g/m_g+C h_g\bar A_n^P/k_j).
\]
Thus \(\sum_g(p_{ng}-C_{gj})_+\le\min(1,C2^j\bar A_n^P)\). The deterministic part satisfies \(\sum_g C_{gj}\le C(1+j)\). In any congruence class modulo three, the entire preceding occupied band lies strictly below \(g/4\). Before the cumulative count reaches \(k_j\), the sum of \(h_g/k_j\) for earlier terms is at most one. The straddling band costs at most one. Afterwards, if the cumulative count so far is u, each term costs at most \(C\log((u+h_g)/u)\). These telescope to \(C\log(K/k_j)\).

For fixed g the argument \(ng/a\) doubles. Both the small-argument and large-argument sums for \(x/(1+x)^{3/2}\) are geometric. For the truncated weight, the supremum is zero once \(ng/a>t\) and is at most \(2ng/a\) before that point. The remainder in (8) follows from
\[
 \sum_n\min(1,C2^j\bar A_n^P)
 \le C2^{j/64}\sum_n\bar A_n^{128}
 \le C'2^{j/64},
\]
where the last inequality uses both the uniform bound and (6). Zero gaps contribute zero to both weights. This accounting remains valid with repeated means and duplicated labels.

## 3. Moment ledger

I checked the following factors independently.

| Term | Bound or calculation |
|---|---|
| Fresh error divided by \(e b_j\) | \(2^{-3j/16}2^{j/8}=2^{-j/16}\) times \(C\sqrt{q_n}(1+h_i)^{3/4}\) in conditional moment. The fourth power left by Young's inequality costs \(q_n^2\le\sqrt{q_n}\). |
| Calibration before \(n_0\) | \(n\min(1,\sqrt{Q/K})\le C\sqrt n\) by the definition of \(n_0\). Later the last calibration epoch is at least \(\sqrt n\), giving \(C n^{3/4}\). |
| Cached ninth-power term | \(n^{27/4-7}2^{(9/8-2)j}=n^{-1/4}2^{-7j/8}\). |
| Cached term involving F | \(n^{3/4-(7/8)(15/16)}2^{(1/8-15/64)j}=n^{-9/128}2^{-7j/64}\). Hölder uses orders \(16P\) and P for the two original factors. |
| Mark in (5) | At most \(k_j/8\) exclusions for each of the two thresholds. Retaining half leaves a replacement. Thresholds increase with j, so a retained previous mark stays controlled. Both \(b_j2^{j/P}\) and \(w_j2^{j/P}\) sum. |
| Epoch summability | Sublinear powers in (4) give uniform bounds. Then \(\bar A_n^{64}\le C(q_n^{32}+n^{-4})\), summable over dyadic n. |
| Second mark | \((S_i-1)_+^{128}\le S_i^{8192}\) gives \(\|V_i\|_{128}\le\bar A_n^{64}\), hence \(\mathbb E D_j\le C2^{j/128}\bar A_n^{64}\). |

The marked comparisons are pathwise. Selection of the analysis marks using future errors introduces no conditional sampling assertion.

## 4. Winner and probes

In (10), after substituting \(z_j<x_i/(1+\lambda_j)\), the coefficient left on \(x_i\) is
\[
 \frac{\lambda_j-(2+\lambda_j)\eta b_j}{1+\lambda_j}
           \ge 0.485\lambda_j.
\]
If the common excess term covers half the new marked gap, it pays directly. Otherwise it covers less than half the gap of each qualified survivor. All these survivors meet the priority-dependent cutoff. At least \(3k_j/8\) exist, so the indicated average pays the new gap with an absolute factor. The stage costs after splitting at priority \(4(j+1)\) are summable. The ordinary part contains \((1+j)2^{-j/32}(1+j+2^{j/64})\). The large-priority tail contains \(2^j2^{-j/32}(1+j)e^{-4(j+1)}\). Dropping membership for that tail permits integration against the identical marginal priority law at each epoch. This step does not equate the fresh draws across epochs. The value estimate in (11) follows from \(b_J\le1\) and \(b_J2^{J/128}\le1\).

For fresh-probe ceilings the normalized sum is bounded by a constant times the double sum of \(n^{-1/8}2^{-3j/4}+n^{-1}2^{-j}+n^{-1/4}2^{-j(1-1/P)}\). All terms are summable. A selected average of old positive excesses is bounded using Hölder over the fixed population before taking expectation, so no independence between the list and past errors is required. The factor two in \((B-2)_+\) is correct because the value unit halves from one epoch to the next. Equation (12) then gives convergent sums with stage weight \(2^{-j/2}\).

## 5. Scope and presentation

The batch calendar depends on K, Q and the epoch, and is deterministic. This fact supports the use of both normalized epoch masses and deterministic zero-variance padding. Rounding K up by less than a factor of two can only reduce the difference of logarithms d and does not increase the variance bound. Calibration starts cost \(O(K(1+d))\) since their number beyond the initial visit is bounded by a constant plus the positive logarithm of the ratio of \(1+\log_+(T/K)\) to \(1+\log_+(K/Q)\).

Two optional clarity changes would make the proof easier to check. The rank paragraph could use separate symbols for the unconditional and enlarged controls, and replace the reference to potential estimates with the zero contribution of absent labels. The policy could say explicitly that each slot permutation is fresh and independent of the current priorities and earlier history. The paired lower-bound note could link to this upper bound where it currently discusses the lower bound in isolation.
