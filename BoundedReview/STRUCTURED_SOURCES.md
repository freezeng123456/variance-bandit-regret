# Structured variance budgets and the covering clock

**Search conclusion, December 2026.** I found no matching result for the fixed positive budget, structured, cumulative-regret coefficient. This is a scoped search, not a priority certificate.

* [Zhang, §2 and Theorem 4.1, equations (13) and (15)](https://arxiv.org/pdf/2610.26116#page=7) explicitly allows time-varying laws at zero mean variation. Independent rounds, arbitrary within-round dependence, bounded rewards and the summed maximum variance coincide. For unrestricted means the lower bound scales as $\min(T,K+\sqrt{KQ})$ and the upper allows an extra $\log(KT)$ when $Q>0$. The one-improvement monitoring family in §5 changes means. For $Q=0$ the stationary rate is constant for fixed $K$.
* [Van Parys and Golrezaei, §4, (4)–(7)](https://arxiv.org/pdf/2007.07302#page=11) use a compact convex class of fixed reward laws. Preserving optimal-arm laws while strictly improving a competitor and minimizing gap-weighted effort are prior ideas. Their Proposition 1 imposes KL constraints at scale $\log T$ for uniformly good policies on positive discrete laws. Their p. 7 calls the optimizer a set but uses ambiguous notation. [Combes, Magureanu and Proutiere, Assumption 1 and Theorem 1](https://proceedings.neurips.cc/paper_files/paper/2017/file/e19347e1c3ca0c0b97de5fb3b690855a-Paper.pdf#page=4) require a unique best arm. Neither yields a pathwise timing constraint.
* [Zhao et al., §§1 and 3](https://arxiv.org/pdf/2607.23679#page=5) study simple regret with observed noise variances and conditional sub-Gaussianity. [Gao et al.](https://arxiv.org/pdf/1904.01763) study restricted feedback batches. Their double logarithm counts batches needed for near-minimax regret.

## Exact scheduling connection

For the nonempty family in [cover_clock.md](SCHEDULE.md) and strictly positive finite costs, put $m(a)=\min_D\sum_{i\in D} a_i$ and $F_i(a)=a+e_i m(a)$. For word $u$ compose in event order, with total cost $w(u)$. Then
$$
1/R=\sup_{u\ne\varnothing}\log r(F_u)/w(u),
$$
where $r$ is the cone spectral radius. Indeed in cumulative masses $a=e^t z$, each event increments by at most $m(a)$, so monotonicity gives $F_u(a)\ge e^P a$ over a feasible period. Iteration gives $r(F_u)\ge e^P$. Conversely take a nonnegative nonzero eigenvector for $r>1$ ([Lins and Peperko, p. 3](https://arxiv.org/pdf/2509.02787#page=3)). Its minimum load is positive since $m=0$ freezes every map. Starting there, always take $e^t=m(a)$, a nondecreasing sequence. After the word the masses scale by $r$, giving a repeating schedule of period $\log r$. Endpoint coincidences combine across periods. No irreducibility is required.

Equivalently $c=1/R$ uniquely solves $\operatorname{JSR}(\{e^{-cw_i} F_i\})=1$. [Lins and Peperko, Theorem 2.1](https://arxiv.org/pdf/2509.02787#page=5) equates joint and generalized radii here since the family is finite, monotone and homogeneous on the nonnegative orthant. Each word's normalized log growth shifts by $-c w(u)/|u|$, with slope bounded away from zero. [Deidda et al., §5](https://arxiv.org/pdf/2507.11314) give broader context. This reduction gives no guarantee that a finite word attains the optimum.
