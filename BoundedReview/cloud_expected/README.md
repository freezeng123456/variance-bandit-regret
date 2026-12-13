# Cumulative loss with adaptive variance on a Matérn cloud

**Result under review.** For known \(2\le N\le T\) sites and the worst cloud on a fixed smooth compact embedded m-manifold, the proposed expected cumulative regret order is
\[
 D+F+E+G .
\]
The objective is a Matérn RKHS function with fixed smoothness \(\nu>0\) and supplied \(0<B\le B_0\) for sufficiently small \(B_0\). Rewards in \([0,1]\) have fixed conditional means \(1/2+f(x)\) at every history. The current kernel can respond to the public past. It is unchanged when conditioning on past private coins, and independent of the fresh action and assignment coins given that past. The learner sees only the chosen reward, and knows Q bounding the expected sum of maximum predictive variances. An upper bound on the learner’s own paths suffices for the upper proofs. The lower examples obey the budget under every policy.

With \(p=m/\nu,\ b_j=B j^{-1/p},\ H(x)=1+\log_+x\) and \(J=N\) for \(p\ge1\), \(J=1\) otherwise, put
\[
\begin{aligned}
 D&=B N^{(1-1/p)_+},\\
 F&=\min\{TB,\sqrt{NQ},T B^{p/(p+2)}(Q/T^2)^{1/(p+2)}\},\\
 E&=\frac{J b_J H(T/J)}{\log(e+H(T/J)J b_J^2/Q)},\\
 G&=\min\{T b_N,\sqrt{NQ H(Tb_N/\sqrt{NQ})}, N H(Tb_N/N)\}.
\end{aligned}
\]
At \(Q=0\) retain only D. There are no leading-constant claims. If \(N\asymp T^\kappa,\ 0<\kappa<p/(p+1),\ Q=N\) with B fixed, G forces order \(N\sqrt{\log T}\). Knowing that all the candidate means are close gives less protection than rescaling the entire reward range.

## Evidence chain

* [Packing and testing lower bound](LOWER.md) · [Width-sensitive finite policy](WIDTH.md) · [Audit of both](AUDIT.md). The original reduction left a spatial transfer unresolved. The later arguments below address that gap. [Symmetric observations](SYMMETRY.md) are a separate proposed finite-arm exception.
* [Interface for the finite policy](INTERFACE.md). Each duration bound \(d_k\) is deterministic. For a random prospective bound keep it inside the expectation with its associated error. The spatial algorithms refresh approximations while preserving the underlying labels’ fixed means.
* [Rough case \(m>\nu\)](SPATIAL.md) and [audit](SPATIAL_AUDIT.md) charge the time an erroneous spatial mask remains active. [Critical case](CRITICAL.md) and [audit](CRITICAL_AUDIT.md) use local volume estimates to avoid an extra scale sum. [Smooth case \(m<\nu\)](SMOOTH.md) and [audit](SMOOTH_AUDIT.md) synchronize updates across levels. The last audit proves the required finite-policy estimate when the unweighted error per label is bounded by the larger admission scale.
* A shorter estimation lemma (archived path `../../QueryLab/SAMPLER.md`) supplies another way to implement a batch of hidden probes. The original proofs and audits are preserved separately.

This is a cumulative criterion applied to Yang’s candidate-site geometry. The best-queried criterion (archived path `../../QueryLab/README.md`) instead credits a single good visit. For context, [Kim, Sanz-Alonso and Yang §2](https://arxiv.org/pdf/2210.10962#page=4) analyze a Gaussian-process objective with independent observation noise. [Iwazaki and Takeno §6](https://arxiv.org/pdf/2502.06363#page=10), [Jia et al. §4](https://arxiv.org/pdf/2410.12713#page=8), and [Zhang §§2–4](https://arxiv.org/pdf/2610.26116#page=7) are related noise-dependent bandit references. Their assumptions and benchmarks need to be kept separate from an expected budget permitting noise to increase on rare histories. The [earlier independent-law analysis](../CLOUD_UPPER.md) has different guarantees.
