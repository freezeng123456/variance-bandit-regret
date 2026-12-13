# Independent audit of the harmonic lower bound and recursive upper bound

I read only `outputs/BoundedReview/reconstruction/second.md`. I found no counterexample to its sharp coefficient for fixed K ≥ 2 and fixed Q > 0, uniformly in r ∈ [1,∞], under the public-history kernel interpretation below. I did not use the superseded pair argument. These are proof checks and clarifications, not evidence on implementation performance.

## Model boundary

Use rewards in [0,1], fixed means μ_i, and a pre-action envelope v_t that dominates the conditional variance of **every** arm, for example their maximum. Given the public history and all learner information through action selection, the selected reward has conditional mean μ_{A_t} and variance at most v_t. Current fresh selection coins are independent of the pre-coin history. These properties follow if the environment draws from the specified public-history kernels independently of the learner's private random tape. The norm budget on V = ∑ v_t need only hold under the run in the upper proof. The lower bound works even if each environment must meet it against every policy.

Two weaker readings deserve exclusion. Independence of a fresh coin alone does not control conditioning on earlier hidden coins. For instance let U be a hidden fair bit, all actions fixed, reward 1/2 on round 1 and reward U on round 2. The public means are 1/2 and the second reward is independent of the second action and fresh coin, but its conditional mean given U is U. This example is ruled out by genuine public-history kernel generation. Also a budget on the variance of the played arm alone would invalidate thinning. If the probe arm has variance v and the delegated arm is deterministic, the expected selected variance is v/L, not a quantity from which a second factor 1/L can be gained. Neither example contradicts the stated kernel theorem.

## Lower and schedule

For a fixed private tape, the alternative probability of each unrevealed trajectory is the baseline probability times S. At a given time this identity applies **before** the action, even to trajectories that do not pull i then. For finite r, S p_t^r ≤ (η/(t H_T))^r. For infinity p_t ≤ η/(t H_T). Deterministic rewards after revelation have zero variance, so Minkowski applies for every policy. The cap p0 < 1−c keeps rewards in [0,1]. Charges for the i pulls total at most 1/(1−p0). Markov's inequality then gives the claimed high probability event whenever worst regret is at most a fixed multiple of J. To make the minimax quantifier explicit, split off policies with worst regret above, say, 2KJ first.

With t_0=0 and S_j=exp(−l_j), summing z_j over j gives ∑_k (t_k−t_{k−1})∑_{j≥k} S_{j−1} ≤ C*/(1−p0). The cap yields the stated upper recursion on l_j. Uniformly, log(1+H/h) ≤ J ≤ 2H/h follows from monotonicity of log(1+x)/x and 1 ≤ a/log(1+a) ≤ 2. Hence on C* ≤ Jh, log C* ≤ h+O(1). First z_j ≤ C* gives A_m ≥ (1/2−o(1))H/h, implying m ≥ (1/2−o(1))J by concavity of log(1+x), with the continuous a=0 convention. This also rules out m=0 on the event. The largest Jensen weight is (a+1/A_m)/(1+a) ≤ a+1/m. Since aJ=O(h), the weighted average of z_j is O(h²), making the log correction O(log h). Thus A_m ≥ (1−o(1))H/h and m ≥ (1−o(1))J uniformly. Summing expectations across baseline arms does not require joint high probability. Fix b,c,p0,η first, take the horizon limit, then let b approach 1.

