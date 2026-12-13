# Can the finite-arm tournament be simplified?

**Question.** Can one attain the proposed stationary minimax rate with a much simpler policy and constants usable in a finite search? This is the discrete decision problem underlying noisy selection on the candidate clouds in [Kim, Sanz-Alonso and Yang](https://arxiv.org/pdf/2210.10962#page=22).

**Assumptions.** Know K, T and a total budget Q capped at T/4. Time vectors in \([0,1]^K\) are independent with exogenously chosen distributions, fixed coordinate means, arbitrary within-round dependence and sum of per-round maximum variances at most Q. Observe only the chosen coordinate. Minimize expected cumulative mean gap.

**Evidence.** [Lower](../BanditLab/bounded/LOWER.md) and [upper](../BanditLab/bounded/TOURNAMENT.md) suggest order
\[
 \min\{T,\sqrt{KQ}+K(1+d)\},\quad
 d=[\log(1+\log_+(T/K))-\log(1+\log_+(K/Q))]_+
\]
with d zero at Q zero. [Zhang](https://arxiv.org/pdf/2610.26116#page=7) proves bounds up to a logarithm. The [independent objection test](SKEPTIC.md) found that conditioning on fresh priorities preserves the needed moment bounds.

**Obstacle.** The proof uses very large batches. A reduced version already lost to MOSS on stress cases. A lower cost requires controlling repeated tests, selective survival and aggregate variance simultaneously.

**Next decisive test.** Audit the proof independently, then compare one solo submission and a proposal with independent criticism on the same simplification problem and unseen tasks. Test the stated implementations separately from the theorems.
