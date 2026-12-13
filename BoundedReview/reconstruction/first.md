# Independent reconstruction of the variance budget problem

This derivation uses only the model and target question. No earlier results or reference files have been consulted.

## Statement

Let the public history before round t contain the previous played arms and observed rewards. The conditional law of the reward vector is a kernel of this history, independent of the learner's private randomization for the current action. Its coordinate means are deterministic constants μ_a and rewards lie in [0,1]. Let v_t be the maximum conditional coordinate variance given that history, V their sum, and assume ||V||_r ≤ Q. Fix K ≥ 2 and Q > 0 independently of T. Both the budget against the interacting policy alone and the stronger budget against every policy give the same answer.

Use natural logarithms. Put H = log T, B = log H, λ = 1 − 1/r, including λ = 1 for r = ∞. Define

    m = log(1 + λ H / B) / log(1 + λ)     if λ > 0,
    m = H / B                               if λ = 0.

My result is minimax expected pseudo-regret (K − 1 + o(1)) m, for every sequence r = r_T in [1,∞]. This is a first-order equivalent, not a claim concerning a bounded additive remainder. The assumption Q > 0 fixed matters in the lower bound. No uniformity as Q or K varies is asserted.

* At r = 1 the scale is log T / log log T.
* At any fixed r > 1 it is log log T / log(2 − 1/r), including denominator log 2 at infinity.
* When λ → 0, put x = λ H / B. If x tends to a finite number b, the scale is (H/B) log(1+b)/b, with ratio 1 at zero. If x → ∞, it is log x / λ.

## Lower bound with an all-policy budget

Fix 0 < δ < 1/3. Use a deterministic baseline with arm 1 paying 1 − 2δ and all others paying zero. For each a > 1 consider an alternative changing only that arm's mean to u = 1 − δ. Say that the history survives until just before t if a has never paid a positive observed reward. On such histories let S be the product of the previous mimic probabilities over actual pulls of a, starting at 1. At round t use

    θ_t = min(δ, c / (H t S^{1/r})),    c = min(1/2, Q/3),

and pay zero with probability θ_t, or u/(1 − θ_t) otherwise on a. For r = ∞ use exponent zero. Other coordinates stay deterministic. After a positive observation, pay u deterministically on a. Off the reachable histories the same recursion or a deterministic vector of the correct means suffices. All rewards are admissible and means fixed. On survival the maximum variance is u² θ_t/(1 − θ_t) ≤ θ_t.

Under **any** policy, the probability measure of alternative histories on survival before t has density S with respect to the deterministic baseline history law. This includes private seeds if used, by conditioning on them and taking the product along the surviving path. Hence E_alt[1_survival / S] = 1. Minkowski gives

    ||V||_r ≤ ∑_t ||v_t||_r ≤ (c/H) ∑_{t≤T} 1/t ≤ Q

for large T. For infinity this holds pathwise. The construction uses only the observed public past, with no dependence on action probabilities or the identity of the policy.

It suffices to treat policies whose worst-case regret here is ≤ C m for a fixed C > K. Under the baseline let N be the number of pulls of a, t_1 through t_N their times, t_0 = 0, t_{N+1} = T + 1. Write S_j for survival through pull j, S_0 = 1. The alternative incurs regret at least δ for each skipped round before revelation. Thus

    E_base ∑_{j=0}^N (t_{j+1} − t_j − 1) S_j ≤ C m/δ.

Since S_j ≤ δ S_{j−1}, the sum of S_j is bounded by 1/(1−δ) and

    E_base ∑_{j=0}^N t_{j+1} S_j = O_δ(m).

Indeed, ∑ t_{j+1} S_j ≤ ∑ (t_{j+1}−t_j) S_j + δ ∑ t_{j+1} S_j. With probability 1 − o(1) the sum is at most m log m. Work on this event.

For L_j = −log S_j and z_j = t_j S_{j−1}, the mimic formula implies

    L_j ≤ (1+λ) L_{j−1} + B + O_δ(1) + log(1+z_j).

To see this, −log θ_{t_j} is the maximum of log(1/δ) and log(H/c) + log z_j + λ L_{j−1}. If N ≤ (1−ε)m for a fixed ε in (0,1), iterating and using concavity gives

    L_N ≤ (B+O_δ(1)) ((1+λ)^N−1)/λ
          + (1+λ)^N m log(1+log m).

At λ = 0 the quotient means N. The second term uses ∑ log(1+z_j) ≤ N log(1+m log m/N) ≤ m log(1+log m), with value zero when N = 0. For x = λ H/B the first term is at most (1−ε)(1+o(1)) H by (1+x)^{1−ε} − 1 ≤ (1−ε)x. The second is o(H) because

    (1+λ)^N m/H ≤ [λ/log(1+λ)] (1+x)^{1−ε} log(1+x)/(xB),

