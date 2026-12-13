# When site differences are small and observations can still be noisy

**Question.** How does a known average cap on predictive variance change the cost of optimizing a bounded Matérn function on a candidate cloud?

**Assumptions.** A fixed manifold and kernel, known sites, constant conditional mean function in a specified ball, observations in \([0,1]\), public-history kernels before fresh actions and a supplied bound Q on the expected sum of maximum conditional variances.

**Strongest evidence.** The [independent-law result](../CLOUD_UPPER.md) uses time independence. The [average-cap finite-arm result](../BUCKET.md) permits reactive laws. Small differences between the means leave the observation range unchanged. A single cluster may cost more than scaling the unit-range answer by its diameter predicts.

**Obstacle.** A method must avoid permanently eliminating a good site because it was noisy on a rare trajectory. The cost of checking the spatial approximations also has to fit the cumulative regret limit.

**Next test.** Match the one-scale lower bound by moving the clipping interval with the latest reading, including an unknown common offset. Then transfer that result to many scales or exhibit a cloud for which the one-scale prediction is too small.
