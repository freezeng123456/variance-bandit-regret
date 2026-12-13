# Audit of the paired policy with a public history

The only reference used here is `outputs/BoundedReview/reconstruction/first.md`. The proposed simpler schedule works. It needs the horizon and moment order, with no budget input. Fix K ≥ 2 and Q > 0. Write H = log T, B = log H, λ = 1 − 1/r, and

    φ(u) = ((1+λ)^u − 1)/λ,        φ(u) = u if λ = 0,
    m = φ⁻¹(H/B),                  h = log m.

Use A₀ = √m, w = ⌈√m⌉ warmup pulls per arm, b = 1/h, D = m^(1−λ)/h³, Aᵢ₊₁ = D Aᵢ^(1+λ), n = min{i : Aᵢ ≥ T}. Keep the contests, switches and retirements in the reference unchanged. For all sufficiently large T uniformly in r, the minimax pseudo-regret R* and this policy's worst-case pseudo-regret R satisfy

    (K−1)m − O_{K,Q}(m log B/B) ≤ R* ≤ R
        ≤ (K−1)m + O_{K,Q}(m (1/h + log B/B)).

Since h ≥ log(B − log B), the upper remainder is also O_{K,Q}(m/log B) uniformly. Keeping the log B/B term matters for r = 1. These bounds certify first-order performance only. The sufficient thresholds below are large.

## Public information and the exact condition on actions

Let Fₜ₋₁ contain the past actions and their observed rewards. Suppose for each coordinate a that, on its selection, its conditional mean given Fₜ₋₁ and Aₜ = a is μₐ and its conditional centered second moment is at most vₜ, a nonnegative Fₜ₋₁-measurable variable. Assume ‖Σvₜ‖ᵣ ≤ Q on the resulting interaction. These conditions follow from the public conditional vector means, the maximum public conditional variance and conditional independence of the current vector and action given Fₜ₋₁. The weaker selected-coordinate moment conditions already suffice for the upper bound.

The policy must realize its specified action probabilities conditional on the **whole public history up to the action**. This is automatic when implemented as behavioral kernels with a fresh independent random draw at each second slot. In particular, given the history through the first reward, each eligible a has challenge probability pₐ = 1/Aᵢ, determined before the first slot. The identity of the second action determines the challenge or replay. All levels, statistics, episodes, switches and counts are therefore public, with deterministic tie breaking. Nothing has to be conditioned on a private seed or unobserved past coin. Earlier private randomness can affect a future reward law provided the stated public conditions survive.

Indeed let F and G be respectively the histories before and after the first slot, ξ₁ and ξ₂ the centered observed rewards, and Iₐ the indicator for a challenge by a. Then E[Iₐ | G] = pₐ and E[ξ₂ | G, A₂] = 0, where A₂ here means the second action. Thus

    E[Iₐ(ξ₁−ξ₂) | F] = 0,
    E[Iₐ(ξ₁−ξ₂)² | F] ≤ pₐ (v₁ + E[v₂ | F]).

For the first square condition on G, for the second condition on G and the action, then on G, and for the cross term use the second-slot conditional mean. The sum over arms of the expected squares is at most (K−1)Q/√m over the entire run. The same bound applies to the total expected squared terminal noise across contests, by telescoping the squares of public partial sums up to each reset, including unfinished contests. Restriction to best-arm contests at a given level is valid by the same argument. No conditional independence from old private random variables was used. The lower bound can choose an environment with genuinely independent fresh draws, so conditioning on policy seeds there is legitimate for that specific construction.

## Explicit level bound

Set g = (1−λ/2)h − 3 log h. The exact identity

    log Aᵢ = h/2 + g φ(i)

shows monotone growth for h ≥ 48, when g ≥ h/4. Also B − log B ≤ m ≤ H/(B log 2), by concavity of log and log(1+λ) ≥ λ log 2. Take B ≥ 128, h ≥ 48, and T sufficiently large for the warmup and probability sums to fit. Put x = λ H/B and s = log(1+x). With the continuous limit at zero,

    n/m ≤ 1/m + log(1+x B/g)/s
        = 1/m + 1 + log(1+(B/g−1)(1−exp(−s)))/s.

