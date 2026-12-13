# Screen against the incumbent, then race only survivors

For independent exogenously distributed time vectors in \([0,1]^K\) with fixed means and sum of per-round maximum variances at most \(Q\le T/4\), this policy bounds expected cumulative mean gap by
\[
 O(\min(T,K(1+d)+\sqrt{KQ})),\quad d=[\log(1+\log_+(T/K))-\log(1+\log_+(K/Q))]_+,
\]
with zero d at zero noise. It needs no per-label precision predictions. The implementation matches the policy under ordinary floating-point arithmetic. Constants in the regret proof can be large. Padding still consumes pulls and no finite-sample advantage over other indices is claimed.

## Policy

Let \(N=2^J\) round K up to a power of two. Sample each arm once obtaining D, taking its maximizer c and maximum F. Commit if Q vanishes. Truncate everything at T.

For \(n=2^h,h=1,2,\ldots\), set \(e=\max(1,\sqrt{Q/N})/n\). Each batch independently shuffles all slots including padding played by incumbent c. Estimate each requested label by median of r means on disjoint groups, each of size requested samples divided by r rounded up.

* Refresh D on all arms with three singleton groups in Nn slots at exponents starting at \(\max(2,\lceil\log_2(N/Q)/2\rceil)\), replacing each refresh exponent h by \(\lceil1.1h\rceil\) for scheduling the next.
* Let S be the largest power of four at most \(n^{.8}\). Reject labels below \(F-4Se\) by D. At powers of four s descending from S through one, estimate remaining arms requesting \(n/s^{1.25}\) samples each in \(Nr\lceil n/(rs^{.15})\rceil\) slots. Reject estimates below \(F-se\). Exempt c from rejection. Use r=3 above scale one and r=9 thereafter, overridden to one throughout screening and racing for n below nine.
* Draw fresh independent unit exponentials \(P_i\). At stages \(j=0,\ldots,J-1\), skip if at most \(k_j/2=N2^{-j-1}\) labels remain. Otherwise retain that many by largest estimates plus \(.05 e w_jP_i\), \(w_j=2^{-j/4}\). Stage zero uses the last screen. Later stages request \(n2^{.75j}\) fresh samples per survivor, padding to capacity for \(k_j\) labels. Set c to the winner and F to its fresh stage J estimate by the same rule.

## Accounting

Extend past T deterministically by the means. Epoch lengths lie between Nn and 14Nn. Indeed, dividing by Nn, screens cost at most
\((1-4^{-.15})^{-1}+(9+1.2h)/n\)
for \(n\ge16\), racing after stage zero through final validation costs at most
\((2^{.25}-1)^{-1}+9/n\),
and refresh costs at most one. For earlier epochs both rounding overheads are at most half each. Shuffling, array reductions and partitioning take linear work in slots. Stage loops cost at most order N per epoch beyond this. Including a truncated batch, work and space are each \(O(T+K)\). Thus epochs fit deterministic windows \([Nn/4,28Nn]\) with bounded overlap. Write \(q_n\) for window variance budget actually present divided by \(Ne^2n^2\), using the union with the preceding window. These deterministic envelopes accommodate random skipped stages. Then \(q_n\le1,\sum q_n=O(1)\). Refresh probes cost \(O(K(1+d))\) since starting exponents grow geometrically from order \(1+\log_+(K/Q)\) to at most \(\log_2(4T/N)\). Ignore bounded initial epochs through n=16 at cost \(O(K)\).

Measure gaps \(x_i\) from the largest true mean and absolute errors in e units. Write u for entering incumbent gap and R for F error around its own mean. A batch of length L, sum v of per-round maximum variances and group size m has conditional error norm
\(O(\sqrt{v/(Lm)}/e)\)
for moments below r+1. The batch start and length are known given the starting history, with independent future vectors. Indeed multiply Chebyshev bounds on any majority of groups conditional on permutation, then average products of slot variances sampled without replacement, bounded by \((Cv/L)^{(r+1)/2}\), and integrate the resulting tail.

Consequently \(\|R\|_9\lesssim\sqrt{q_n}\). Write \(A_i\) for maximum racing error divided by \(w_j\), including scale one, assigning absent errors zero. Then \(E A_i^9\lesssim q_n^{4.5}\) by summing conditional ninth moments, since \(Lm w_j^2\gtrsim Nn^2\) and disjoint batch variances sum within the window. This sums expectations of the random batch bounds before invoking the deterministic envelope. Screen errors H above scale one have \(p=15/4\) norm \(O(s^{.7}\sqrt{q_n})\). D error has p-norm \(O(n^{6/11})\) since last refresh n' satisfies \(n'\gtrsim n^{10/11}\), or before the first refresh \(n\sqrt{Q/N}=O(1)\).

Thus for any fixed label, expected errors exceeding .01 times the corresponding threshold scale (4S for D, one for R and scale one), counted in full, sum over screens and epochs to O(1). Indeed use moments divided by threshold to power one less, giving
\(O(q_n^{p/2}s^{1-.3p})\)
above scale one and \(O(n^{.8-p(.8-6/11)})\) for D. Both exponents on scale and epoch respectively are negative. Failure probabilities are summable too. In particular if a fixed optimum fails screening, u is paid by twice such an error, since rejection requires combined errors exceeding u plus threshold.

