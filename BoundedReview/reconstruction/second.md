# Independent reconstruction

I used only the public-history kernel problem supplied to me. My initial result, before any discussion or comparison, is a uniform rate. Write a = 1 - 1/r with a=1 for r=∞, H=log T, h=log H and
```
J = log(1 + a H/h) / log(1+a)   (J=H/h at a=0).
```
I get a (1-o(1))(K-1)J lower bound even under all-policy budgets, and O_{K,Q}(J) upper bound under the joint-law budget. I am checking sharp constants separately.

## First upper proof by pair reduction

Given an active pair, an episode starts with acquisition. Sample both arms in pairs until the absolute difference of sums is ≥B for a sufficiently large fixed B=B(Q). Its sign is the leader, n the number of pairs. Each validation stage j takes n more samples of each arm. On each local tick choose independently with probability 1/L_j to count a sample from the next prescribed arm (in alternating order). Otherwise play the leader and discard. Success means the signed fresh sum is at least B/2. Failure restarts acquisition. After the last successful validation keep the leader. The schedules are L_0=1 and L_{j+1}=ρ L_j^(1+a), with ρ=2 J^(1/r), finishing as soon as L_j≥T (no tests needed there).

Use deterministic rewards at μ after T if a probe sequence needs completion. For a positive gap d, acquisition exits a.s. since cumulative centered noise is L² bounded. At exit |nd-B|≤1+|noise|. Any exit not having correct sign with nd≥3B/4 costs squared noise ≥B²/16. Any failure of such a good episode costs validation squared noise ≥B²/16. Across all completed acquisitions and validations expected squared noise sums are bounded by Q by martingale isometry and disjointness. Thus the expected count of episodes is ≤1+16Q/B², and E sum nd = O(B+Q/B) by Cauchy-Schwarz, including terminal acquisition after extension. This bounds total acquisition and test cost per stage.

For wrong leaders put D_j = E sum over episodes entering stage j with that wrong leader of (1+nd/B)^2, and X_j=L_j D_j. Wrong acquisition gives D_0≤Q/B². A successful wrong validation requires |noise|≥B/2+nd, hence
```
D_{j+1} ≤ 4 E[V_j 1_{any wrong entry j}]/(B² L_j)
X_{j+1} ≤ 4ρ ||V_j||_r X_j^a / B².
```
V_j is total variance on these validation ticks. The 1/L factor is exact thinning before each action, with the variance independent of the fresh coin. Summing the recursion by Hölder gives S=sum X_j ≤ Q/B²+4ρ Q S^a/B² since sum V_j≤V pathwise. Thus S=O(J) uniformly including endpoints for large B. Expected wrong filler losses are at most 2B S by conditional geometric durations, including terminal regret bounded via L_j≥T. Stage count is O(J), since log ρ times ((1+a)^m-1)/a exceeds H for m=O(J). Ties are costless.

For K arms run pair policies on their local ticks. Each reports a leader before the tick (arbitrary during acquisition). Orient each edge from leader to loser. Select uniformly from edges whose tails lie in the unique source strongly connected component of the tournament. Every such tail reaches any optimal arm along eligible edges. Its gap is bounded by the sum of the positive mistakes of all eligible edges by telescoping. Consequently expected global regret is bounded by a K-dependent constant times the sum of pairwise reported-leader and actual-action regrets relative to pair maxima. During acquisition an arbitrary leader costs at most twice the summed pair costs plus an incomplete tick. Pair estimates apply under adaptive local ticking by predictability and the joint variance bound. For clarity on terminal extensions, first complete T global ticks, then force each pair to have T local ticks with deterministic rewards and finish any started acquisition or validation. Incomplete stages are bounded by their completed durations or conditional truncated expectations. This reduction loses constants.

## Uniform lower bound

Take deterministic baseline (b,0,...,0), b∈(0,1), and fix c∈(b,1). For each i≠1, change its mean to c. Before any positive observation of i, let S be the product over earlier plays of i of the probabilities p at those plays, initialized at 1. Set
```
p_t=min(p0, η/(t H_T S^(1/r))),  H_T=sum_{t=1}^T 1/t, p0∈(0,1-c),
```
where η is a sufficiently small positive constant. Arm i pays 0 with probability p_t, else c/(1-p_t). After revelation pay deterministically c. The variance is ≤C p_t. The surviving history law equals the baseline law tilted by S for any policy (including a private seed). Thus ||v_t||_r≤Cη/(t H_T) including ∞. Minkowski proves the all-policy budget.