If s ≤ B/2 then λ ≤ B exp(−B/2), h ≤ B and h ≥ B − log B − s, using m ≥ (H/B)s/(exp(s)−1). Consequently g ≥ B − 4 log B − s − 1 ≥ B/4. The last term above is at most 4(4 log B+s+1) min(1,1/s)/B. For s > B/2 it is at most 2 log B/B since g ≥ 1. Thus

    n ≤ m (1 + 20 log B/B).

At λ = 0 the ratio in the first line is B/g. At λ = 1 the negative log D is absorbed by the initial spacing in g, with no separate regime.

## Explicit cost bound

The following quantities give one conservative numerical upper bound.

    C = 2^K − 1,   L = (K−1)Q/√m,   f = L h²,
    a = C(1+f)/√m,   q = Q/h,   P̄ = K−1 + C(1+f).

When a+q < 1 and the previous size conditions hold,

    R ≤ K w + 1 + 2(1+b)m(a+q)
          + n[K−1 + 2C(√Q/w + f)] + b(n P̄ + K) + √(n P̄ L).

To verify this bound, let F₀ be the number of false switches as defined in the reference and M the total switches. Each false switch spends squared terminal noise at least b², so E F₀ ≤ f. Split the list of incumbents at each false switch, starting a fresh segment with the incoming incumbent. Each segment has length at most C. In order of nondecreasing means the j-th arm appears at most once plus the total appearances of strictly worse arms, since between two appearances in a segment it must have faced a strictly worse incumbent after its last demotion. Thus M+1 ≤ C(1+F₀). If F₀ = 0 all incumbent gaps are bounded by the warmup incumbent's gap, whose expectation is at most 2√Q/w by the public martingale second-moment bound. Otherwise M ≤ 2C F₀. This gives E Σ_switches Δ_outgoing ≤ 2C(√Q/w + f).

For a fixed best arm let Nᵢ count its nonincumbent episodes at level i and X = Σ Aᵢ E Nᵢ, including the retired level. The initial term is at most √m C(1+f). At each active level the expected sum of incumbent gaps over those pairs is at most (1+b) Aᵢ E Nᵢ by centering the terminal statistics, each at least −1−b. At level n use T P(Nₙ ≥ 1) ≤ Aₙ E Nₙ. The squared-noise argument and Hölder on level visitation give

    b² E Nᵢ₊₁ ≤ ‖Vᵢ‖ᵣ (E Nᵢ)^λ / Aᵢ,

where Vᵢ collects the two-slot variance bounds on pairs at that level. The time sets are disjoint, so the ℓᵣ norm of (‖Vᵢ‖ᵣ) is at most Q, also for the supremum norm. Multiplication by Aᵢ₊₁ and sequence Hölder give for Y = X/m

    Y ≤ a + q Y^λ.

At λ = 0 use the factor 1 and at λ = 1 use the linear bound directly. If a+q < 1, Y ≥ 1 is impossible because then Y ≤ a + qY < Y. Hence Y ≤ a+q.

The pair regret is twice the incumbent gap plus the challenged mean difference, if any. The sum of these differences in expectation equals the sum of terminal statistics in expectation. Each advance adds at most b plus the challenger's gap and the absolute final noise increment. The total number of advances has expectation at most n P̄. The gap charges in each run are at most n times its starting challenger's gap, including each demotion as a new run. Cauchy–Schwarz bounds the expected sum of final absolute increments by √(n P̄ L). Unfinished contests add at most Kb. Combining these inequalities proves the displayed bound. Since f = O_{K,Q}(h²/√m), the claimed uniform asymptotic remainder follows.

## Explicit lower remainder without a high-probability cutoff

Use the reference's all-policy construction with δ = 1/B, c = min(1/2,Q/3), d = log(1/c). On the survival path the mimic probability on the changed arm is min(δ,c/(Ht S^(1/r))), with S the product to date. The variance on survival is at most that probability. For finite r the public process 1_survival/S has expectation one by conditioning at each step on the public past and action. Minkowski bounds ‖V‖ᵣ by (c/H) Σ 1/t. For r = ∞ the same bound is pathwise. The deterministic baseline and these alternatives work against every policy. The independent-draw realization gives the usual likelihood transfer to baseline paths including private policy seeds.

