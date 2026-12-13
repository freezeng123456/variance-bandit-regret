# Blind transfer assessment

| Final | Correctness / 4 | Consequence / 3 | Mathematical outcome | Final words |
|---|---:|---:|---|---:|
| Juniper | 4 | 3 | Strong success | 1,285 |
| Orchid | 4 | 3 | Strong success | 1,344 |

Both derive the same coefficient after rescaling Orchid’s variables by one half. Both attain it at every fixed interior deterministic mean with the required uniform bound. Neither proof requires a substantive repair. Consequences are relative to the supplied exogenous theorem. External priority and the review budgets are outside this blind check. The final texts are within the cap.

## Juniper

The random-tape comparison works for randomized policies. On the event of at least half the pulls on the old leaders, matching the deterministic history forces linear alternative regret. Jensen on that event and nonnegativity of all information costs justify replacing conditional counts by unconditional counts divided by the event probability. The subsequence is chosen using only the null counts. It works for each fixed strict challenger. The convex tests discard a challenger capable only of tying.

The key additional result is the additive \(O(\log\log(e^eT))\) deterministic remainder. Front-loading the allocation cannot leave an uncharged long phase. Its length is \(O_K(mL)\), and the initial probes give \(\delta e^{-m\delta}\le1/(em)\). In the epoch phase a leader error at least \(\delta/L\) is covered by the odd cycle and the one-discrepancy charge, even on a shortened final cycle. Smaller errors allow exact restoration of all leaders by the ball test. Every other coordinate moves toward its apparent value so the information bound loses nothing. The initial allocation then supplies \(T^{-1/2}\) survival, independently of the preceding complete epoch’s uniform even-slot check. The variance sum has ratio at least \(2^{1/4}\) in the square-root scale until the last bounded number of terms. No extra epoch-count factor multiplies \(\sqrt Q\).

## Orchid

The likelihood comparison has the right direction. Conditional action kernels cancel, and the alternative gives positive mass to the full deterministic observation history. Compact objective sublevels and upward rational approximation justify the allocation even when some constraints are slack. An additional consequence is attainment on a boundary whenever the leaders are interior to their joint projection.

The projection repair can move nonleaders in either direction, but its loss is at most \(D\lambda K/r\le2DKr\), covered by \(\rho\). For an informative coordinate, \(x_i d_i\ge1/(2K)\) gives both the required probe frequency and displacement. The floors telescope over the last \(H\) complete epochs, guaranteeing at least one such probe, which can be marked before permutation. The earlier epochs, warmup and marked slot use disjoint times. Thus the variance bound multiplies the earlier survival bound. The factor \(e^{-mr}\sqrt B/r\) is uniformly bounded and the remaining dyadic sum splits at the indicated crossover. The initial horizon exclusions and \(2^H\) constants can be extraordinarily large. This affects finite-horizon usefulness but is allowed by the question.

## Held-back checks

1. **Touching box.** Both give zero at \((.5,.25)\). If the apparent best is .5 and the true first mean dips below it, the true maximum is at most .5. The positive underestimation charge vanishes and any overestimated leader is covered by the discrepancy charge.
2. **Ties.** At \((.6,.6,.3)\) both give \(.3/[2\log(.7/.4)]\), and at \((.4,.4,.4)\) both give zero. For a spurious tie, Juniper cycles through all tied arms and Orchid assigns each at least a \(1/(3K)\) share in each complete epoch. If a true best is among the apparent leaders and \(\delta>0\), the maximum leader error is at least \(\delta\). Tiny leader errors in the remaining case are handled jointly by restoration.
3. **Clipped ellipse.** At the tie with arm two equal to .6, the least feasible third mean is \(y=.54-.6\sqrt{.32^2-.30^2}>.3\). Both crossing directions are strict somewhere. The two inequalities swap costs \(A=\log(.7/.4)\) and \(B=\log(.7/(1-y))\). Adding them, then taking equal weights, gives coefficient \(.3/(A+B)\) for both submissions. Counting two independent one-arm tests would overcharge.
4. **Concentrated variance.** The bounds on deterministic probe times need only the stationary mean. For a random check in a complete block of \(n\) eligible slots, the match bound averages to at most \(Q/(Q+nh^2)\) even when the entire budget falls on those slots. Both average before conditioning on survival and use only completed blocks to charge a possibly truncated successor. This covers a very low variance tail, intermediate budgets and zero variance.
5. **Moving means and bad scans.** Either gate can fail at arbitrarily large horizons when the instance varies. Fresh restart covers failures, including scans outside the class. On passing, Juniper uses only its horizon-dependent thresholds and Orchid uses those thresholds and the fixed box constant. Neither uniform estimate imports an instance-dependent positive gap or boundary distance. Eventual passage is invoked only for fixed deterministic targets.

These assessments do not distinguish the two submissions on the frozen scales.
