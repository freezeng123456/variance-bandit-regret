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