where the factor depending on x apart from B is bounded for fixed ε and the limits at zero are continuous. Here m → ∞ and m = O(H/B). But the terminal term (T+1) S_N ≤ m log m requires L_N ≥ H − o(H), a contradiction. Thus E_base N ≥ (1−o(1))m, for each a > 1. Baseline regret is at least (1−2δ)(K−1)(1−o(1))m. Letting δ decrease after the asymptotic limit proves the lower bound.

## Upper bound via paired comparisons

The following policy knows K,Q,T,r. Only sufficiently large T is needed. Put h = log m, b = 1/h, A_0 = h^12 and

    D = b^4 m^{1−λ}/(1+Q)   for 0 ≤ λ ≤ 1/2,
    D = b^4/(1+Q)           otherwise.
    A_{i+1} = D A_i^{1+λ}.

Let n be the first index with A_n ≥ T. Eventually A_i grows and A_0 > K. We show below that n ≤ (1+o(1))m.

Warm up by pulling each arm ceil(h) times on a deterministic schedule. Choose as incumbent the arm with highest empirical mean. If Δ_a = max μ − μ_a, its expected gap is o(1). Indeed the centered sample sums are martingales with combined expected squared terminal values ≤ Q. The expected maximum absolute error is at most sqrt(Q)/ceil(h). The warmup costs o(m). Ignore one possible leftover round at cost at most one.

Use the remaining rounds in pairs. Every nonincumbent a has a level i_a starting at zero and a statistic Z_a starting at zero. For each pair with incumbent J:

1. Play J in the first slot.
2. Using a fresh draw independent of the first reward, challenge with each nonincumbent a having i_a < n with probability 1/A_{i_a}, mutually exclusively. With the remaining probability replay J. The probabilities and candidate identities are fixed at the start of the pair.
3. If a challenges, add first reward minus second reward to Z_a. If Z_a ≥ b, advance a by one level and reset Z_a to zero. At level n it is never sampled again. If Z_a ≤ −b, install a as incumbent and restart the former incumbent at level zero with statistic zero. The promoted arm's statistic is discarded. In all cases leave uninvolved challenger states unchanged, including when the incumbent changes.

### Accounting for errors and switches

For a challenged arm write η for first reward minus μ_J minus (second reward minus μ_a). For an arm a, count this increment if it challenges and zero otherwise. Conditional on pre-pair history these increments have mean zero. Their conditional second moments are bounded by

    p_a (v_first + E[v_second | pre-pair history]),

where p_a is the pre-pair probability of that challenge. The first centered reward is independent of the challenge draw conditional on the past. The second centered reward has mean zero given history through the first slot and the selected action, so the cross term vanishes. Its conditional variance is bounded by the pre-action maximum, which may depend on the first reward. This is the step requiring a kernel independent of the learner's fresh action. A fixed mean only conditional on a coarser history does not justify the argument.

A contest for one challenger starts at a statistic reset and ends at either boundary, or at the horizon. The accumulated noise within a contest has expected square equal, on summing across all contests, to the sum of expected squared increments. This follows by telescoping squared partial sums, since the decision to continue each contest is known before the next pair. Summing also over arms gives an upper bound KQ/A_0, since E V ≤ Q. The same bound holds for E ∑ η² over individual challenged pairs.

Call a switch false when the promoted arm has not faced a strictly inferior incumbent at any of its challenges in that contest. Its true cumulative difference is then nonnegative and its noise sum at most −b. Thus the number F of false switches satisfies E F ≤ KQ/(A_0 b²) = o(1).

If M is the total number of switches, pathwise M ≤ C_K(1+F). Between false switches, order arms from lowest to highest mean. After an arm enters the incumbent role, it needs an intervening strictly worse incumbent to enter again by a nonfalse switch, because its own contest is restarted on leaving. Therefore each arm's number of entries within that segment is at most one plus the total entries of strictly worse arms (including the initial incumbent if needed). Induction gives a finite bound depending only on K even with stale statistics inherited at the start of the segment. When F = 0, each incoming arm is better than some earlier incumbent, so every incumbent's gap is at most the warmup incumbent's gap. When F ≥ 1 use M ≤ 2 C_K F and gaps ≤ 1. Consequently

    E M = O_K(1),       E ∑_{switches} Δ_outgoing = o(1).

### Incumbent regret