On a baseline trajectory let m count plays of i at times t_j, l_j=-log S immediately afterwards, and l_0=0. Set C*=sum_{t≤T} S_before(t). Alternate regret is ≥(c-b) E[C*−1/(1-p0)], since the mass on plays of i sums geometrically. For a policy with worst regret O(J), C*≤J h with probability 1-o(1). On such a path define z_j=t_j exp(-l_{j-1}); then sum z_j≤C*/(1-p0) by splitting t_j into intervals between plays. We have
```
l_j ≤ (1+a) l_{j-1} + log H_T + log(1/p0+z_j/η),
H ≤ l_m + log C*.
```
The crude bound z_j≤C* first forces m≥c0 J with universal c0>0 (as log C*≤h+o(h)). Then with A_m=((1+a)^m−1)/a or m at a=0, the weights (1+a)^(m-j)/A_m sum to one and the largest is ≤a+1/m. Weighted Jensen bounds the averaged final log term by log(1/p0+O((a+1/m)Jh))=O(log h)=o(h), since aJ=O(h). Hence H≤A_m(h+o(h))+o(H), implying m≥(1-o(1))J uniformly. Summing baseline regret and letting b increase to 1 proves the claimed leading lower coefficient. The η and p0 constants can depend on b,c,Q.

## Sharp leading upper bound, superseding the pair reduction

I now obtain **(1+o(1))(K−1)J** uniformly over every sequence r=r(T), for each fixed K≥2 and fixed Q>0 under either budget. This part uses neither extension beyond T nor an auxiliary randomized environment. Logs are natural. No claim of practicality is made. The algorithm need not know Q.

Set w=log h, δ=1/w, B=w^20, L_0=w^14, ρ=J^(1/r)/w^6 and L_{j+1}=ρ L_j^(1+a). Let M be the first j with L_j≥T. Use arbitrary actions for bounded T for which w<2 or the schedule fails to grow. For asymptotically large T the deterministic schedule grows since
```
log L_m = log L_0 + A_m b',   b' = (14a−6)log w + (1−a)log J.
```
Here A_m is as in the lower bound. For a≥1/2, b'≥log w. For a<1/2, b'≥(log J)/2−6 log w, which tends to infinity because J is at least of order h. Also b'≤2h. For x=aH/h≤exp(sqrt(h)), a=o(1), log J∼h and b'∼h. For x>exp(sqrt(h)), replacing h by b' in log(1+x) changes it by O(log h)=o(log(1+x)). Inverting the display in the two cases shows M=(1+o(1))J uniformly, rounding included.

### Policy

Call a recursive routine on all arms. A singleton just plays its arm. A nonsingleton node S operates in its own ticks and starts a new episode as follows. All ties are deterministic.

1. In acquisition sample each arm once per cycle, in fixed order, until the range of the cumulative reward sums first reaches B. If n full cycles were used, put D=B/n. Sort arms by descending empirical mean. Keep the top block R down to the first adjacent drop ≥δD, and exclude the rest E. A drop exists for sufficiently large T since δ<1/K and the empirical range is at least D. Take the top empirical arm as reference. Initialize an independent child routine on R. Put q=|E|, m=ceil(δ/D).
2. In each stage j=0,...,M−1 schedule m fresh pairs per excluded arm, in fixed order. Each pair consists of a sample of the reference and a sample of that excluded arm. At each node tick use a fresh independent coin of probability 1/L_j to take the next scheduled sample. Otherwise pass the tick to the child. Count only scheduled samples in this node's test. At stage completion require for every excluded arm that its paired sum (reference minus excluded) is at least m δ D/2. On failure discard the child and restart the whole node on S, without changing ancestors. On success advance to the next stage.
3. From stage M onwards pass all ticks to the child. The child's state persists across parent stage transitions. If ancestors reset, descendant processes are discarded. The horizon truncates everything. To cover finite small T one can also act arbitrarily if δ≥1/K.

### Accounting

Let V=sum v_t. On any tick, ancestor delegation before reaching a node and the pre-coin local state are known before that node's fresh coin. The public-history kernel assumption implies conditional centered increments remain martingale differences with variance ≤v_t after conditioning on all learner randomness through action selection. Each acquisition arm sum and each validation pair-difference sum has expected squared centered noise equal to its expected sum of conditional variances, with the final value used even at interruption. This follows by expanding into global-time predictable indicators (after action coins) and using orthogonality. Random nodes, episodes and tests can be indexed by order of creation and unused labels given zero increments. Every observed reward appears in at most one such sum. Thus the expected sum of these squares is ≤Q. For validation samples alone it is ≤KQ/L_0 by conditioning before each local coin and summing over at most K reached ancestors per global time.

