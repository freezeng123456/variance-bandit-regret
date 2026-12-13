# What survives a smaller measurement budget?

The upper proofs use group sizes too large for a practical run. Two authors independently chose how to reduce the constants in the exponential and Pareto tournaments. Both can be run with the analytical constants as a code-path check. These large-constant versions generally exhaust the available budget inside their first calibration. Scores in this experiment concern the smaller *heuristic* versions. There is no inference from finite runs to the minimax growth law.

## Comparisons

1. Compare the compact exponential tournament against the independently implemented compact Pareto tournament. This is the primary comparison. The refresh schedule, index offsets, verification calls and allocation rules differ together.
2. In the exponential method compare fixed priorities across the stages of one epoch against fresh priorities at each stage and against zero priority perturbation. This isolates the perturbation conditional on the trajectories each method produces. Each arm and stage has its own reproducible priority, generated independently of all slot randomization. Filler calls and stage lengths are unchanged in the rule.
3. Add a variance-blind MOSS policy, a policy that measures every arm exactly once then commits, and the usual uniform-random policy. These controls need no variance information. All policies are charged for every call, including probes. The main methods can use the true upper budget Q. Reward time vectors are independent over calendar time with stationary means. The new generator has an independent author with no access to the methods or their scores.

Use 96 objectives in six equally weighted families. Include two reward paths for each, horizons 2,048 and 8,192 and arm counts from 4 to 32. Compare histories on common tapes indexed by the **calendar round and label**, even after different decisions. In each run measure total true gap divided by T, without range normalization. Average these two path means within objective. Report the average, 90th percentile of path means, objective wins, ties and losses, the maximum loss and fraction of calls at a maximizer. Use a 95% percentile interval resampling 16 objectives within each of six families, paired, 20,000 draws, seed 513141. Differences below zero favor the first method. Save enough information for exact replay. Freeze code and this plan before inspecting the results. Report regressions and costs under the actual reduced constants.

The priority ablation is descriptive. Choosing a practical direction after inspecting these comparisons requires an independent subsequent panel. The experiment compares policies produced by the research process. Its results cannot identify an effect of the number of agents.