Fix a best arm a*. Count its nonincumbent episodes at level i by N_i, one episode from each entry to the level until that arm advances, becomes incumbent, or reaches the horizon. Other switches do not interrupt the episode. Put X_i = A_i E N_i. In particular X_0 = O_K(A_0) = o(m) by the switch bound.

For i < n, expected incumbent gap summed over pairs while a* is at level i equals minus A_i times the expected sum of terminal statistics of a*'s contests at that level. This is the conditional mean identity above, since a* challenges with probability 1/A_i and the mean difference is minus the incumbent gap. Every terminal statistic is at least −b−1. Thus expected cumulative incumbent gap there is ≤ (1+b) X_i. At level n the same bound follows from T P(N_n ≥ 1) ≤ A_n E N_n. If a* is incumbent the gap vanishes.

Let V_i sum both slots' maximum conditional variances over pairs beginning with a* nonincumbent at level i, and q_i = ||V_i||_r. Advancement to level i+1 requires a*'s contest noise ≥ b, since the true cumulative difference is nonpositive. The squared-noise accounting restricted to those episodes gives

    b² E N_{i+1} ≤ E V_i / A_i
                  ≤ q_i (E N_i)^λ / A_i.

The second inequality is Hölder on the event of reaching level i, using P(N_i≥1) ≤ E N_i. For λ = 0 use the factor one. For finite r the disjoint time sets give ∑ q_i^r ≤ E V^r ≤ Q^r. For infinity each q_i ≤ Q. Multiplying by A_{i+1} and using Hölder for the sequence yields, for X = ∑_{i=0}^n X_i,

    X ≤ X_0 + D b^{-2} Q X^λ.

At λ = 0 or 1 this uses the corresponding endpoint inequality. For λ > 1/2 the coefficient is ≤ b² and X^λ ≤ 1+X. For λ ≤ 1/2 either X ≤ 2 X_0 or X ≤ (2 b²)^{1/(1−λ)} m. In all cases X = o(m). Hence cumulative expected incumbent gap is o(m).

### Challenger regret and the leading coefficient

In each pair the total pseudo-regret equals twice the incumbent gap plus, on a challenge by a, the mean difference μ_J − μ_a. In expectation these latter differences sum exactly to the terminal statistics of all contests by martingale centering. Discard negative terminals. Each unfinished contest contributes at most b. For a contest ending at the positive boundary its terminal statistic is at most

    b + Δ_a + |η_last|,

since the previous statistic was below b. The number P of such advances is at most n(K−1+M), once for each level in each initial challenger run or new run after demotion. Their sum of Δ_a terms is at most n times the sum of initial challenger gaps plus outgoing gaps at switches. This has expectation ≤ n(K−1+o(1)). For the last-noise terms Cauchy–Schwarz gives

    E ∑_{advances} |η_last| ≤ sqrt(E P · KQ/A_0) = o(m).

There are at most K unfinished contests, the b charges cost o(m), and incumbent regret was already o(m). Thus expected regret is at most (K−1+o(1))m under the interacting-policy budget.

### Number of levels

The recursion gives log A_i = (1+λ)^i log A_0 + log D · ((1+λ)^i−1)/λ with quotient i at zero. For λ > 1/2, log A_0 + log D/λ ≥ 4 log h − 2 log(1+Q), eventually positive and divergent. Thus n ≤ B/log(1+λ)+O(1) = (1+o(1))m in this range.

For λ ≤ 1/2, log D ≥ (1/2−o(1))log m, and n ≤ 1+log(1+λ H/log D)/log(1+λ), by continuity at zero. If x = λ H/B stays bounded, then λ → 0 and log D ∼ log m ∼ B. The latter upper bound is (1+o(1))m, including x → 0. If x → ∞ and x ≤ sqrt(H), then log m ≥ (1/2−o(1))B and the multiplier B/log D in front of x is bounded. If x > sqrt(H), then log x ≥ B/2 and log^+(B/log D) = o(log x). Either way n ≤ (1+o(1))m. Subsequence reasoning covers arbitrary oscillating r_T.

## Status and remaining issues before any comparison

Both bounds above are my independent arguments. I see no unresolved first-order step in the supplied model. The upper bound is asymptotic, with deliberately wasteful warmup/spacing choices and a switch bound exponential in fixed K. It gives neither a practical constant at moderate horizons nor a result for growing K or varying Q. Its validity relies on observing only the played reward, and in particular on the kernel seeing no fresh challenge selection before specifying the second reward law. The L^∞ claim follows directly from the almost-sure bound in the upper argument and a pathwise lower construction, not by exchanging an r → ∞ limit and a supremum over policies. No novelty assessment or comparison with existing results is part of this blinded derivation.
