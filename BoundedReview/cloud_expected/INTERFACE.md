# Interface for a predictable-variance cloud policy

Minimize losses, write \(\mu_*=\min_i\mu_i, \Delta_i=\mu_i-\mu_*\). In the finite regime use \(K=N, b=B K^{-1/p}, L=H(T/K), q=Q/(Kb^2), D=H(Tb/\sqrt{KQ})\) and \(\sqrt{KQ}<Tb\). Use the width policy's settings \(a, c, \rho\) in WIDTH.md. For small noise \(a=b\) and for large noise \(a=\sqrt{Q/(KD)}\) if at most 1. The full-range branch is already covered by CLOUD_ADAPT when \(Tb\ge K\), otherwise use a single pass to b. At zero Q use one mask and a noiseless pass through all active sites.

The finite policy assumes a sequence of masks returning active set A, reference y and loss estimate F. Let \(G\ge0\) be an analytical charge per mask. On each completion require
\[
 |F-\mu_*|+\Delta_y+b\mathbf1_{*\notin A}\le Cb+G,
 \qquad b\mathbf1_{*\notin A}\le G,
 \qquad \Delta_i\mathbf1_{i\in A}\le Cb+G+Z_i .
\]
Use a fixed optimal star and nonnegative excesses \(Z_i\), one for each fixed i, with no maximum over i. For all masks together indexed by k let \(d_k\) bound the conditional expected number of finite-policy slots for which this mask is current, given history at completion. Sufficient cumulative assumptions are
\[
 \sum_k d_k\,\mathbb E G_k\lesssim R,\qquad
 \max_i\sum_k\mathbb E (G_k+Z_{ik})\lesssim a,\qquad
 fK\max_i\sum_k d_k\,\mathbb E Z_{ik}\lesssim R,
 \qquad f=a/(Tb).
\]
Here R denotes the entire target. Use zero terms for uncompleted masks. The second assumption is used for first-bucket charges, so more precisely its RHS can be \(R/(K[1+H(Tb/(Ka))/\log\rho])\). Interleaved rebuilds use the finite policy in every filler slot. Individual slots must be designated before drawing that finite policy's action coin. No independence across rebuilds or finite plays is required. Finite policy raw bucket memories persist across all rebuilds. For \(p>1\) I use the following sufficient implementation.

Set \(n_0=\lceil a/b\rceil, W_0=K n_0+Q/(n_0 b^2), W_k=W_0\rho^k\). Build mask 0 with previous-level reference for fillers. After mask k run \(\lceil W_k\rceil\) dedicated finite slots, then build the next mask using the current finite policy in filler slots. Thus \(d_k\lesssim W_{k+1}\) if pass k has conditional expected duration \(O(W_k)\) on entry. Each pass yields \(\mathbb E(G_k+Z_{ik})\lesssim Q_k/(W_k n_0 b)\) where \(Q_k\) is its expected variance spend and \(\sum_k Q_k\le Q\). Thus the three bounds hold with \(R\gtrsim \rho Q/a\). Initial pass costs \(O(W_0 b)\), further passes cost \(O(K a)\) per pass excluding fillers.

**Hidden probe estimator.** For M labels, nominal sample n and time scale \(W\ge Mn\), substage h starts with at most \(\lfloor M/16^h\rfloor\) unresolved labels. Use fresh groups of size \(m=n2^h\) each. At each slot assign probability \(m^2/(W n)\) to each unresolved position and the rest to a filler. Completed groups are returned as sample averages. Stop when at most \(\lfloor M/16^{h+1}\rfloor\) remain, discarding unfinished partial groups. Total probe probability fits. Conditional expected length is \(O(W2^{-h})\) by the minimum total probability while running and the bound on total probes. Each fixed label has probability at most \(16^{-h}\) to reach h by conditional exchangeability, so expected probes per label are \(O(n)\). The error squared of a given position, even chosen measurably on entry, is bounded in expectation by \(Q_{\rm stage}/(Wn)\). For each h drop acceptance, square the stopped centered partial sum divided by m, and use martingale isometry. Each squared noise debit has expected factor at most \(1/(Wn)\). Extend beyond the horizon with deterministic means for analysis. This remains valid conditional on entry with the corresponding conditional expected spend.
