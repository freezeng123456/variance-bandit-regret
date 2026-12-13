# Shared information when the noise budget is unknown

For a fixed collection of candidate sites, the best allocation can be very different depending on what the learner knows about the observation noise. Here the policy receives no variance estimate. It must incur at most \(O_{K,\mathcal M}(\log(eT)+\sqrt Q)\) expected cumulative gap at every stationary mean in a known compact full-dimensional convex class contained in \((0,1)^K\). The time vectors are independent, their laws may change, and \(Q\) is the sum of per-round maximum variances. We evaluate its leading cost when observations happen to be deterministic.

## What both proofs obtain

At a deterministic mean a with top set S, best value b and gaps \(g_i=b-a_i\), define
\[
 d(x,y)=\begin{cases}\log((1-x)/(1-y))& y\ge x,\\
                         \log(x/y)& y<x.\end{cases}
\]
For fixed interior a the optimal coefficient of \(\log T\) is
\[
 V(a)=\inf_{w_i\ge0}\left\{\sum_{i\notin S}g_i w_i:
 \sum_{i\notin S}w_i d(a_i,z_i)\ge \tfrac12
 \ \text{for every }z\in\mathcal M,\ z_S=a_S,\ \max_i z_i>b\right\}.
\]
A rival whose best possible outcome is a tie imposes no constraint. A single policy can attain these coefficients simultaneously. Both [Juniper](juniper.md) and [Orchid](orchid.md) prove this, with Orchid using twice the allocation and halving the objective at the end. In the [held-back ellipse](records/stress.md), sampling one outsider also tests changes in the other, leading to a strictly smaller coefficient than separate single-site checks.

## What came from each workflow

| Submission | Review | Correctness / 4 | Consequence / 3 | Draft + inserted words | Final words |
|---|---|---:|---:|---:|---:|
| Juniper | Independent | 4 | 3 | 950 + 428 | 1,285 |
| Orchid | Self | 4 | 3 | 923 + 641 | 1,344 |

The [question](challenge.md), [rules](records/lock.md), held-back cases and [role assignment](records/roles.json) were [committed before dispatch](records/design.sha256). [Both drafts](records/drafts.sha256) were frozen before revision. [Both finals](records/finals.sha256) stayed within the identical 1,800 plus 900 word allowances. The [blind assessment](assessment.md) was [locked](records/assessment.sha256) before interpreting roles. Five analytic checks were passed by both. The common first-stage dispatch reference was approximately 20:37 Shanghai time. Draft timestamps were 20:38:28 and 20:38:22. With revision dispatch around 20:39, finals arrived at 20:40:13 and 20:40:18 respectively. These are filesystem timing observations, not inference costs. Hidden compute was unmetered. The comparison concerns proofs only.

Juniper puts the main allocation up front. Its later checks jump by geometric means toward the horizon and yield an \(O(\log\log T)\) additive upper remainder. Orchid spreads the allocation across doublings. Its proof extends to boundary points when the top coordinates lie inside the projection of the mean class. Its horizon cutoffs can be extremely large. The [first trial](../README.md) yielded different correctness scores. These two pairs give no reliable ordering of workflows.

## Combining the two refinements after scoring

The assessor suggested the following combination, checked separately from the frozen submissions. Use Juniper’s \(L=\log(eT)\), \(m=\lceil\log(eL)\rceil\), allocation within \(1/L\) of V and later epochs. Require every positive gap and the available sup-norm radius in the **projection onto S** to be at least \(1/\sqrt m\). Check membership of a in the class. Let D bound the Lipschitz constant of d in its second argument as in Orchid. Give each arm
\[
       M=\lceil 2D(K/2+1)m\rceil
\]
warmup pulls instead of m. Use the ordinary fallback for \(L\le 2\sqrt m\) or gate failure. Choose D at least one.

To check the only changed step, set \(\delta=(\max\nu_i-b)_+\) and \(\lambda=\max_{i\in S}|\nu_i-b|\). For \(\lambda\ge\delta/L>0\) Juniper's leader cycle still bounds the charge by \(O_K(L)\). When \(\lambda<\delta/L\), use \(\theta=2\delta\sqrt m/L<\delta\). Pick a completion \(z\in\mathcal M\) of
\[
 z_S=a_S-(1-\theta)(\nu_S-a_S)/\theta .
\]
It exists by the projection gate. Then \(v=(1-\theta)\nu+\theta z\) keeps the top values and still has maximum strictly above b. Since \(\sum w_i\le\sqrt m(K/2+1)\), the loss in the information exponent of Juniper’s allocation is bounded by
\[
     LD\theta\sum w_i\le 2D(K/2+1)\delta m\le M\delta .
\]
The true best changes by at least \(\delta\), so the initial warmup supplies this entire exponent. The probability of reaching the later checks is at most \(e^{-L/2}\). The initial blocks still have expected opportunity cost \(O_K(L)\) by the same warmup bound and the later random checks are unchanged. On deterministic instances passing the gate the warmup costs \(O_{K,\mathcal M}(m)\). Thus the projection-interior guarantee and the smaller remainder hold together.


## A sharper result obtained after the trial

For a fixed deterministic point with its optimal coordinates interior to their joint projection, [the subsequent argument](../SECOND.md) gives
\[
      V(a)\log T-2V(a)\log\log T+O_a(1)
\]
as a lower bound for each qualifying policy sequence and an attainable expansion. The [independent audit](../SECOND_AUDIT.md) extends it to predictable laws under an almost sure cap. This is separate from the scores of the frozen trial.

## Relationship to earlier results

The one-half factor has a precedent in [Salomon, Audibert and El Alaoui, Theorem 6](https://jmlr.org/papers/volume14/salomon13a/salomon13a.pdf#page=11), for product models and consistency weaker than uniform efficiency. Testing structured alternatives is also established. [Degenne et al.](https://proceedings.mlr.press/v119/degenne20b/degenne20b.pdf#page=1) assume a canonical exponential family and a unique winner. [Van Parys and Golrezaei](https://arxiv.org/pdf/2007.07302#page=11) give a related program on convex classes of fixed laws. [Zhang’s Section 5](https://arxiv.org/pdf/2610.26116#page=13) compares stationary and switching environments. Our proposed contribution is a matching construction for joint mean constraints, ties and unknown total variance under changing independent laws. The search gives no priority guarantee.