For an acquisition use Z for the maximum absolute centered sum across its arms at termination or truncation, including partial cycles. E sum Z²≤Q. For a completed acquisition let d be the true range within S. Its empirical range in sums lies in [B,B+1], so
```
    d/D ≤ 1+1/B+2 Z/B.
```
Call the split good if Z≤δB/8. Then d≤2D, every excluded arm lies at least 3δD/4 below the true reference, and R contains a maximizing arm and has true range at most (K+1)δD. The expected count of bad splits is ≤64Q/(δB)^2. A failed good split requires centered noise ≥mδD/4≥δ²/4 in absolute value in some validation. Consequently the expected total number F of failures is bounded by
```
    E F ≤ 64Q/(δB)^2 + 16KQ/(δ^4 L_0) = o(1).
```
Pathwise the sum of q over all splits is ≤(K−1)(1+F). Indeed, a nonsingleton episode starts with |S|−1 units, spends q on splitting, and transfers the balance to its child. A failure replenishes at most K−1 units. The episode count is at most 1+F plus the split count. Acquisition loss is O_K(B+1+Z) per episode, since up to the last complete cycle the empirical range is at most B+1, and when interrupted in a partial cycle the terminal empirical sums differ by at most B+2. Hence total expected acquisition loss is O_{K,Q}(B)=o(J).

Decompose regret recursively relative to each node's local maximum. A parent probe costs its local gap. A delegated play costs the drop Δ=max_S μ−max_R μ plus the child's local regret. On a good split each excluded arm's tests cost at most
```
    m [d+(K+1)δD] ≤ 1+O_K(δ)
```
per stage by d≤1, d≤2D and m≤1+δ/D. On bad splits the per-arm cost is at most 2(1+δ d/D), whose aggregate expectation per stage is o(1) by the bound on d/D, the bad count and Cauchy-Schwarz using E sum Z²≤Q. Therefore total expected probe cost is at most (K−1)(1+o(1))J.

### Wrong delegations

For Δ>0, the best arm in S is excluded. Write W=(1+Δ/D)^2. Let D_j be the expectation of the sum of W across all such splits entering stage j (including M), and X_j=L_j D_j. Entry is counted even if no further tick reaches that node. At the split, the empirical advantage of the reference over a fixed excluded true maximizer is ≥δD while its true deficit is ≥Δ. Thus 2Z≥n(δD+Δ) and
```
   X_0 ≤ 4 L_0 Q/(δB)^2 = o(1).
```
A successful stage on such a split requires centered validation noise at least m(δD/2+Δ)≥(δ²/2)sqrt(W) against that maximizer. Let V_j sum v_t on all reached stage-j ticks of wrong splits, counting ancestor multiplicity. Then sum_j V_j≤K V pathwise. By the preceding isometry restricted to these tests and independently thinning at rate 1/L_j,
```
   D_{j+1} ≤ 4 E[V_j]/(δ^4 L_j)
   X_{j+1} ≤ 4 δ^(−4) ρ ||V_j||_r X_j^a.
```
The last line uses P(V_j>0)≤D_j and Hölder. At a=0 use the bound 1 for the probability factor. For U=sum_{j=0}^M X_j, summing by Hölder in j gives
```
   U ≤ X_0 + 4KQ J^(1/r) U^a / w².
```
For finite r use sum E[V_j^r]≤E[(K V)^r]; for infinity use max ||V_j||_∞≤KQ. Dividing by J shows U=o(J) uniformly via y^a≤1+y.

For j<M, conditional on each entry the expected number of reached ticks is ≤2qm L_j, by the fresh coin and the deterministic upper limit on scheduled samples, also under interruption. Since m Δ≤1+Δ/D≤W, all expected delegation drops cost ≤2K U, including stage M by T≤L_M. This proves the sharp upper.

### Consequences and qualifications

At r=1 the answer is asymptotic to (K−1) log T / log log T. For fixed r>1 it is asymptotic to (K−1) log log T / log(2−1/r), including infinity. For a→0 with x=a log T/log log T→x_0 finite, the r=1 expression is multiplied by log(1+x_0)/x_0 (continuous at zero). For a→0 with x→∞ the answer is asymptotic to (K−1) log(x)/a. This conclusion requires fixed Q>0 and a policy-independent, nonanticipating kernel which is independent of private learner coins at the current draw after conditioning on public history. Requiring the budget under every policy only strengthens the upper assumptions, and the lower constructions already satisfy that requirement. The constants used in acquisition and validation are entirely asymptotic. No finite-horizon performance claim follows from them.
