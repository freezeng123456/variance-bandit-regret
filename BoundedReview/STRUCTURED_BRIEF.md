# When can one probe rule out several alternatives?

**Question.** Find the exact leading exploration cost on a fixed candidate cloud with a known joint constraint on its means. A Matérn norm ball on distinct sites in [Kim, Sanz-Alonso and Yang](https://arxiv.org/pdf/2210.10962#page=22) motivates the ellipsoid case. The noise model is our extension.

**Assumptions.** Independent time vectors in \([0,1]^K\), fixed means, changing laws, one coordinate observed per time. K and a positive cap on the sum of maximum variances are fixed. The compact convex mean class contains a constant vector in its interior.

**Evidence.** The unstructured proof prices each revisit at one unit of information on the \(\log\log t\) scale. A probe in several change sets can pay each of them at once. For three pair constraints a cyclic [schedule](SCHEDULE.md) attains 2.383122 probes per unit, strictly between two static estimates.

**Obstacle.** A policy must infer the relevant constraints from noisy data, even at ties. The lower bound must force coverage throughout the horizon on the same trajectory.

**Decisive test.** Audit the matching proof, exhibit an actual kernel matrix with three pair constraints, and check whether static designs can attain the same regret.
