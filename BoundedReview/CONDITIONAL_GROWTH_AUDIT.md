# Independent audit of the predictable-law tournament

**Working brief.** Can an environment that sees previous play concentrate noise on a favorable set of ranks and break the rate for growing K? I found no failure under the hard pathwise cap, fixed conditional means, and fresh independent slot randomization in [the proof](CONDITIONAL_GROWTH.md). The strongest check is that the first bad block pays the conditional expected budget while the others pay the deterministic truncation level. A second check is that the surviving better labels are specified by the ranks alone. Both preserve the indicator of low spending. Neither justifies conditioning on the realized budget. I also derived a simpler version with no quotas or ceiling charges, valid for unbounded observations given a bound on the diameter of the means. Its uniform constants are still large. The next decisive check would be to remove the hard cap without silently assuming a bound on future variance conditional on a rare history.

## Attempts to break the original proof

All equation numbers in this section refer to [conditional_growth.md](CONDITIONAL_GROWTH.md). The filtration must include the learner's past private reveals. The environment may adapt to past assignments, but measuring the variance after seeing the current probe coin changes the experiment. A pathwise bound on the sum of the pre-action maximum coordinate variances suffices, even if it holds only almost surely.

* **Calibration.** For one label the remaining conditional probe probability before a slot is a bounded martingale until the final slot. If R slots remain and the label is still unassigned, the expected next value is \((1-1/R)/(R-1)=1/R\) for \(R>1\). Its terminal value is the indicator of an assignment in the last slot. Therefore weighting the predictable variances by these probabilities has conditional expectation at most \(Q/N\), even if all late variance is spent only while the label remains available. The median uses conditional failure bounds in chronological order and \(16P<r+1\). The previous calibration epoch is at least \(\sqrt n\) once \(n\ge n_0\). Before that, \(n<n_0\le2\max(4,K/Q)\), giving the extra factor in (2). The calculation would fail with only a bound on expected total variance.
* **Proposals.** The probability sum is at most \((32P/c)(2+3)=5/8\). In particular \((1+\log n+j)/n\le1+j\) and \((1+j)2^{-7j/8}\le3\). A block's mean count is at least twice the quota, so the lower tail at half the mean gives the claimed exponent. The maximum normalized shortfall error is \(n2^{j/8}\). Before absorbing logs the full-count coefficient is at most \(C2^{3j/16}\sqrt{n/m_i}\sqrt{1+(1+\log n+j)/m_i}\), as required in (4).
* **Indicator in (3).** Fix a subset of \(h=(r+1)/2\) bad blocks and a positive threshold t. Use the ordinary centered sum on the earliest block and predictable truncation on the others, omitting the crossing slot. Orthogonality and iteration yield an upper bound of
  \[
     t^{-2} E[q_n\mid\mathcal H]\min(1,u/t^2)^{h-1}
  \]
  for their intersection with the full-count and low-spending events. The stopped sums need only agree there. Integrating on the two sides of \(\sqrt u\) costs the common factor \(u^{s/2-1}\) and converges exactly for \(2<s<2h\). No independence of blocks or conditioning on the indicator is needed.