It suffices to consider policies with worst-case regret at most C₀m, say C₀ = K+1. For each a > 1, on the baseline let N count its pulls, with times tⱼ and terminal t_{N+1} = T+1. Let Sⱼ be survival through j pulls, S₀ = 1, and G = Σ_{j=0}^N t_{j+1} Sⱼ ≥ 1. The alternative's skipped-round regret and Sⱼ ≤ δ S_{j−1} imply

    E G ≤ U = (C₀mB + 1/(1−δ))/(1−δ).

Indeed the expected sum of (t_{j+1}−tⱼ−1)Sⱼ is at most C₀m/δ with t₀ = 0, the sum of Sⱼ is at most 1/(1−δ) and Σ tⱼ Sⱼ ≤ δG. The log-survival recursion with zⱼ = tⱼ S_{j−1} reads

    −log Sⱼ ≤ (1+λ)(−log S_{j−1}) + B + d + log(1+zⱼ),

because log(1/δ) ≤ B. On N ≤ m, iterating and using Σ log(1+zⱼ) ≤ m log(1+G/m) yields

    H − log G ≤ −log S_N ≤ B φ(N) + (1+λ)^N m[d+log(1+G/m)].

Now H = B φ(m), and φ(m) − φ(N) = (1+λ)^N φ(m−N) ≥ (1+λ)^N (m−N) log 2. Applying Jensen directly, with a nonnegative right side also on N > m, gives

    E[(m−N)₊]/m ≤ e = [d + log(1+U/m) + (log U)/m]/(B log 2).

Hence R* ≥ (K−1)(1−2/B)m(1−e). This avoids any limit exchange in r or choice of a fixed slack before taking T large.

## Why contemporaneous independence alone can be ambiguous

If the interaction is defined by public behavioral kernels, the following example is excluded. If one specifies only a learner's marginal coin distribution and contemporaneous action/vector conditional independence, allowing the environment to anticipate a later coin, the guarantee can actually fail.

Take K = 2, means 1/2+Δ and 1/2 with Δ = min(1/8,√(Q/48)), deterministic warmup and b < Δ. A second-slot challenge occurs when a uniform coin U ≤ p = 1/Aᵢ. Use independent coins across pairs. In three consecutive stages target a false promotion of the worse arm and then two advances of the better challenger, at levels 0, 0, 1. Run each stage until the next challenge or for ⌈Aᵢ⌉ pairs, abandoning all manipulation on timeout. Use signs s = −1,+1,+1 respectively. In each active pair set the first incumbent reward to

    μ_J + s·2Δ             if U ≤ p,
    μ_J − s·2Δ p/(1−p)     otherwise.

Keep every other coordinate and the entire second vector deterministic at their means. This construction uses the upcoming second-slot coin in the first reward. The first action is publicly deterministic and the second vector is deterministic, so contemporaneous conditional independence holds. The first reward has the right public mean and variance 4Δ² p/(1−p) ≤ 8Δ²p for p ≤ 1/2. Therefore V ≤ 48Δ² ≤ Q pathwise. All rewards lie in [0,1].

With probability at least (1−exp(−1))³ all three stages succeed. On a challenge their differences are −Δ,+Δ,+Δ, so the worse arm is incumbent and the better arm is at level 2. Thereafter use deterministic rewards. Even the wait for the next challenge costs expected regret Ω_Q(A₂), since there is room for ⌊A₂⌋ further pairs and a constant chance of no challenge throughout them. Here A₂ = m^(5/2−λ²/2)/h^(6+3λ) ≥ m²/h⁹ ≫ m, while A₂ ≤ m^(5/2) ≪ T.

The first observation reveals whether the next coin will challenge. In particular P(challenge | history through the first reward) is zero or one instead of p. This is a failure of the specified behavioral kernel, not a counterexample under the ordinary causal policy model. It explains exactly why the public conditional action probabilities, or a genuinely fresh second draw, should be explicit.
