# Constant means and changing laws

No match for the proposed crossover surfaced in the primary papers checked on 12 December 2026. This search does not establish priority.

- [Zhang, §2 and Theorem 4.1, Eqs. 13–15](https://arxiv.org/pdf/2610.26116#page=7) covers this exact model at B = 0. For F = min(T, K + √(KQ)), the expected minimax value lies between cF and C log(KT) F, with constant factors at Q = 0. When Q = K and T/K grows, the conjecture strengthens the lower bound by order log log(T/K). At Q ≤ K²/T the proposed correction vanishes.
- [Ito, Theorem 3, Eq. 6](https://proceedings.mlr.press/v134/ito21a/ito21a.pdf#page=4) already gives O(K log(eT) + √(KQ log(eT))) without Q. Use constant mean losses as reference. The expected squared residual on played arms sums to at most Q.
- [Wei, Hong and Lu, Eq. 1 and Theorem 3.1](https://proceedings.neurips.cc/paper_files/paper/2016/file/405e28906322882c5be9b4b27f4c35fd-Paper.pdf#page=3) sum variances across arms and include the initial mean vector in drift. [Ito, Tsuchiya and Honda, Theorem 1](https://arxiv.org/pdf/2206.06810#page=3) use i.i.d. draws for their gap bound. [Variance-aware MOSS, Theorem 1](https://openreview.net/attachment?id=xnF9pViAZw&name=pdf#page=4) assumes known armwise sub-Gaussian proxies.

The [recent log log T result on batched bandits](https://arxiv.org/pdf/2603.13742#page=1) concerns the number of batches.

**Unknown Q.** [Standard change of measure](https://arxiv.org/pdf/1602.07182#page=6) already obstructs exact adaptation. Under deterministic (¼,0,…,0), let $n_i$ be expected pulls of zero arm i. Replacing it by Bernoulli(½) costs at least $(T-n_i)2^{-n_i}/4$ by coupling all-zero observations and Jensen. Thus O(√(KT)) on those alternatives forces Ω(K log(T/K)) on the null as T/K grows. Zhang’s changing-mean adaptation result addresses a separate question.
