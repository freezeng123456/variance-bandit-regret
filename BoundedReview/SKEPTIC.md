# Independent check of LOWER and TOURNAMENT

I found no failing regime for fixed means, independent time vectors in \([0,1]^K\), exogenous laws, one observed coordinate and a supplied bound \(Q\) capped at \(T/4\). These checks use the notes' notation. They concern the rate only.

**Selective survival.** Fix all current priorities \(p\). With \(H_j\) the history before assigning stage \(j\) and \(L\) its length, each fresh group still gets uniform slots. For \(s=(r+1)/2\) specified failing groups the product expansion samples \(s\) distinct times. Their mean variance product is at most \([q/(L-s+1)]^s\), including when all variance lies in a few slots. Distinct times give conditional independence after assignment. No round needs two coordinates.

For each label let \(R_{ij}\) indicate presence and fresh sampling. Conditional on \(H_j,p\), the fresh normalized error divided by \(b_j\) has \(4P\)-norm bounded by
\(C R_{ij} 2^{-j/16}\sqrt{q_n}(1+h_i)^{3/4}\)
when extended by zero. Integrate with \(R_{ij}\le1\). Old scores and calibration retain their marginal laws given \(p\). Conditioning on survival itself would require a different argument. For cache reuse the two residual exponents in \((n,2^j)\) are \((-1/4,-7/8)\) and \((-9/128,-7/64)\). Hölder uses \(1/16+15/16=1\). Thus the enlarged deterministic \(A_n\) in (4) controls every fixed priority vector.

**Adversarial ranking test.** Take \(g=2^{-u}\), \(u\ge0\). Under the good-error event a better rival with \(P_l>P_i+2\) has score margin in epoch units exceeding
\((3/4-5\eta/4)x_i+2(w_j-b_j)>0\).
Its first elimination while \(i\) survives is impossible. Among the top \(2k_j\) better rivals the conditional expected bad count is at most \(2k_j A_n^P\). Markov plus the focal label costs \(3A_n^P\), without independence of errors. The remaining priority probability is bounded by \(\exp(2)2k_j/(m_g+1)\).

**Summability.** From (4), bounded controls imply \(A_n\lesssim\sqrt{q_n}+n^{-1/16}\), so \(\sum A_n^{64}<\infty\) uniformly. The residual in (8) costs \(C2^{j/64}\sum A_n^{128}\), bounded since \(\sum A_n^{128}\le(\sum A_n^{64})^2\). In (10) the comparison coefficient is at least
\([\lambda_j-\eta b_j(2+\lambda_j)]/(1+\lambda_j)\ge0.485\lambda_j\).
After averaging over qualified survivors the slowest priority term decays as a polynomial in \(j\) times \(2^{-j/64}\). The error term decays as \(2^{-11j/128}\). Probe ceiling terms decay at least as \(n^{-1/8}\) over dyadic epochs. In (12), \(x_i\ge10,\ h_i<x_i/4\) implies \((B-2)_++2W_i\ge0.74x_i-4\).

**Lower and crossover.** Direct substitution gives variance \(w_t\) for the three-point tilt and the rare mixture. The latter has \(p_t=4w_t(1-p_t)^2\ge w_t\). A skipped block can be simulated from its prefix, stopping before observing the modified arm. Hence only previous visits enter KL. Each block's total future weight in (7) is at most \(24/3=8\). This yields \(J\lesssim1+R/K\) and \(d\le\log 3+J\log 4\). Conversely \(J\ge1\) implies \(d\ge(J-1)\log 4\). For \(T\ge K\), \(Q/K\le K/T\) gives \(d=0\) and \(\sqrt{KQ}\le K\). For \(T<K\) or zero budget the hidden deterministic arm suffices. Doubling \(K\) at most doubles the target since \(d\) decreases. A truncated epoch only reduces nonnegative gap cost.
