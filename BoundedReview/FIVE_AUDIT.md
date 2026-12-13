# Independent audit of the five-group tournament

I found no counterexample under exogenous independent time vectors, stationary means, a known variance upper bound, and one observed coordinate per round. The calculations below use the notation of FIVE.md. The last two refinements leave every policy decision unchanged.

## Moment and survival checks

For a fixed priority vector and stage history, the designated probes have uniform slots. If the median misses by \(d\), at least three disjoint groups have absolute errors at least \(d\). Summing their squared-error products over triples gives
\[
 \mathbb E |Y-\mu|^6\le 10[v/((B-2)m)]^3
\]
for \(B\) slots, \(m\) probes per group, variance sum \(v\). Indeed conditional on assignment the three squared errors have product expectation equal to the product of their variances. Each term after expansion uses three distinct times. The analogous pair argument for validation gives \(3[v/((B-1)m)]^2\), hence \(\mathbb E N^4\le C q_n^2/K^2\). No borderline tail integration is needed.

The fresh error after division by \(e b_j\) has geometric exponent \(7/16-17/40=1/80\). Young's inequality needs moment \(40/7<6\). The term involving earlier stage errors enters with power \(9/16\). Multiply by the presence indicator before taking conditional expectations and bound it by one. Old scores retain their original distributions given fresh priorities. The inequality \(U\le A+D U^{9/16}\) implies \(U\le 2A+(2D)^{16/7}\). Here \(D\lesssim q_n^{5/4}\), so this preserves the factor \(q_n^{5/4}\). Conditional independence of old calibration and old scores would be unjustified and is unnecessary. Hölder yields the inactive powers \(n^{-3/50}\) and \(n^{-1/40}\), with previous moment exponent \(7/12<1\) in the second term.

The score margin of a qualifying better rival is at least \(43x_i/64+b_jU/4\) in epoch units. A first elimination of this rival while i survives is impossible. Conditional Markov at threshold \(k_j\) on the \(2k_j\) rivals suffices even with correlated errors. Since \(U\ge1\), \(U^{-5/2}\le U^{-12/5}\), and the latter has expectation \(2k_j/(m_g+1)\). The argument never needs a finite order-\(5/2\) priority moment, which would be false.

For (3), small gaps give excess fraction at most \(\min(1,C2^j n^{-71/40})\). The large-gap part of the first sum decays as \(n^{-1/32}\). The count argument with residue classes modulo three works because the preceding band ends at or below \(g/4\). If a mark drops, at least \(k_{j+1}-k_j/4\ge k_j/4\) qualified survivors exist. The discarded-maximizer contribution is at most \(C n^{-7/5}\). For the stated winner slack, the residual coefficient is at least \(13\lambda_j/32\). The error tail costs \(2^j H_j^{-3/2}=2^{3j/8}\le H_j\), the integrated priority tail costs \(2^j H_j^{-7/5}=H_j\), and \(t_j H_j=2^{-j/240}\). These sums converge.

## Joint activity and a shorter probe estimate

Use \(B=(\mu_*-F)_+/e\) here. Let \(E_{ij}\) require \(i\in I_j,\ x_i>16,\ B<x_i/4,\ h_i<x_i/4\) on entry to stage \(j\). The maximum update forces every earlier entering allocation variable below \(x_i/4\) and every earlier raw estimate above \(\mu_i+e x_i/2\). Directly conditioning on \(E_{ij}\) would bias those estimates. Instead at each earlier stage \(\ell\) check presence and the entering threshold before observing the fresh batch. If either fails the required event is impossible. Otherwise the conditional chance of the upward miss is at most
\[
 q_n^3\,2^{-21\ell/8}x_i^{-21/8}.
\]
The sixth moment above and \(1+h_i\le 5x_i/16\) give prefactor at most
\((640/125)(5/3)^3(5/16)^{27/8}<1\).
Seven tests give the asserted powers. Keeping every earlier stage instead gives, for all \(j\ge1\),
\[
 \Pr(E_{ij})\le [q_n^3\,2^{-21(j-1)/16}x_i^{-21/8}]^j.
\]
This follows by iterating conditional expectations on preceding successful tests, all measurable by the current stage's start.

Put \(\rho=21j/8\) and \(A=2^j[q_n^3\,2^{-21(j-1)/16}]^j\). For \(u>0\) the expected fraction of bad labels with \(x_i>u\) is at most \(\min(1,A u^{-\rho})\), by the cardinality cap and \(K/k_j\le 2^j\). Integrating in u yields
\[
 \mathbb E\, k_j^{-1}\sum_i x_i{\bf1}_{E_{ij}}
 \le \frac{\rho}{\rho-1}A^{1/\rho}
 \le \frac{21}{13}2^{8/21}q_n^{8/7}2^{-(j-1)/2}.
\]
With the exact stage prefactor at most \(10\,2^{-j/16}\), summing these bad unrounded probes costs less than \(63Ka\). Only stage zero needs the old-error argument \(V_i\ge7x_i/32\). The complementary large-B term follows from \((B-2)_+\le2x_{\rm prev}+2N_{\rm prev}^2\) after initialization. Ceiling overhead decays as \(n^{-1/25}\). The dyadic calibration count follows by taking logs twice since the first log time is comparable to \(1+\log_+(K/Q)\).

## Constants

The unbounded-stage product of the stated \(1+\lambda_j\) has log at least \(240\pi^2/(12\log 2)>284\) by integral comparison. This is an avoidable proof cost. With \(\delta=1-2^{-1/240}\) use analysis slack
\[
 \lambda_j=3\eta b_j+\delta 2^{-j/240}.
\]
Now \(\lambda_j<1/5\), so \([\lambda_j-\eta b_j(2+\lambda_j)]/(1+\lambda_j)\ge\lambda_j/5\). The product is at most \(\exp(3\eta/(1-2^{-17/40})+1)<6\) and \(t_jH_j\le\delta^{-1}2^{-j/240}\). The threshold bound in (3) permits this fixed larger constant.

Actual startup remains material. With 16 or 64 arms the first tournament consumes 320 or 1,820 pulls respectively before the first validation pull. For powers of two the unrounded stage schedule alone costs \(5Kn(1-2^{-J/16})/(1-2^{-1/16})\) per epoch. The rate and improved proof constants supply no empirical comparison.
