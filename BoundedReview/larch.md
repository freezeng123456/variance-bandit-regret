# Rounding to zero supplies the cache rule

Under independent, exogenously distributed time vectors in \([0,1]^K\) with fixed means and sum of maximum marginal variances at most \(Q\le T/4\), the submitted policy achieves expected cumulative gap
\[
 O(\min(T,K(a+d))),\quad a=\max(1,\sqrt{Q/K}),\quad
 d=\log_+\frac{1+\log_+(T/K)}{1+\log_+(K/Q)}
\]
with \(d=0\) at zero noise. No separate calibration batch is needed. With up to 32 arms the whole tournament becomes a single batch per epoch, with no priority comparison. The key is summability of **norms of excess errors** by contraction. Deterministic priority quantiles eliminate a random term in that contraction.

Visit each arm once in random order, truncating at T. For \(T>K\), if \(Q\le(K/T)^2\), commit to the empirical best. The expected maximum error is at most \(\sqrt Q\) by summing squares, so committing costs at most \(2T\sqrt Q\le2K\). Otherwise if \(Q\ge T/64\), use MOSS with bonus \(\sqrt{\log_+(H/m)/m}\) at count m, \(H=T/K\).

Indeed Hoeffding's exponential supermartingale for centered observations at adaptive pulls gives probability at most \(e^{-2u z^2}\) that any empirical error in a specified direction exceeds z at any count \(m\ge u\) (tilt \(4z\)). Hence on dyadic counts \([u,2u)\) the expected positive deficit of the optimal index below its mean is at most \(Cu^{-1/2}\min(1,2u/H)\), integrating the tail with bonus at \(2u\). Summed, this gives \(O(H^{-1/2})\) for the maximum deficit. Charge twice that deficit plus \(H^{-1/2}\) per step. Remaining pulls require own index overshoot at least half the gap \(g>H^{-1/2}\). Beyond \(16g^{-2}(1+\log(Hg^2))\) pulls their expected count is \(O(g^{-2})\) by fixed-count Hoeffding since the bonus is then at most \(g/4\). Thus each arm’s additional cost is \(O(\sqrt H)\), since \((1+\log v)/\sqrt v\) is bounded on \(v\ge1\). The resulting \(O(\sqrt{KT})\) suffices in this branch.

## Remaining regime

Epoch \(n=2^u\), starting at one, uses unit \(e=a/(5n)\), normalized gaps \(x_i=(f_*-\mu_i)/e\), optimal value \(f_*\). Reset at \(u=0,\max(2,\lceil\log_2(K/Q)\rceil)\), then iterate \(u\gets1+\lceil7u/6\rceil\) from the latter. There are \(O(1+d)\) resets since started epochs have \(n=O(T/K)\).

Use previous stage-zero estimates M, previous winner's final estimate F and \(h_i=(F-M_i)_+/e\) (initialize from first visits). Start all arms. For \(K>32\) assign priorities \(P_i=\log(K/R_i)\) by a fresh random rank permutation per epoch. Index stages by j starting at zero, with \(k=\lceil K2^{-j}\rceil\) arms. Put \(b=2^{-.318j}, N=n2^{2j/3}\). Take \(r=3\) groups if \(K\le32\), otherwise seven, each of size
\(m_i=\lfloor N/(1+h_i)^{1.03}\rfloor\), raised to at least one on resets. Uniformly shuffle probes among
\(r\max(k\lfloor N\rfloor,\lceil Kn2^{-.02j}/4\rceil)\)
slots filled otherwise by the previous winner. Epoch length is exactly \(3Kn\) for \(K\le32\), otherwise at most \(25rKn\). Indeed \(k\le(17/16)K2^{-j}\) through the final stage and the length divided by \(rKn\) is bounded by
\((17/16)/(1-2^{-1/3})+.25/(1-2^{-.02})+1\)
including ceilings. Extend after T by deterministic means for analysis.

At zero size reuse M from before this epoch. Sizes never decrease with j, so the current estimate then still equals that M. Otherwise use the overall probe mean clipped within \(be\min(1,\sqrt{Q/K})\) of the median group mean. Save stage-zero estimates for next epoch. With estimates Y, if \(k\le32\) return the largest Y and its arm. Else keep the top half rounded up by \(Y+ebP\) and advance. Break ties arbitrarily.

## Error contraction

