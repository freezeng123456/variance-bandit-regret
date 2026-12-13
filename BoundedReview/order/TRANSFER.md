# Transferring the retained levels to the continuum

Use the notation, model and integral estimate of [the continuum example](continuum_test.md). Write \(H=\log T,\ B=\log H\). Require every finite order r to have regret at most \(\exp(\max\{B,H^{1/r}\})\). With
\[
 M=B\left[\log\frac{B}{\log B+1}+
         \int_0^1\left(\frac1{\log(1+x)}-\frac1x\right)dx\right],
\]
the constrained value for the almost-sure class satisfies
\[
 \boxed{\inf_{\pi\ {\rm feasible}}R_\infty=(K-1)M+O_{K,Q}(\log B).}      \tag{1}
\]
The [lower argument](continuum_test.md) already attains this precision. The upper uses a mechanism from [Aster](aster.md). This extension was developed after the scored comparison.

## Policy

Keep Aster's single set of scores with thresholds \(b_j=(j+1)^{-2}\), preserve levels across switches, and clear scores on entry and exit. Reset all levels and scores after every \(d=\lceil M\rceil\) switches. Start with label one and no warmup. The constant D and fixed \(A_0\) may be taken from Aster. Write \(y_j=\log A_j,\ W_\lambda=\max(B,H e^{-B\lambda})\).

Use \(A_{j+1}=b_j^2 A_j^2/D\) until the first k at which \(y_k\ge B/10\). Starting there use
\[
 A_{j+1}=\frac{b_j^2 A_j}{D M^2}
  \min_{0\le\lambda\le1} A_j^\lambda e^{(1-\lambda)W_\lambda}.         \tag{2}
\]
At level \(n=\min\{j:y_j\ge H\}\) the challenger becomes inactive. The two stages have a purpose. The first reaches a scale where the penalty for a possible sequence of returns is affordable. The second limits that penalty without losing the leading exploration count. The minimum can be found by the scalar convex minimization in the continuum example.

## Counting levels

Initially \(y_j\) is between fixed positive multiples of \(2^j\) through k. Thus \(k=O(\log B)\) and \(B/10\le y_k\le B/5\). In the count below work through indices \(j\le\lceil 2M\rceil\), checking termination within that range. The total log subtraction in (2),
\(\log D+2\log M+4\log(j+1)\), is \(O_{K,Q}(\log B)\). From \(B/10\) through B the minimum log term is \(y_j\). From B through \(B^3\) it is at least \(y_j/2\) by separating \(\lambda\le1/2\) from larger orders. Thus a further \(O(\log B)\) iterations reach \(B^3\).

For \(B^3\le y_j<H\), the subtraction divided by \(y_j\) is at most \(1/B^2\) for sufficiently large T. The same lower bound \(f_-(u)\) for the decrease of \(u=\log(BH/y)\) as in [the integral calculation](continuum_test.md) applies without any change. Its integral gives at most \(M+O_{K,Q}(\log B)\) steps. This closes the index check. The estimates give monotonic growth, \(A_j b_j^2\ge1\) for all active j, and \(\sum_{j<n}A_j^{-1/2}=O_{K,Q}(1)\). In particular \(n\le M+O_{K,Q}(\log B)\).

## Expected costs

Both promises give \(\mathbb E V\le Q\). The switch count in Aster has bounded expectation, and the expected number of epochs is at most \(1+C_*/d\). Each label has at most one positive crossing per level per epoch. The gap terms are at most \(n(K-1)(1+C_*/d)\), while thresholds, last noise and unfinished scores contribute \(O_{K,Q}(1)\) in expectation by the summability estimates. Thus costs other than the incumbent contribution total at most \(n(K-1)+O_{K,Q}(1)\).

Fix an optimal challenger. With \(N_j\) its entries as challenger at level j, \(X_j=A_j\mathbb EN_j,\ S=\sum X_j\), the incumbent contribution is at most \(4S+1\). Under the almost-sure cap any promotion generates at most \(C_*\) entries in conditional expectation, by the same bound on future switches from every pair boundary. Since (2) includes the branch \(\lambda=1\), both stages obey \(A_{j+1}\le b_j^2 A_j^2/D\). Hence \(X_{j+1}\le X_j/2\) and \(S=O_{K,Q}(1)\) on the target class.

For any finite r let \(\lambda=1-1/r,\ U=e^{W_\lambda}\). Each level is entered at most once per epoch plus returns from incumbency. Hence \(\mathbb EN_j=O_{K,Q}(1)\) for every level, and \(\sum_{j\le k}X_j=O_{K,Q}(H^{1/5}\log B)=o(H)\). At later transitions a promotion generates at most \(1+d\) entries in its epoch, pathwise. Let \(q_j=\|V_j\|_r\) for the variance sum over pairs beginning with this challenger at j. The square estimate, then Hölder on entry, give at most \(q_j(\mathbb E N_j)^\lambda/(A_j b_j^2)\) expected promotions. Therefore
\[
 X_{j+1}\le\frac{1+d}{D M^2}U^{1-\lambda}q_j X_j^\lambda
 \quad (j\ge k),\qquad
 \frac S U\le o(1)+\frac{(1+d)Q}{D M^2}(S/U)^\lambda .
\]
Here \(\sum q_j^r\le Q^r\) and the initial term is uniform since \(U\ge H\). For \(r=1\) use exponent zero as a factor one. Since \(x^\lambda\le1+x\), \(S/U=o(1)\) uniformly. The remaining \(O(M)\) cost is \(o(H)\), so all auxiliary constraints hold together. This proves (1). It does not certify the practical performance of the asymptotic schedule.