* **Recursion.** After the first Young inequality the nonlinear terms require at most order \(8P\) for Z. The mixed term uses \(u^{-7\alpha}Z^{8P}\) and \(\epsilon' u^\alpha U_i^P\). The net spending exponents are \(P/2-1\) and \(4P-1-7\alpha\), both above \(\alpha\). Dropping the indicator on the past term is safe by nonnegativity. Cache and previous-epoch errors have their original joint law given the fresh permutation. The cache terms have norm exponents \((-1/4,-7/8)\) and \((-9/128,-7/64)\) in n and \(2^j\). Since \(9P/128>2\alpha\), the deterministic remainder in (7) fits whenever \(1/n\le u\). In passing to (8), use \(\max_i E X_i\le E_\pi\max_i E[X_i\mid\pi]\). This order of operations avoids a K factor.
* **Survival.** A better label with the prescribed priority margin and both errors at most one wins strictly since the normalized gap margin is at least \((.99-1.01/4)x_i>0\). If i survives, all such better labels survive. The candidate set of \(2k_j\) labels is fixed conditional on the permutation. Conditional Markov on the count of their errors, still intersected with the low-spending event, costs at most twice the pointwise error bound. Inserting i increases the threshold rank by at most one. Among the other \(K-1\) ranks the expected order statistic is \(2k_j K/(m_g+1)\), which proves (10). Deterministic threshold \(H_j\) excludes fewer than \(k_j/8\) priorities. The marked survivor therefore exists even when \(k_j=2\).
* **Summation and cost.** Good epochs contribute at most \(C2^ju_j^\alpha=C2^{-j}\) after averaging over selected labels. Bad epochs have total probability mass \(O(1+j+2^{j/128})\), so Hölder over epochs times trajectories gives (9), including its stronger form with \(\min(D,D^P)\). The three dyadic band lists telescope because all earlier labels on a list have gaps at most \(g/4\). In (12) the comparison coefficient is at least \((1-3\eta)\lambda_j/2\). The truncated-gap sum has factor \((1+j)2^{-j/32}\), and the excess-error sum has factor \(2^{-3j/32}2^{j/P}\). Both dominate the growth of the bad-epoch count. The previous scalar error doubles in current units, so its correct threshold is four. The ceiling terms have negative n exponents \(-1/8,-1,-1/4\), and the remaining probe multiplier \(2^{-j/2}\) suffices. The extension by deterministic means after T adds no noise and avoids conditioning on completion. Rounding K upward reduces d and increases the other terms by at most a constant.

## An alternative policy without quotas

This is a separate derivation, with the same proof structure. Assume only a known bound \(\omega>0\) on the diameter of the fixed conditional means. Observations may be real-valued with arbitrary location. Keep the hard bound Q on total maximum conditional variance, without capping Q. The resulting minimax order is
\[
  \min\{T\omega,\ K\omega(1+d_\omega)+\sqrt{KQ}\},\qquad
  d_\omega=\left[\log(1+\log_+(T/K))
       -\log(1+\log_+(K\omega^2/Q))\right]_+ .
\]
At zero Q set \(d_\omega=0\) and use one visit per arm up to the horizon. Zero diameter costs zero. In the original bounded model take \(\omega=1\) and cap Q as usual.

Keep the rounded labels, calibration permutations, initial values, epoch structure, filler, persistent ranks and score comparison. Use
\[
 a=\max(\omega,\sqrt{Q/K}),\quad
 n_0=2^{\lceil\log_2\max(4,K\omega^2/Q)\rceil},\quad
 b_j=w_j=2^{-j/4}.
\]
Calibration uses 129 blocks at each of the original square schedule's epochs. At a stage use the cache if
\[
 h_i>\ell=n^{7/8}2^{j/2}.
\]
For all other present labels set the real weight
\[
 m_i=n2^{3j/4}(1+h_i)^{-9/8}.
\]
Use 49 successive blocks, each of length \(L=\lceil 2Kn2^{-j/8}\rceil\). In each slot use fresh independent proposals with probabilities \(2m_i/L\), otherwise filler. **Play every proposal.** For each label use the median of its 49 block averages, with each average using its actual sample count. If any count for that label falls below \(m_i\), use its cached value instead. The probabilities fit since \(\sum_i m_i\le Kn2^{-j/4}\). The expected number of probes per block is exactly \(2m_i\) conditional on the start of the stage. No slots depend on reaching a quota.

### Error calculation

Take \(P=16\) in the original error controls and retain \(\eta=1/100\). The proof of (2) gives \(\|W\|_{8P}\le C n^{3/4}\) for \(W=|D_i-\mu_i|/e\) since \(8P=128<130\). Before the first recalibration use \(\sqrt{Q/K}/a\le C n^{-1/2}\). The coarse marked-arm argument (5) still holds as \(\sum_j 2^{-j/4}2^{j/P}<\infty\). At the initial epoch \(h_i=0\), so there is no need to bound the distance of the initial zero reference to the true means.

Each fresh weight obeys
\[
 m_i\ge 2^{-9/8}n^{1/64}2^{3j/16}.
\]
Conditional on stage-start history the probability of a short count is at most \(49\exp(-m_i/4)\). Its contribution to the P-th moment of the excess, summed over j given the new ranks, is bounded by
\[
 C n^{3P/4}\sum_{j\ge0}2^{jP/4}
       \exp(-c n^{1/64}2^{3j/16})\le C n^{-1/4}.
\]
Here the cache is fixed at the stage start. This is an asymptotic estimate with large numerical constants.

On adequate counts a bad block average implies its centered sum has magnitude at least \(m_i\) times the error threshold. Thus (3) holds with the same Z on adequate counts, zero elsewhere, and \(2<s<50\). It uses the centered sums on all proposals without conditioning on counts. The fresh coefficient now satisfies
\[
  \frac{\sqrt{\rho_i K a^2}}{m_i b_j e}
      \le 2^{-j/16}(1+h_i)^{9/16}
      \le 2^{-j/16}(1+h_i)^{2/3}.
\]
With \(U_i\) as in the proof, Young's inequality first absorbs the term in \(x_i^{2/3}\) against \(\eta x_i\). The P-th power of the rest is bounded by
\[
 C2^{-jP/16}\{ Z^P+C_{\epsilon'}u^{-14} Z^{3P}
                         +\epsilon' u^7 U_i^P\}.
\]
Orders 16 and 48 are allowed, and the resulting exponents of u are 7 and \(23-14=9\).

For intentional cache use at \(x_i\ge\ell/4\) bound the excess by \(C(2^{j/4}W)^8\ell^{-7}\). Its P-norm is at most \(C n^{-1/8}2^{-3j/2}\). At smaller gaps the cache trigger implies
\[
 H=|F-f_*|/e+2S_{n/2,i}>\ell/2
\]
because \(h_i\le(1+\eta)x_i+H\). This case can occur only after the first epoch. The excess is at most \(2^{j/4}W(2H/\ell)^{7/8}\). Hölder and (5) bound its P-norm by
\[
 C n^{-1/64}2^{-3j/16}(1+A_{n/2}^{7/(8P)}).
\]
Combining these estimates and absorbing the sublinear power of \(A_{n/2}\) gives, for every \(0<u\le1\),
\[
 \max_i E[S_{ni}^P\mathbf1_{q_n\le u}\mid\pi_n]
 \le u^7\{C_\epsilon E[q_n\mid\pi_n]+\epsilon A_{n/2}\}
      +n^{-1/4}\{C_\epsilon+\epsilon A_{n/2}\}.
 \tag{A}
\]
Taking \(u=1\), \(\epsilon=1/4\) yields \(\sum_n A_n\le C\).

### Summability and costs

Use good epochs \(n\ge2^{4j}\) and \(q_n\le2^{-j/7}\). On those epochs the right side of (A), summed over n after averaging over ranks, is at most \(C2^{-j}\). In particular the deterministic remainder sums to this amount because n is dyadic. This exactly absorbs \(K/k_j\). The excluded epochs have pathwise count at most \(C M_j\), \(M_j=1+j+2^{j/7}\). The original selected-error and rank arguments now give
\[
 \sum_n E\min(D_{nj},D_{nj}^P)\le C2^{j/16}M_j
\]
and (11) with this \(M_j\) and \(\phi(x)=x/(1+x)^{9/8}\). The new weight decays as \(x^{-1/8}\) above one and is summable on dyadic scales.

Keep \(\lambda_j=2^{-j/32}\). Both \(w_j/\lambda_j\) and \(b_j/\lambda_j\) are \(2^{-7j/32}\). The required strict margin holds since
\[
 1/16+1/7=23/112<7/32<1/4.
\]
Equations (12) and (13) therefore follow with the altered parameters. In particular the filler cost is \(O(Ka)\) and the calibration cost is \(O(K\omega(1+d_\omega))\). For the other probes, use the original bound with denominator exponent \(9/8\) and this new \(\phi\). The proof by splitting bounded x, large h, and large prior error is identical. The multiplier is now \(2^{-j/4}\) since the expected probe count is proportional to \(m_i\). Thus the summed normalized stage cost is at most \(C2^{-j/4}(1+2^{j/16})M_j\), summable by the same strict margin. This proves the upper bound with no bound on absolute reward levels.

For the lower bound at \(Q\le T\omega^2/4\), rescale [the bounded constructions](../BanditLab/bounded/LOWER.md) by \(\omega\). Above that threshold use independent normal rewards of variance \(Q/T\), all means zero in the null, and a shift \(\Delta=\min(\omega,\sqrt{KQ}/(8T))\) on one unknown arm. Averaging null-to-alternative transcript divergences gives \(T^2\Delta^2/(2KQ)\le1/128\), so the mean fraction of pulls of the better arm is at most \(1/K+1/16\) by total variation. This gives order \(\min(T\omega,\sqrt{KQ})\). For \(T\ge K\), \(K\omega(1+d_\omega)\le C\omega\sqrt{KT}\le C'\sqrt{KQ}\) in this regime. For \(T<K\) the Gaussian bound already gives a constant fraction of \(T\omega\).

The reduction in block counts is a theorem about order. In particular the tiny exponent \(1/64\) in the count bound leaves the finite-horizon usefulness unsettled.