## Survival

Let \(I_j\) enter stage j and \(\theta=.23\). For any t positive,
\[
 \sum_n E\sum_{i\in I_j}x_i1_{x_i\le t}/k_j
 \lesssim t(1+j+2^{j\theta}). \tag{1}
\]
Partition physical positive gaps into dyadic bands \([g,2g)\) of size h' with m' labels at gaps at most g/4. Call labels with \(A_i>.01\) bad. The expected bad fraction relative to capacity, capped at one, and probability bad count exceeds \(k_j\), are bounded by \(C(2^jq_n^{4.5})^\theta\). For this inequality discard also epochs with R above .01 in expectation at summable probability.

With R below threshold, a good surviving i has \(x_i\le u+1.02\). Thus all m' better labels pass screening if their screening errors meet thresholds, since their gaps are at most \((u+1.02)/4\). Count unobserved errors as zero, so meeting thresholds implies passage inductively. Probability fewer than half meet thresholds is summable uniformly by Markov using the common per-label bounds above. Charge this separately per band using maximum truncated weight, which sums across bands to at most 4t per epoch.

Fix only the screening history. When at least half satisfy screening thresholds, call those better labels qualified. Any qualified better label with priority above \(P_i+2\) and good racing errors outranks i throughout coexistence. Hence while i survives, all such labels remain inductively, including across skipped stages. Outside the charged events survival requires at most \(2k_j\) higher-by-two priorities among qualified labels, allowing for bad ones. For more than \(2k_j\) qualified labels, take their \((2k_j+1)\)-st highest priority U. The necessary event \(P_i\ge U-2\) has conditional probability at most \(\exp(2)E[\exp(-U)\mid\text{screening}]\le C k_j/m'\) by uniform order statistics. Otherwise this bound is trivial. This implication needs no conditioning on later errors.

The remaining band fraction is therefore bounded in expectation by \(C\min(1,h'/k_j,h'/m')\). These bounds sum to \(O(1+j)\) by splitting bands modulo three, accumulating sizes from smallest gaps until capacity and telescoping logarithms thereafter since m' includes earlier sizes within each list. Each band's maximum truncated weight sums over doubling epochs to at most 4t, proving (1).

## Winner and probes

Mark the optimum if present, else c. Put \(V_i=(A_i-.01)_+\), \(B_j=(8\sum_i V_i^{1/\theta}/k_j)^\theta\). Since \(E V_i^{1/\theta}\lesssim E A_i^9\) by the fixed cutoff and \(1/\theta<9\), Jensen gives \(E B_j\lesssim 2^{j\theta}q_n^{4.5\theta}\). Replace a dropped mark by minimum-gap survivor satisfying \(V_i\le B_j\). At least \(3k_j/8\) qualify. The mark's excess stays below \(B_j+V_*+V_c\), where c as a random index has the same moment bound by conditional batch estimates.

Let \(\lambda=2^{-.01j}\). If marked gap grows by factor above \(1+\lambda\), every qualified survivor beats the old score. Its true gap exceeds the old gap by at least \(\lambda x_i/2\). Comparing scores and dropping the old nonnegative bonus gives
\[
 x_i\le C(w_j/\lambda)(1+P_i+B_j+V_*+V_c).
\]
Thus new gap is paid by twice the excess terms plus C times capacity-normalized truncated weights at thresholds \(C(w_j/\lambda)(1+P_i)\), by averaging qualified survivors. Indeed either the excess pays half the new gap or every qualifying label meets the doubled priority-dependent threshold. For priorities through \(4(j+1)\) apply (1). Above, ignore selection and sum each label's doubling gaps against its common priority law, costing \(O(2^j(w_j/\lambda)(1+j)\exp(-4(j+1)))\). All terms sum since \(.24>\theta,4.5\theta>1\). The product of allowed growth factors converges. Initial marked gap is zero or u on screening failure, summably controlled above. Hence expected normalized winning gaps sum finitely, as do entering gaps u since they double the preceding winning gaps.

This also yields expected simple regret \(O(\min(1,(K+\sqrt{KQ})/T))\) for recommending the entering incumbent of the epoch containing T, using any arm during initialization. Even though that epoch is random, \(T\le28Nn\) there, so its true gap is bounded by \(28Nen/T\) times the sum of entering normalized gaps. For zero noise recommend the best observed label.

Divide cumulative regret by \(Nen=N\max(1,\sqrt{Q/N})\). Padding and final winner estimates are covered immediately. Screen probes weigh each gap by \(O(s^{-1.25}/N)\). Gaps through 16s sum per label over epochs to at most 32s. Larger ones are bounded by four times u or four times an excessive preceding screen or reference error by passage at 4s. These costs sum geometrically. Later races weigh capacity averages by \(O(w_j)\). Use (1) through normalized gap two. Larger gaps by final screening are bounded by four times u or eight times excessive R or racing error \(A_i\), the latter then at most twice \(V_i\). Selected average excess is bounded by \(B_j\) by Hölder. Summation and the trivial horizon cap complete the bound.
