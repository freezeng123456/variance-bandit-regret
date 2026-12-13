# Independent check of the moment transition

**Question.** How much does an upper bound on the moments of total predictive variance buy in noisy finite-site optimization?

**Assumptions.** K and Q are fixed and positive, \(K\ge2\). A public-history kernel chooses a bounded vector independently of current private randomization, with fixed conditional means. The sum of maximum conditional variances has \(L^r\) norm at most Q under play. Consider also the constraint under all policies. The horizon and r are supplied.

**Evidence.** The [locked argument](../MOMENTS.md) predicts a change from \(\log T/\log\log T\) under an average cap to \(\log\log T\) under an almost sure cap. The [lower construction](../MOMENT_LOWER.md) spends variance on unlikely histories. The [practical trial](../practical/README.md) addresses a different question.

**Obstacle.** Independent derivations must recover the leading constant through the crossover. Conditional error bounds must survive adaptive scheduling and private randomization without treating expected budgets as pathwise bounds.

**Next test.** Two fresh theorists receive only the model. A third tries to refute the claim before checking its proof. Record discrepancies before reconciliation. A cheaper admissible policy, a more expensive legal pair of laws, or an unrepairable conditioning step would change the conclusion.