Set \(p=1.5\) for \(K\le32\), otherwise 3.18. Write
\[
 V_i=\max_{j:\,i\,\text{present}}(|Y_i-\mu_i|/(be)-2-.01x_i)_+,
 \qquad A_n=\max_{i,R}\|V_i\mid R\|_p .
\]
Here R denotes the whole permutation (empty for one stage). Define \(D_j=(8\sum_i V_i^p/k)^{1/p}\), so \(\|D_j\|_p\le C2^{j/p}A_n\).
Mark a fixed optimum. If discarded, mark a survivor of smallest true gap among those with \(V_i\le D_j,P_i\le\log(8K/k)\). At least \(k/4\) survivors qualify. Treat terminal maximization as the final round, retaining only the winner, using instead \(D_j=(32\sum_i V_i^p/k)^{1/p}\), no priority restriction or bonus. By monotonicity of D the current mark always has \(V\le V_*+D_j\). For any qualified replacement i, score comparison with the discarded mark of normalized gap z gives
\[
 (1-.01b)x_i\le(1+.01b)z+b(4+V_*+2D_j+\log(8K/k)).
\]
The same bound holds with \(x_i=z\) if retained. Hence the next mark satisfies
\[
 z'\le(1+.021b)z+Cb(j+1+V_*+D_j).
\]
Thus for a numerical L, the winner gap and \(|F_{\rm next}-f_*|/e\) each have excess above L of p-norm at most \(CA_n\). Indeed the product of the multipliers is bounded, the drift sums to a constant, terminal estimation adds at most \(b(2+.01z'+D_j)\) to the winner gap, and \(\sum_j b2^{j/p}=O(1)\) since \(1/3.18<.318\) or only stage zero occurs.

Let \(H_i=V_i^{old}+(|F-f_*|/e-2L)_+\), taking \(H_i=A_{1/2}=0\) at initialization where \(x_i,h_i\le5\). Then \(1+h_i\le C(1+x_i+H_i)\), \(\|H_i\|_p\le CA_{n/2}\), also conditional on R. Write \(q_n\) for epoch variance budget spent divided by \(Ka^2\), deterministic by the slot counts, summing to at most one. For positive m the median error in units be is bounded by
\[
 C2^{-.005j}\sqrt{q_n}(1+x_i+H_i)^{.515} Z,\quad \|Z\|_{2.5p}\le C .
\]
Indeed the shuffled-slot median bound (TOURNAMENT (2)) holds given stage history and R, with tail exponent \(r+1>2.5p\), and \(m\ge N/(2(1+h_i)^{1.03})\). The stage decay follows from \((2/3-.02)/2-.318>.005\). Specifically, conditional on slot assignment, each group fails at threshold t with probability bounded by its slot variance sum divided by \(m^2t^2\). Multiply for any \((r+1)/2\) groups by time independence. Expanding, every product uses distinct slots. Averaging the permutation costs at most a constant times the same bound with each slot variance replaced by the stage average, by comparison to sampling with replacement. Union over failing groups gives the asserted tail and integrating gives the norm. Clipping adds at most one. Young's inequality absorbs \(\epsilon(1+x_i+H_i)\), leaving p-norm \(C_\epsilon 2^{-.01j} q_n\) since \(1/.485<2.5\).

In a nonreset epoch, \(W=|M_i-\mu_i|/e\) has \(2.5p\)-norm \(O(n^{4/7})\). Indeed sum possible fresh stage-zero errors at dyadic s since last reset, each bounded in that norm by \(Cn\min(1,\sqrt{Q/K})/\sqrt s\) using at least one probe per group and setting absent fresh errors to zero. Either \(s\gtrsim n^{6/7}\) or before second reset \(n\lesssim\max(1,K/Q)\). This norm bound does not condition on reuse. Reuse implies \(U=N^{1/1.03}\le1+x_i+W+B\), \(B=|F-f_*|/e\). When reusing, \((W/b-2-.01x_i)_+\) is bounded by
\[
 C[(W/b)^{2.5}/U^{1.5}+(W/b)((1+B)/U)^{.6}].
\]
Indeed either \(1+B\ge U/3\), \(W\ge U/3\), or \(x_i\ge U/3\). In the last case positive excess forces \(W/b\ge .01U/3\). Hölder with reciprocal weights .4 and .6 gives p-norm \(O(n^{-.009}2^{-.06j}(1+A_{n/2})^{.6})\). Here \(4/7-.6/1.03<-.009\) and \(.318-.6(2/3)/1.03<-.06\), with the first term decaying faster. All these bounds hold conditional on the new ranks, because old variables retain their laws and all new permutations are fresh. The \(\epsilon(1+x_i)\) term is absorbed by the excess threshold, and the same \(\epsilon H_i\) serves every stage. Taking maxima, bounding the remaining terms by sums over stages, then choosing small fixed \(\epsilon\), gives \(A_n\le A_{n/2}/4+C(q_n+n^{-.009}(1+A_{n/2})^{.6})\). Sublinearity gives uniform boundedness by induction. Summing the recursion now gives \(\sum_n A_n=O(1)\).

## Charging selected labels

For dyadic positive gap bands \([g,2g)\) of size h with m arms of gap \(\le g/4\), a member survives to stage j with probability \(\le Ck/m+CA_n^p\). Indeed when \(m\ge2k\), consider the best \(2k\) ranks among those m. Unless the member or at least k of those arms have \(V>1\) (conditional Markov), priority lower by over six than all those ranks precludes survival by persistent domination. In fact each better label with \(V\le1\) beats the member whenever both are present, since \(x_{\rm better}\le x_i/4\) and six bonus units cover both constant estimation allowances. Thus all such labels remain whenever the member remains, impossible with only k slots. The remaining rank event costs \(O(k/m)\) by inserting the member uniformly into the other permutation, whose \(2k\)-th better rank U has expectation \(2kK/(m+1)\) by exchangeable spacings. The member would need insertion rank at most \(\exp(6)(U+1)\).

Thus expected band fractions are bounded by \(\min(1,h/k,Ch/m)\) plus errors totaling \(O(2^{j/p}A_n)\), since summed positive excesses over these minima are at most \(\min(1,CKA_n^p/k)\). The minima sum to \(O(1+j)\) by splitting bands into three lists by dyadic exponent modulo three and ordering each by increasing gap. In each list m includes one optimum and all previous labels. Sum h/k until the running count reaches k, charging the crossing term one. Thereafter charge \(\min(1,Ch/m)\) to the increase in log running count. Since x doubles with each epoch, either weight below has bounded sum of within-band suprema by geometric summation. Thus stage averages over the k present labels of \(\phi=x/(1+x)^{1.03}\) and \(x1_{x\le t}/t\) each sum in expectation over epochs to \(O(1+j+2^{j/p})\).

Whenever \(z'>(1+(j+1)^{-2})z\), the comparison above (using \(.021 b(j+1)^2<1/2\) by elementary maximization and \(x_i\ge z'\)) applied to every qualified replacement bounds each gap by
\(Cb(j+1)^2(j+1+V_*+D_j)\).
Either the error part pays half \(z'\), or all qualified gaps are at most \(t=2Cb(j+1)^3\), so \(32\) times the stage average of \(x1_{x\le t}\) pays \(z'\). Otherwise \(z'\le(1+(j+1)^{-2})z\), whose multipliers have bounded product. Thus normalized winner gaps sum in expectation to a constant by the stage averages, \(\sum_n\mathbb E D_j\le C2^{j/p}\), and \(\sum_j b(j+1)^4(1+2^{j/p})=O(1)\). Filler costs \(O(Ka)\) since each epoch uses at most \(CKn\) slots and its inherited normalized gap doubles. For probes,
\(x_i/(1+h_i)^{1.03}\le C(\phi(x_i)+H_i)\)
by the reverse estimate \(h_i\ge.99x_i-C-2H_i\). Selected H averages cost \(O(2^{j/p}A_{n/2})\) in expectation by Hölder. For the displayed probe inequality, bounded x is immediate. At large x, either \(h_i\ge x_i/4\) or \(H_i\gtrsim x_i\). Multiply the average by \(CKa2^{-j/3}\) and sum. Since \(\sum_j k\le3K\), forced unit groups at resets add \(O(K(1+d))\), proving the claim.

Code matches these operations up to floating point. Batch memory is \(O(K+T)\) even for a truncated epoch. Linear partitioning and shuffling take \(O(T+K)\) total work in the tournament, including the final allocation since \(Kn=O(T)\). Vectorized MOSS takes \(O(KT)\). Even though the batch constants are small, the series with decay exponent \(.318-1/3.18\) makes the proved constant impractical. No numerical superiority follows.