For the upper schedule the exact continuous inverse uses log(1+a(H−14 log w)/b')/log(1+a), with the obvious value at a=0. When x=aH/h ≤ exp(√h), log J = h+O(√h+log h), a=o(1), and b'/h→1. Concavity controls the log ratio even at x→0. Otherwise log w ≤ b' ≤ 2h eventually, so the additive log error is O(log h) versus a denominator at least √h. Rounding is negligible because J ≥ log(1+H/h). In particular B=w^20=o(J), although the horizon needed is extremely large.

## Interruptions and pathwise accounting

* Check the acquisition stopping rule at the end of each full cycle. At truncation after n complete cycles, possibly partway through another, the range of terminal sums is at most B+2. Terminal arm counts are n or n+1. Comparing a true maximum and minimum gives n d ≤ B+3+2Z, hence local loss ≤ K(n+1)d ≤ K(B+4+2Z). This includes the first partial cycle. No optional overshoot argument or extension past T is needed.
* Keep a single potential |S_frontier|−1 at the deepest active node, counting zero for a singleton. A split moves the frontier to the child and spends q units. Failure anywhere discards the suffix and raises potential by at most K−1. Terminal truncation cannot increase it. Thus ∑ q ≤ (K−1)(1+F) pathwise, including discarded subtrees. Episode starts are at most 1+#splits+F. Expected ∑ Z ≤ √(E[#acquisitions] E[∑ Z²]). No independence of the count is needed.
* Assign each observed centered reward a label and a sign **before observing that reward**, after all current routing coins. For validation, the label includes the node episode, stage and excluded arm. An interrupted half-pair still contributes its one signed increment. Martingale orthogonality applies to the sums for these labels with zero padding. Include all interrupted and failed tests when taking expected squared sums. For wrong splits, the canonical excluded true maximizer and the wrong-entry flag are fixed at the split, so this restriction is predictable. Restricting isometry to successful tests alone would be invalid. Charge successful wrong tests to the larger sum over all these labels.
* Fresh thinning at a reached node is valid after ancestor decisions. Each global tick reaches at most K nodes. Thus all validation squares cost ≤ KQ/L_0 in expectation, and those at wrong stage j cost ≤ E[V_j]/L_j. The good-failure threshold δ²/4 and bad-count bound in the manuscript follow. In particular E F=o(1).
* Since D≤1 and m≤1+δ/D, good probe cost per arm and stage is at most 1+(K+3)δ+(K+1)δ². Interrupted probes can be charged in full as all gaps are nonnegative. Writing N for bad split count, the expected upper bound for bad probes per stage is at most 2K[(1+δ(1+1/B)) E N + (2δ/B)√(Q E N)], hence o(1). This controls tiny D without a uniform lower bound on any gap.

## Wrong-entry recursion and delegated loss

The acquisition inequality 2Z ≥ n(δD+Δ) and successful wrong validation noise ≥ m(δD/2+Δ) ≥ (δ²/2)√W hold against a fixed excluded local maximizer. The second uses m≥δ/D. Thus X_0 ≤ 4L_0 Q/(δB)², and D_{j+1} ≤ 4 E[V_j]/(δ⁴L_j). The event V_j>0 requires an entry with W≥1. Hölder therefore gives the claimed recursion, including r=1 with the probability factor replaced by 1, and r=∞ with the factor D_j. Pathwise ∑ V_j ≤ K V suffices for the second Hölder step. With y=U/J, y ≤ X_0/J + (4KQ/w²)(1+y) proves uniform o(1).

One can remove any concern about conditioning on interrupted durations with this identity. For each fixed j<M, let I_{t,e} indicate that episode e's wrong stage j is reached before its coin, and C_{t,e} indicate a scheduled sample at that visit. Then

    E ∑_{t,e} Δ_e I_{t,e}
      = L_j E ∑_{t,e} Δ_e I_{t,e} C_{t,e}
      ≤ L_j E ∑_{e entering j} 2 q_e m_e Δ_e
      ≤ 2K X_j.

The first expression dominates the loss due to delegated drops on those visits. This argument needs no counterfactual continuation of a stopped node. Stage M has no fresh probes and costs at most T D_M ≤ X_M. Counting an entry with no future visit only increases the bound. The local decomposition is exact along the reached path, so overlapping wrong ancestors are allowed.

**Verdict.** The argument survives the requested checks, conditional on the specified filtration and envelope. Clarify full-cycle stopping, all-test isometry and the pre-coin identity above. There is no change to the proposed asymptotic coefficient.
