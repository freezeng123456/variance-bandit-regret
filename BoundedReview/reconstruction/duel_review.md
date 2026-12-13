# Independent stress test of the paired-comparison reconstruction

I read only `outputs/BoundedReview/reconstruction/first.md`. I find no gap in the stated first-order equivalent for fixed K ≥ 2, fixed Q > 0 and arbitrary deterministic sequences r_T ∈ [1,∞]. The proof works with the moment bound solely under the policy being evaluated. The lower family even satisfies it against every nonanticipating policy. No priority or finite-horizon comparison is claimed here.

## Where the conditioning matters

Write F for the public history before a pair and G for the extension through the first slot. Incumbent J, active levels and challenge probabilities p_a are F-measurable. Draw the second action freshly at G, with P(I=a | G)=p_a for each challenger. Let U be the centered first reward and W the centered second reward, centered using the played arms. By the kernel condition E[W | G,I]=0 and E[W² | G,I] ≤ v₂, with v₂ measurable at G. For any active a and ξ_a=1{I=a}(U−W),

    E[ξ_a | F] = 0,
    E[ξ_a² | F] ≤ p_a E[U² + v₂ | F] ≤ p_a (v₁ + E[v₂ | F]).

The cross term cancels at (G,I). Conditioning on G also factors out p_a from the U² term. No assumption on dependence of v₂ on U is needed. Replay and inactive challengers contribute zero. Pre-pair scores, current contest noise sums and restrictions to particular levels are all F-measurable. This avoids conditioning the estimate on the future event of promotion, or assuming that the conditional law after a promotion has the original variance budget.

The crucial assumption is that the conditional reward kernel after the first slot does not see the second draw. Merely fixing means and coordinate variances before the action without conditional independence would not imply the displayed estimate. For example a fair, action-correlated binary vector (1{I=1},1{I=2}) with I fair gives both prior means 1/2 but the played reward is always 1. That example lies outside the model.

## Survival lower bound

The lower construction can explicitly choose fresh environmental coins independent of a complete private policy seed. Fixing that seed makes the baseline path deterministic, and survival forces the same action and observation prefix. The conditional mass of that prefix on survival equals exactly the product S of earlier mimic probabilities at pulls of a. This proves E_alt[1_survival/S]=1 after averaging the seed, for every policy, including ones that almost never pull a. One never conditions an arbitrary allowed kernel on the seed in this argument. The kernel here was constructed with the stronger independence property.

For finite r the identity gives E_alt[v_t^r] ≤ (c/(Ht))^r. Minkowski costs at most c(1+1/H). For r=∞ the pointwise bound v_t ≤ c/(Ht) holds even on an unrealistically long survival path. In particular, at r=1 the high cost of late survival is paid in expectation. There is no conversion of an expected budget to a pathwise one.

On a baseline path put W₀=∑_{j=0}^N t_{j+1}S_j. The skipped-round count weighted by survival is W₀−∑_{j=1}^N t_j S_j−∑_{j=0}^N S_j, at least (1−δ)W₀−1/(1−δ). A worst-case O(m) policy thus has W₀ ≤ m log m with probability 1−O(1/log m). This includes the terminal term (T+1)S_N. At pull j, t_j S_{j−1}^{1/r}=z_j exp(λL_{j−1}), confirming the sign and exponent in the reconstruction. If N≤(1−ε)m, the Jensen remainder divided by H is bounded by

    [λ/log(1+λ)] [(1+x)^{1−ε} log(1+x)/x] log(1+log m)/B,

where x=λH/B. The first two factors are bounded for fixed ε, with continuous endpoint values 1 at zero. Concavity gives log(1+H/B) ≤ m ≤ 2H/B, so the last factor is o(1) uniformly. The other term is ≤ (1−ε)(1+O(1/B)) by concavity. This contradicts L_N ≥ H−log(m log m) on the event above. The proof separately applies to each a against the same baseline. Fixed δ tends to zero only after the horizon limit.

## Stale scores and switch count

For each arm keep a book-keeping sum R of the ξ increments in its current contest, including through changes of the other arms' roles. On a terminal pair credit (R+ξ)² before resetting R. Otherwise retain R+ξ. Including the final unfinished contest, total credited squares have expectation ∑ E ξ² because the change in the credited sum plus live squares is 2Rξ+ξ² and R is predictable. This works equally with a restriction to one arm at one level. Summing over arms bounds expected credited squares by KQ/A₀, since E V ≤ Q on the realized policy. A false promotion costs at least b² in this account. Thus E F_false ≤ KQ/(A₀ b²).

List the incumbents starting with the warmup winner and adding one entry per switch. Cut immediately before every false promotion. Within each segment sort all arms worst first, breaking ties arbitrarily. Between consecutive entries of arm k, the contest responsible for the later promotion began after the earlier entry, because demotion resets that arm. It must contain a challenge against a strictly worse incumbent. That incumbent occurs strictly between the two entries and these intervening index intervals are disjoint for each fixed k. Hence c_k ≤ 1+∑_{j<k} c_j for the segment entry counts. This imposes no condition on the first entry of an arm, which may carry a stale score from an earlier segment. Summing the recursion gives

    M+1 ≤ (2^K−1)(1+F_false).

With no false promotions each incoming mean exceeds at least one earlier incumbent mean, hence by induction is at least the warmup winner's mean. With a false promotion use 1+F_false ≤ 2 F_false. The resulting outgoing gap sum is bounded by (2^K−1)(Δ_warm + 2 F_false). Warmup uses deterministic pulls. Martingale orthogonality bounds E Δ_warm ≤ 2 sqrt(Q)/ceil(h), giving o(1) for the expected outgoing gap sum. Pointwise monotonicity of consecutive incumbent means is unnecessary.

## Episode recursion and leading coefficient

Count episodes at the best arm's level i even if the last pair leaves zero slots at a newly reached level, or simply upper bound the number of next episodes by the number of advances. All upward exits require contest noise ≥ b, since all true increments are nonpositive. With V_i summing realized predictable slot variances over pairs starting at that level, the restricted square identity gives

    b² E N_{i+1} ≤ E V_i/A_i ≤ ||V_i||_r (E N_i)^λ/A_i.

The second step uses only V_i=0 when N_i=0. At r=1 omit the factor, even for an empty level. At r=∞ use Q P(N_i≥1). Since the pair sets are disjoint, ∑ ||V_i||_r^r ≤ E V^r for finite r. Thus X=∑ A_i E N_i ≤ X₀ + D b^−2 Q X^λ, with X₀=O_K(A₀) by the switch count. Sequence Hölder becomes summation of expected variances at r=1 and a maximum times ∑ X_i at infinity. Neither argument asks for a bound under a counterfactual policy. The coefficient for λ>1/2 is ≤ b² and X^λ ≤ 1+X. For λ≤1/2, either X≤2X₀ or X/m ≤ (2b²)^{1/(1−λ)} ≤ 2b² eventually. Thus X=o(m) uniformly.

While the best arm is active, the expected increment of its score at level i is −Δ_J/A_i. Summing the signed terminal scores there charges at most (1+b)A_i E N_i to incumbent gaps. At the dormant level T P(N_n≥1) ≤ A_n E N_n. The pair regret decomposition charges twice these gaps, still o(m). For challenger regret, the expected sum of all signed increments equals the expected sum of all terminal scores, with unfinished scores included. Dropping negative terminals is an upper bound. The last true increment on a positive exit is ≤ Δ_a even when J just changed. Each challenger run has at most n positive exits, and only demotions add runs. Consequently the gap charge is at most n(K−1+o(1)) in expectation, including the outgoing gap bound. The last-noise charge uses the total unconditional ∑ E ξ² bound and Cauchy–Schwarz, which is valid even though the exit pair is selected by its realized increment.

## Singular scales

For λ>1/2, D A₀^λ ≥ h²/(1+Q) eventually, and log A₀ + (log D)/λ ≥ 4 log h−2 log(1+Q). This yields n≤B/log(1+λ)+O(1) with log(1+x)=B−log B+O(1). For λ≤1/2, log D≥(1/2−o(1))log m. When x is bounded, log D∼B, so log(1+xB/log D)/log(1+x) tends to 1 even as x→0, with the usual continuous interpretation. At exactly λ=0 the bound is n≤1+H/log D. For unbounded x tending to infinity below sqrt(H), m≥(H/B) log(1+x)/x gives log m≥B/2−o(B). Above sqrt(H), log x≥B/2 dominates log⁺(B/log D)≤log B eventually. Thus n≤(1+o(1))m across the transition.

These checks preserve the leading factor K−1. They give no useful finite-horizon guarantee for the proposed tuning. In particular (log m)^12=o(m) has an extremely late crossover, and the switch bound is exponential in K.
