# Sparse noise and the role of exogeneity

## Working brief

Does variance sparsity allow the unknown-budget upper bound in [bound_free_try.md](WEIGHTED.md) to lose the factor \(\sqrt{\log(eK/s)}\)? For bounded rewards with fixed means and a known upper bound s on noisy coordinates each round, (8) gives expected cumulative gap \(O(K\log(eT/K)+\sqrt{sQ})\) for independent time vectors. Here \(Q=\sum_t\max_i\operatorname{Var}(Y_{ti})\) is unknown and the final variant also removes T. The deterministic adaptation lower bound and the s-label noise lower bound match this envelope under a uniform high-budget requirement.

The main device is a random ordering of consecutive tests. Leaving one label out and reinserting it at random bounds its start-time density, so elapsed test time can be charged to exogenous variance. Observed charges trigger restarts. If laws can instead respond to past play, (1) forces the extra logarithm for \(2\le s\le K\) even with supplied Q.

The decisive remaining check is an independent audit of the insertion argument under early termination, comparison to a slot filled later, and tail charging when a guessed budget is too small. The policy has large constants. Its proof makes no empirical claim. The history-dependent case \(s=1\) remains open here.

## Predictable sparse support

Write \(K\ge2\), \(T\ge K\), \(0\le Q\le T/4\) and \(2\le s\le K\). At each round, conditional on the public history, an environment fixes a law for the next reward vector independently of the learner's fresh draw. Require fixed coordinate means, at most \(s\) positive conditional variances, and the sum of per-round maximum conditional variances at most \(Q\) on every history. Then every policy has worst-case expected cumulative gap at least
\[
                   c\sqrt{sQ\log(eK/s)}.                         \tag{1}
\]
The bound applies even if \(Q,s,T\) are supplied.

For \(Q>0\), set \(b=\sqrt{Q/T}\) and use rewards \(1/2+bX\) where \(X\in\{-1,0,1\}\). This automatically enforces the variance budget on every path. Let \(p_i(h)\) be the conditional probability of playing i at a public history h. One may write any policy as these transition probabilities. Even for private persistent random seeds, at a fixed public history the likelihood of its reward sequence given its actions is independent of the seed.

At every node independently generate a subset D of at most \(s-1\) indices with inclusion probabilities
\[
             r_i=\tfrac14\min\{1,(s-1)(p_i(h)+1/K)\}.
\]
Indeed \(\sum_i r_i\le (s-1)/2\). Place consecutive half-open intervals of lengths \(r_i\) on the line, choose a uniform shift in \([0,1)\), and take intervals containing a shifted integer. Freeze the entire table of subsets before the experiment. For each fixed table the following laws are admissible at every history.

* In the null, coordinates in D are independent fair signs and the others equal zero.
* In alternative i leave all other coordinates unchanged. Irrespective of D give i probabilities \((r_i/2,1-r_i-\delta,r_i/2+\delta)\) for \((-1,0,1)\), with \(0<\delta\le1/4\).

The coordinate means are zero except the alternative's i with mean \(\delta\), in units of X. Averaging each experiment over its table gives transcript laws \(P_0,P_i\). Averaging is only a proof device. The mixed conditional law may have dense variance. Each table defines a legitimate sparse instance, and the current node's table draw is independent of reaching it. Thus all observed marginals except i agree. At i the mixed null marginal is \((r_i/2,1-r_i,r_i/2)\), so by \(\mathrm{KL}\le\chi^2\) the one-observation KL from alternative i to null is at most \(4\delta^2/r_i\). This estimate requires no inequality of the form \(\delta\le r_i\).

Stop after \(n=\lceil T/s\rceil\) visits to i or the horizon, whichever comes first. Use superscript o for stopped transcripts. Since
\[
 p_i/r_i\le4\{p_i+1/(s-1)\},
\]
the chain rule, with a predictable indicator that sampling has not stopped, gives
\[
 \mathrm{KL}(P_i^o,P_0^o)
 \le 16\delta^2\{n+T/(s-1)\}
 \le 64\delta^2T/s .
\]
Here the expected sum of the conditional probabilities before stopping equals the expected stopped visit count.

Let \(A_i=\{N_i(T)\ge n\}\), measurable on this stopped transcript. The average null probability over i is at most \(T/(nK)\le s/K\). Put \(u=K^{-1}\sum_i P_i(A_i)\). Data processing, joint convexity of binary KL, and \(\mathrm{kl}(u,v)\ge u\log(1/v)-\log2\) yield
\[
                 u\log(K/s)\le64\delta^2 T/s+\log 2 .
\]
For \(K/s\ge16\), choose \(\delta=\sqrt{s\log(K/s)/T}/32\), which lies below 1/4. Then \(u\le5/16\). If \(A_i\) fails more than \(T(1-1/s)\ge T/2\) plays have gap \(b\delta\). Averaging over i and the table proves (1) for some fixed instance. The case \(K/s<16\) follows from the exogenous lower bound below.

## What transfers to independent time vectors

For \(2\le s\le K\) take s fixed active arms with independent fair signs at all times, in the same units as above. Give other arms deterministic reward \(1/2\). In alternative i among the active labels, change its signs to probabilities \((1-\delta)/2,(1+\delta)/2\) for \(-1,1\), with \(\delta=\sqrt{s/T}/8\). The average null-to-alternative transcript KL is at most \(\delta^2T/s\) by the chain rule and \(-\log(1-\delta^2)/2\le\delta^2\). Pinsker and Jensen bound the average alternative fraction of pulls of i by \(1/s+1/8\). Thus the worst-case regret is at least \(c\sqrt{sQ}\). For \(s=1\) let arm one have mean sign \(\pm1/(8\sqrt T)\) in two experiments, with all other signs zero. The transcript KL between them is at most \(4T/(64T)\) by the same chain rule. The sum of their expected fractions of mistaken plays is at least one minus their total variation, giving \(c\sqrt Q\).

The adaptation cost already holds with support one. Suppose a policy has regret at most \(C\sqrt{KT}\) on every instance of budget \(T/4\), as follows from the proposed unknown-budget upper envelope since \(s\log(eK/s)\le K\) and \(\log(ex)=O(\sqrt x)\) on \([1,\infty)\). Under deterministic rewards \((1/4,0,\ldots,0)\), write \(n_i=\mathbb E N_i(T)\). Replace just i for \(i\ge2\) by iid Bernoulli(1/2). Coupling the all-zero path of i and using convexity of \((T-x)2^{-x}\) on \([0,T]\) gives alternative regret at least \((T-n_i)2^{-n_i}/4\). Thus for \(T/K\) sufficiently large in terms of C, every such \(n_i\) is at least \(c\log(T/K)\). Their sum times 1/4 is the regret on this deterministic instance. For bounded \(T/K\) the usual uniformly hidden deterministic best arm gives worst-case regret \(\Omega(K)\) at budget zero.

Consequently (1) and the upper bound in [bound_free_try.md](WEIGHTED.md) match for unknown-budget adaptation in the history-dependent model with \(s\ge2\), in the sense of uniform performance over budget caps under the stated high-budget guarantee. For independent time vectors (8) removes the logarithm. In particular, fixing the support table is not equivalent to fixing an exogenous time schedule.

## Independent-vector transfer — a log-free fixed-budget recommendation

There is a practical mathematical distinction between models here. For independent exogenous vectors, define
\[
       V=\sum_{t,i}\operatorname{Var}(Y_{ti})\le sQ.
\]
With a supplied upper bound \(V_0\ge V\), one can recommend a label J after T pulls with
\[
                \mathbb E(\mu_*-\mu_J)\le C\min\{1,(K+\sqrt{V_0})/T\}.
                                                                  \tag{2}
\]
This uses no knowledge of the means, the noisy support, or per-time variances. The lower bound in the preceding section transfers to recommendation error by applying Pinsker to the returned arm instead of a random played arm. It gives \(c\sqrt{sQ}/T\) for \(V_0=sQ\). It does not show a \(K/T\) penalty when \(Q=0\). In the history-dependent model the logarithmic lower bound transfers to recommendation if one includes the event of returning i before n visits in \(A_i\) and uses the null probability bound \((s+1)/K\).

The construction below proves (2). Its arbitrary delays can cost regret on every slot. The cumulative analysis later reuses only the contiguous test and permutation inequalities (3) and (4).

### A contiguous single-label test

At a fixed start u and tolerance \(0<a\le1\), sample a single label consecutively. Use lengths \(n=n_0,2n_0,4n_0,\ldots\), where \(n_0=\lceil L/a\rceil\) with \(L\ge1\). Draw an independent \(U\) uniform on \([1,2]\), shared across these lengths. Stop the first time
\[
             S_n=\sum_{t=u}^{u+n-1}(Y_{ti}-\bar Y_n)^2
                       \le U n^2 a^2.
\]
Report \(\bar Y_n\). The error is at most \(M a\) except with probability \(C/L+2/M^2\), which alone suffices for constant confidence. To obtain error \(a\) with arbitrarily small fixed failure probability, take \(M\) a sufficiently large constant and run at tolerance \(a/M\). To increase confidence polynomially in an index j, use \(M\asymp j+1\), \(L\asymp(j+1)^2\), with sufficiently large absolute constants.

Here are the details. Put \(B_n=\sum_{t=u}^{u+n-1}\operatorname{Var}(Y_{ti})\) and \(C_n=\sum_{t=u}^{u+n-1}(Y_{ti}-\mu_i)^2\). For a fixed n,
\[
   \mathbb E|C_n-B_n|\le\sqrt{B_n},\qquad
   C_n-S_n=n(\bar Y_n-\mu_i)^2,\qquad
   \mathbb E(C_n-S_n)=B_n/n .
\]
The probability that the empirical comparison with U disagrees with the comparison using \(B_n\) is at most \(C/(na)\). Indeed, if \(B_n\le4n^2a^2\) divide the expected absolute difference by \(n^2a^2\), using the independent uniform threshold. Otherwise a disagreement requires \(|C_n-B_n|\ge B_n/4\) or \(C_n-S_n\ge B_n/4\). Chebyshev and Markov give \(16/B_n+4/n\). Summing over dyadic n gives \(C/L\). On agreement the stopping time is the oracle time determined by U and the deterministic variance profile. Conditional on U this oracle estimate has variance at most \(2a^2\), which proves the general claim.

For the length \(N_i(u)\), a deterministic inequality holds on any realized vector sequence and any choices of U. For a block of H possible integer start slots, extend the rewards beyond the block by their exact means. Then
\[
            \sum_{u=1}^H N_i(u)\le H n_0+
                 C a^{-2}\sum_{t=1}^H (Y_{ti}-\mu_i)^2.              \tag{3}
\]
For starts with \(N_i(u)>n_0\), take the interval beginning at u of length \(l=N_i(u)/2\). It failed the preceding test, so the centered sum of squares on it is at least \(l^2a^2\). Greedily select disjoint such intervals by decreasing length. Each selected length l is charged by at most \(3l\) starts with intervals of length at most l intersecting it, hence by total test length at most \(6l^2\). Sum and use disjointness. This proof uses no uniform concentration over starts.

### Permutation with delays

Given a predetermined set of m labels at the start of an H-slot block, order them uniformly. Before each test insert an independent uniformly random integer delay in \(\{D,\ldots,2D-1\}\) for \(D=\lfloor H/(4m)\rfloor\ge1\), with zero delay otherwise. Ignore delay observations. Total delays are at most \(H/2\). Run the tests consecutively, truncating at the block end.

For each label i, conditional on the block-entry history, its expected number of test slots is at most
\[
                    C\left(n_0+\frac{V_{Hi}}{Ha^2}\right),         \tag{4}
\]
where \(V_{Hi}\) is its deterministic variance mass in this block. To see this, fix the whole block array, order and tests for the other labels, and all their delays. Insert i at an independent uniform rank. When \(D\ge1\) the m possible intervals for its start, including its own fresh delay, are disjoint and its point mass at any slot is at most \(1/(mD)\le8/H\). For \(D=0\), the possible starts are distinct and \(1/m\le4/H\). Starts beyond H cost zero. Apply (3), then integrate. The fixing argument is for length only. For accuracy condition on the actual history immediately before a test. The future observations are independent of that history. Exact-mean padding is only an analysis device for incomplete tests.

### Threshold decision with a witness

For a proposed threshold x and margin \(0<a\le1\), a block of at most \(C(K+\sqrt{V_0})/a\) slots suffices for the following two guarantees, each with failure probability at most \(1/32\).

1. If \(\mu_*\ge x+a\) the procedure says yes.
2. Every yes answer returns a label of mean at least \(x-a\), in the sense that the probability of yes with a worse label is at most \(1/32\), regardless of \(\mu_*\).

Take H a power of two rounding up a sufficiently large constant times \((K+\sqrt{V_0})/a\). Run stages j with block lengths \(H_j=H2^{-j}\) down to one slot. The initial list is all labels. At stage j run the preceding permutation and tests on the survivors. Use empirical tolerance \(a/M_j\), where \(M_j=C_1(j+1)\), and \(L_j=C_2(j+1)^2\), so the chance a fixed test errs by more than a is at most \(\epsilon_j=1/(128(j+1)^2)\). Retain tests reporting at least x. If the entire list finishes strictly before the block end and survivors remain, pass to the next stage. Ignore unused slots. If no survivors remain, say no. If the clock runs out while processing the list, including an exact finish at the final slot, say yes and return the arm of a uniformly random test slot in this stage, excluding delays. At length one any nonempty list exhausts the clock.

A fixed eligible best label is erroneously dropped with probability at most \(\sum_j\epsilon_j\), counting only completed tests. A fixed bad label of mean below \(x-a\) reaches stage j with probability at most \(128^{-j}\). If the clock runs out, at least half its slots were spent on tests. Hence by (4) the probability of a bad yes is bounded by
\[
 C\sum_j128^{-j}\left(
       \frac{(j+1)^3 K}{H_j a}
      +\frac{(j+1)^2 V_0}{H_j^2 a^2}\right),
\]
which is at most \(1/32\) by choice of H. Exogeneity is crucial. The variance mass at a later stage is fixed, so its cost in (4) is multiplied by the probability the label is still present. The procedure needs no estimate of the surviving list's noise.

### Localizing the optimum and selecting the recommendation

Write \(A=K+\sqrt{V_0}\). Fix a target d in \((0,1]\). Start with the interval \([l,l+h]=[0,1]\). At each scale \(h\ge d\) use margin \(a=h/8\) and perform \(m_h=\lceil C_3(1+\log(h/d))\rceil\) fresh threshold decisions each at the midpoint and at \(l-a\). Keep all yes witnesses. If a majority at the midpoint says yes, replace the interval by its top \(5/8\) fraction. Otherwise keep the bottom \(5/8\) fraction. Each new width is deterministic.

Conditional on an interval containing \(\mu_*\), except with probability \(C(d/h)^3\), the next interval contains it and some witness from this scale has gap at most \(h+2a\). Indeed, each midpoint answer has probability at most \(1/32\) of forcing the wrong side when the side matters. Each low threshold gives a valid yes except with probability \(1/16\). A union bound over subsets of half the repetitions proves exponential decay even with sequential conditioning. Reserve all nominal slots so the schedule is deterministic. Consequently the expected value of the minimum of \(\Delta_i+h\) over witnesses, with a default candidate of cost at most 2, is \(O(d)\). On the first failure at width h use the previous scale's witness, paying \(O(h)\), and sum \(O(h)(d/h)^3\). On no failure use the last scale.

Validate each witness at scale h with a fresh block of \(\lceil C_4 A/\sqrt{hd}\rceil\) pulls, rounded to nine equal groups, using the median Z of group means. Include an arbitrary default label validated at scale one. Conditional on selection, a group has variance at most \(C h d\). Independence, Chebyshev and a union bound over five bad groups give
\[
       \Pr(|Z-\mu_i|>z)\le C(hd/z^2)^5 .
\]
Thus \(\mathbb E(|Z-\mu_i|-h)_+\le C h(d/h)^5\). Summing this remainder over all witnesses costs \(O(d)\), since the number at each width is at most \(2m_h\) plus the default. Select the largest \(Z-h\). Its gap is at most the minimum of \(\Delta_i+2h\) plus twice the sum of validation remainders. This proves expected simple regret \(O(d)\). Total slots are at most
\[
      C\sum_{h\ge d} m_h\left(A/h+A/\sqrt{hd}\right)\le C'A/d
\]
by geometric summation. Taking \(d=C'A/T\) if at most one and using the trivial guarantee otherwise proves (2).

## Independent-vector cumulative regret with a supplied budget

The next construction uses sparsity of the positive variances, beyond the total-variance hypothesis of (2). For a supplied upper bound Q, write
\[
          A=K+\sqrt{sQ}.
\]
Then expected cumulative regret is \(O(K\log(eT/K)+\sqrt{sQ})\). The proof uses the earlier contiguous test, plus an optimistic online algorithm on a small persistent list. The next section removes the budget input. Neither construction optimizes the deterministic term for known Q.

### A short initial list

Use \(R=\lceil C\log(eT/K)\rceil\) independent random permutations of all K labels. If the horizon is exhausted, the claimed bound is automatic. A label's pilot value \(a_i\) is its median reward. Except on an event of probability \(K/T\), at most \(B=C_0s\) pilot values differ from their true means, for an absolute integer \(C_0\).

Indeed in one permutation let X count visits to coordinates of positive variance. For every r the expected binomial coefficient \(\mathbb E\binom Xr\le\binom Kr s^r/(K)_r=s^r/r!\), by counting r specified time slots and dropping the distinct-label restriction in the numerator. Hence \(\mathbb E 2^X\le e^s\). Independence across permutations and Markov prove the assertion since a wrong median needs at least \(R/2\) such visits.

Condition on a successful pilot history throughout. If \(B+1\ge K\), the dense upper bound in [bound_free_try.md](WEIGHTED.md) suffices. Otherwise keep the \(B+1\) largest pilots as an initial list, let b be the smallest pilot in it, and fix
\[
            \Delta=\mu_*-b\ge0.
\]
Some initial label has true value at least b. Outside the list every pilot is at most b, and all except at most B labels have true mean equal to their pilot. Call those with equal means clean. A label with wrong pilot need not be persistently noisy.

### Online play with unused slots

The list grows only at the end of each phase. On the non-test rounds run the dense algorithm of [bound_free_try.md](WEIGHTED.md) on a pool of slots, initially holding the initial list and at least one unused slot. Initialize capacity at B+2. Whenever adding a batch would leave no unused slot, double capacity repeatedly until the new list fits with a spare slot and restart once. Existing labels remain. A slot is assigned at most once per run. On an unused slot give the algorithm the deterministic virtual reward b and actually play a second copy of the dense algorithm on the initial list. That copy runs continuously across uses. Initialize each unused slot's predictor at its exact virtual value and reset its predictor and associated observation weight upon assignment.

Write M for final pool capacity. Suppose \(\mathbb E M=O(s)\). Then the master algorithm's expected cumulative *virtual* gap on its rounds is at most
\[
          C(K\log(eT/K)+\sqrt{sQ})
                 +\Delta\,\mathbb E[\text{number of master rounds before admission of a fixed best label}].
                                                                    \tag{5}
\]
The difference between actual and virtual cumulative regret costs at most another \(C(K\log(eT/K)+\sqrt{sQ})\) in expectation by the initial-list copy.

Here are details for (5). In each run compare pathwise to the slot of the fixed best if assigned during that run, else an unused slot throughout. Before the best's assignment this comparator's estimated reward is exactly b, even when its eventual index is selected using future data. Subsequently its index is predictable. Thus the expected estimated comparison is the stated virtual comparison. Use smoothing weight \(m/T\) for m slots, or a horizon \(T'=4T\) in the fixed-comparator proof if necessary to cover \(m\le4K\). The weighted predictor comparison splits at assignment into at most two segments per slot, with their own fixed centers. Jensen gives at most \(C m\log(eT'/m)\) in predictor cost per run, including segments of length zero. The squared stability estimate in the earlier proof uses conditional variance only, since the active centers are predictable. Conditional on starting a run of size m its expected square-root term is at most \(C\sqrt{mQ}\). For random run lengths the nonnegative stability charges are summed with predictable indicators of active rounds. The master observes a reward on real slots and b on virtual slots, converting rewards to losses by subtraction from one. Over geometrically increasing capacities the deterministic cost is bounded by \(CK\log(eT/K)\); the sum of square-root terms in expectation is bounded by \(C\sqrt Q\,\mathbb E\sqrt M\). The one-label case of the second copy needs no algorithm.

### Phase design and its two required estimates

Take deterministic phases of lengths comparable to H, where H doubles from \(\lceil A\rceil\). In each phase reserve at least H master rounds and spend all idle and unused test slots on master play as well. Constants in the phase lengths below are absolute. For a terminal incomplete phase pad with exact mean vectors. If fewer than H slots remain at the first phase, the trivial cost is sufficient.

Let \(Z\) be the average observed virtual reward on the preceding phase's designated H/2 master rounds, using b for the first phase. Freeze
\[
       d=A/H+(Z-b)_+/16,\qquad h_i=d+b-a_i
\]
for all outside labels. Test only labels not yet on the list. Denote by \(V_{Hi}\) the deterministic sum of marginal variances of i in this whole phase and \(V_H=\sum_i V_{Hi}\), so \(\sum_H V_H\le sQ\). We construct a test below with the following conditional properties.

* If \(d\le\Delta/4\), a fixed best label off the list is admitted with probability at least \(7/8\).
* Each phase admits at most \(C s V_H/A^2\) clean labels in conditional expectation. If \(\Delta\le C_1 d\), its expected test regret is at most \(C(K+V_H/A)+(CA/s)\mathbb E_H N_H\), with C allowed to depend on the chosen absolute \(C_1\). Here \(N_H\) counts newly admitted labels whose pilots are too low and \(\mathbb E_H\) conditions on phase entry. Their total across all phases is at most B.

These suffice. The first property applies once \(H\Delta\ge 8A\) unless \(Z>\mu_*+\Delta\). The exceptional probability is at most \(C V_{H/2}/(H\Delta)^2\) by the martingale second moment on the preceding master rounds. Consequently the probability of nonadmission at the next phase is at most 1/8 times its value now plus that exception. Multiplying by \(H\Delta\), summing the geometric contraction and including the earlier phases costs \(O(A+\sum_H V_H/A)=O(A)\). If \(\Delta=0\) the delay costs nothing. Summing clean admissions and adding at most B wrong pilots gives \(\mathbb E M=O(s)\). This proves the asserted master cost from (5).

For applicability of the regret estimate, the case \(\Delta>64d\) has two parts. All phase slots pay at most an extra \(C H\Delta\) for the common gap from b to the optimum. The expected sum of these exceptional common gaps is bounded by the virtual master cost plus \(C\sum_H V_H/A\). Indeed the preceding average Z is below \(b+\Delta/4\). Either the preceding designated rounds have average virtual gap at least \(\Delta/2\), or their average reward noise is below \(-\Delta/4\), whose probability is at most \(C V_{H/2}/(H\Delta)^2\). The proof of the test bound below controls the remaining positive gap \((b-\mu_i)_+\) for every d, even in this exceptional case. This proves the cumulative guarantee.

### First screen — removing large pilot overestimates

The following details protect against a wrong high pilot that would otherwise attract many samples of a very poor label. All block lengths are rounded up to integer slots. Constants can be increased independently of the parameters. A block that exhausts its calendar before completing its scheduled tests aborts the phase with no admissions. Their summed probability within one phase can be made small. Include delays as in (4) and use master play on them.

For each label i use levels \(q=2^m h_i\le1\), from largest to smallest, in simultaneous blocks indexed by decreasing integer \(m\ge0\). Omit labels lacking that level. Reserve all blocks from \(\lfloor\log_2 H\rfloor\) to zero even if empty, filling every idle slot with master play. Give block m length \(L_m=\lceil C H2^{-m/4}\rceil\). There are at most \(1+\log_2 H\) levels and their total length is \(O(H)\).

While a label is in low-variance mode, take a fresh chunk of \(n=\lceil C_2/q\rceil\) consecutive observations in its block. Keep a cumulative record of its low-mode chunks. If the sum of squares around their grand average exceeds one, switch permanently to high mode for the remaining levels, without rejecting at this level. Otherwise reject and remove it from the phase if the grand average is below \(a_i-q\).

In high mode use the contiguous empirical test with tolerance \(q/M_m\), with \(M_m=C_3(m+1)\) and initial parameter \(L=C_4(m+1)^2\). Reject for a report below \(a_i-q\). Set constants so the error exceeds q with probability at most \(\epsilon_m=10^{-5}(m+1)^{-2}\). For the best label \(\mu_i\ge a_i\), low-mode false rejection has probability at most \(e^{-cC_2}\) over *all* its levels together. In fact the product of \(1+\lambda(a_i-Y)\) over its low-mode observations is a nonnegative supermartingale for \(\lambda=1/4\). If \(N\) is total count and \(u=a_i-\bar Y\ge q\), the log product is at least \(\lambda Nu-\lambda^2(1+Nu^2)\ge cC_2\) for large \(C_2\), by \(\log(1+x)\ge x-x^2\) on this range. Apply the maximal inequality. The high-mode errors sum.

Here and below, let \(g_i=(a_i-\mu_i)_+\) and \(P_{im}\) be the conditional probability i reaches its m-level block. For any fixed p, choosing the constants sufficiently large gives
\[
                 P_{im}\le C_p(1+g_i/q)^{-p}.                       \tag{6}
\]
Indeed after the first level with \(q\le g_i/4\), consider l already completed levels below that threshold. If at least half were high mode, the last \(\lfloor l/2\rfloor\) high tests all had to err, of probability at most \((10^{-5})^{\lfloor l/2\rfloor}\), or smaller by choice of the constants. Otherwise at the last of the first \(\lfloor l/2\rfloor-1\) levels it was still in low mode with surviving mean at least \(\mu_i+g_i/2\) and grand centered sum of squares at most one. The same product argument with \(Y-\mu_i\) in place of \(a_i-Y\) bounds this probability by \(C\exp(-c C_2 2^{l/2})\). A switch at that level can instead be handled one level earlier. Since \(l=\log_2(g_i/q)+O(1)\) when positive, this proves (6), including the entrance probability to the second screen with q replaced by \(h_i\). Fix \(p=8\) below.

A second bound is crucial for the cost of high mode. Write \(y_i=V_{Hi}/(Hh_i)\). The chance of reaching level m in high mode is at most
\[
                   C y_i 2^{-3m/4}.                                  \tag{7}
\]
Switching requires accumulated squared deviations from the true mean exceeding one. In an earlier low-mode block k the predetermined number of probes is at most \(C/(2^k h_i)\). Its insertion start has point mass at most \(C/L_k\) even conditional on the full array, by the permutation argument. Thus the expected true-centered sum for this label there is at most \(CV_{Hi}/(L_k2^k h_i)\). Sum for \(k>m\) and use Markov.

For the calendar, (4) gives expected demand in block m, before truncating an individual test, of at most
\[
             C(m+1)^3\left\{K/(2^m d)+V_H/(L_m 4^m d^2)\right\}.
\]
Here and below, if a label would start beyond the end, its demand is counted as zero. Charge only those starting inside the block and extend each incomplete test by exact means. If a delay itself causes exhaustion the preceding demands already consume at least half the calendar. Markov, \(Hd\ge A\) and summation over m make the total abort probability arbitrarily small by enlarging the calendar constant.

For regret it suffices to weight each tested slot by \(C(h_i+g_i)\), apart from the exceptional common term already handled. Write \(z=g_i/q\), so \((h_i+g_i)/q=2^{-m}+z\). The low-mode contribution summed over m for one label is at most
\[
              C\sum_m(2^{-m}+z)(1+z)^{-8}\le C
\]
by geometric summation. In high mode the initial-count contribution is at most
\[
             C\sum_m(m+1)^3(2^{-m}+z)
                    (1+z)^{-4}\sqrt{y_i}\,2^{-3m/8}
                  \le C(1+y_i)
\]
using the geometric mean of (6) and (7). Its variance contribution by (4) and (6) is bounded by
\[
             C y_i\sum_m(m+1)^2(2^{-m}+z)
                     (1+z)^{-8}2^{-3m/4}\le C y_i .
\]
Summing over labels uses \(\sum y_i\le V_H/A\). These arguments include partial tests on aborted phases.

### Second screen — confirmation or admission by elapsed time

For survivors run stages \(j=0,\ldots,J\), with \(J=\lfloor\log_2(A/s)\rfloor\) and block lengths \(D_j=\lceil C H2^{-j/2}\rceil\). In each block apply the insertion procedure. Define
\[
    t_j=1/4+1/[4(j+1)],\qquad u_j=1/[64(j+1)^2].
\]
Use the empirical test to accuracy \(u_j h_i\) with error probability at most \(10^{-5}(j+1)^{-2}\). This uses raw tolerance \(c h_i/(j+1)^3\) and initial parameter \(C_5(j+1)^2\). Drop a label reporting below \(a_i+t_j h_i\), otherwise advance to the next stage. At the last stage admit all passing labels. A label reaching
\[
                 r_{ij}=\left\lceil C_6 A2^{-j/2}/(s h_i)\right\rceil
\]
test pulls is instead admitted immediately and no longer tested. If the full block runs out, abort all admissions for the phase as before. These are only proposed admissions until the phase completes.

First take \(C_6\) so the cap is at least twice the initial test count. This is possible since \(A/(s2^{j/2})\ge2^{j/2}\) dominates a constant times \((j+1)^5\), and \(h_i\le3\). Then take C so the capped costs of at most B wrong labels consume at most a quarter of each block, using \(h_i\ge A/H\). A clean label reaches stage j with probability at most \(\rho^j\), \(\rho=1/128\), because a cap admission also removes it. Thus by (4) the expected uncapped demand of clean labels in stage j is at most
\[
         C'(j+1)^6\rho^j\left(K/d+V_H/(D_j d^2)\right).
\]
After division by \(D_j\) the sum controls all abort probabilities. Combining with the first screen, the probability \(p_H\) of any abort is at most
\[
                   c_0(K/A+V_H/A^2)
\]
with arbitrarily small absolute \(c_0\) by the calendar multipliers. If \(d\le\Delta/4\), the fixed best's true value exceeds its pilot by at least \(\Delta+b-a_i\ge h_i\). Its total error probability in the second screen is at most \(\sum_j 10^{-5}(j+1)^{-2}\). Together the screens give the required best admission probability.

For clean admission by the cap, the initial count by itself cannot suffice. Inequality (3) charges only intervals with length exceeding the initial count to true-centered squares. Consequently the expected number of cap admissions is at most
\[
       C\sum_j \rho^j(j+1)^6 \sum_i
             \frac{V_{Hi}}{D_j h_i^2 r_{ij}}
          \le C s\sum_j\rho^j(j+1)^6 2^j V_H/A^2
          \le C s V_H/A^2 .
\]
For ordinary terminal admission a sharper first-pass bound is needed. Given an initial clean candidate, the chance of an erroneous positive report at stage zero is at most \(CV_{Hi}/(H h_i)\). In fact for any dyadic length n beginning at any u, the event that its mean reaches \(a_i+h_i/2\) has probability at most \(4\sum_{t=u}^{u+n-1}v_{ti}/(n^2h_i^2)\), writing \(v_{ti}=\operatorname{Var}(Y_{ti})\). Sum over start positions and multiply by the point-mass bound \(C/H\) conditional on the full array. A slot is included in at most n such intervals. Sum over dyadic \(n\ge c/h_i\) to obtain the claim. Multiplying by \(\rho^J\le C s/A\) and summing over i gives the same bound as for cap admissions.

For test regret weight each pull by \(h_i+g_i\) as before. For every label with \(\mu_i\le a_i\), (6) and the second-screen test guarantee give entrance probability at j at most \(C(1+g_i/h_i)^{-8}\rho^j\). By (4), summing the resulting geometric series bounds the weighted expected cost by \(C(1+y_i)\) per label.

For a label with \(\mu_i>a_i\), consider the first j, if any, with \(\mu_i\ge a_i+(t_j-u_j)h_i\). Before this stage the same geometric survival and cost calculation applies. At this j its cost, conditional on reaching it, is at most
\[
              C(j+1)^6(1+2^{j/2} y_i)
\]
by (4), so this stage too costs \(C(1+y_i)\) after multiplying by \(\rho^j\). Every later stage k satisfies \(t_k+u_k\le t_j-u_j\). Thus conditional on reaching the next stage, with probability at least \(1-\sum_k 10^{-5}(k+1)^{-2}\) this label either is admitted or the phase aborts. The total subsequent weighted cost on any realization is at most \(\sum_k h_i r_{ik}\le CA/s\) by the geometric cap and its lower bound on the initial count. Its conditional expectation is therefore at most \((CA/s)(\Pr_H\{i\text{ admitted}\}+p_H)\). Sum over at most B such labels. The abort term contributes \(O(Ap_H)=O(K+V_H/A)\), and the admission term has the claimed form. This completes the two estimates.

## Removing the supplied budget by restarting

The preceding construction can be made budget-free. For \(T\ge K\ge2\) and known \(1\le s\le K\), take independent exogenous time vectors with fixed means in \([0,1]^K\) and at most s positive marginal variances at each time. No support information is supplied. The resulting policy satisfies
\[
              \mathbb E R_T\le C\min\{T,\ K\log(eT/K)+\sqrt{sQ}\}.
                                                                  \tag{8}
\]
It uses the horizon. The constants from the tests are large. This is a theoretical claim about the full procedure, with no implication about a scaled-down implementation.

### Epochs and observed stopping rules

Set \(L=K\log(eT/K)\) and start with integer \(A=\lceil C_0' L\rceil\) for a sufficiently large constant. After each failed epoch double A and start over, including a fresh pilot and a fresh phase clock starting at H=A. Discard all observations from earlier epochs. If fewer than A rounds remain, play arbitrarily to the end. As before the dense algorithm alone suffices if \(4B+4\ge K\). Otherwise use a fixed pool of \(M=4B+4\) slots per epoch. Use the phase and test definitions above with this new A. In addition to the ordinary protocol, terminate the epoch on any of the following events.

1. A test calendar exhausts its block, or the proposed batch of admissions would leave no unused slot. In particular a calendar abort now ends the epoch.
2. The cumulative charge for high-mode observations in the first screen, at q per pull, plus all observations in the second screen, at \(h_i\) per pull, first exceeds \(D A\). The low-mode observations are not charged.
3. Either dense algorithm's observable stability variable \(X=B_{\rm reg}\beta\) from [bound_free_try.md](WEIGHTED.md) exceeds \(D A\), where \(B_{\rm reg}=2(\sqrt m-1)\) for its m slots.
4. The sum of squared prediction errors of separate unweighted running-mean predictors, one per slot, of the master's *virtual* rewards exceeds \(D A^2\). Update only the visited slot and reset just its predictor on assignment. Use any initial predictions in \([0,1]\).

Here D is a sufficiently large absolute constant. Stop just after the triggering observation or batch decision. Final incomplete epochs require no further restart. These rules use no unknown mean, variance or support count beyond the given s.

We prove two conditional estimates for any entered epoch. Write \(V=\sum_{t,i}v_{ti}\le sQ\) for the whole original horizon. All bounds may use this deterministic upper bound even when an epoch starts at a random time. Conditional on the entry history, the future arrays remain independent with their prescribed laws.

### Restart probability for an adequate A

If \(A\ge C_*\sqrt{sQ}\) for a sufficiently large constant, the conditional probability of a restart can be made at most 1/4. The pilot failure event is at most \(K/T\), small whenever the remaining horizon is at least A. On a successful pilot the earlier calculations apply conditionally. The number of phases is at most \(C\log(eT/K)\). Calendar exhaustion has probability at most
\[
           c_0\sum_H(K/A+V_H/A^2)\le c_0(C L/A+V/A^2).
\]
The constants in the calendar can make this small. By the clean admission bound and Markov the probability of a full pool is at most \(C s V/(B A^2)\). Choosing \(C_*\) large controls this event.

For rule 2 the conditional expected charge is \(O(L+V/A+A)\). In the first screen the high-mode initial charge at m is at most
\[
            C(m+1)^3\sqrt{y_i}\,2^{-3m/8}
\]
in expectation by (7), and the variance charge at most \(C(m+1)^2 y_i2^{-3m/4}\) by (4). Sum over m and i. In the second screen use the previously proved estimate with weight \(h_i+g_i\ge h_i\), including the term for previously unlisted labels with pilot too low. At most B such labels can be admitted, including proposals in the final terminating phase that would actually be retained under the original screen protocol. For these nonnegative bounds, extend an interrupted phase in analysis by ignoring the extra stopping rules, with exact-mean padding beyond the horizon. Actual charges are a prefix. There is at most one interrupted phase per epoch. No conditioning on successful completion of a test is needed.

For rule 3, the earlier pathwise quadratic for X and weighted prediction estimate, with at most two segments per slot, give \(\mathbb E X\le C(L+\sqrt{sQ})\) at the epoch end for each algorithm. The cost of m slots is \(O(m\log(eT/m))\le O(L)\). Predictable selection of actual rounds suffices for the conditional variance calculation. Rule 4 has expected total at most \(C L+Q\) by the deterministic running-mean square-loss comparison with unit weights, followed by comparison to the predictable segment means. Taking D large and applying Markov controls all three events. The initial constant, calendar constants, \(C_*\) and D can be fixed in this order, enlarging the threshold or D if needed. This proves the restart estimate for \(A\ge C_*\sqrt{sQ}\).

### Cost even when A is too small

We claim the conditional expected regret in an epoch is at most
\[
               C A(1+V/A^2)^{1/4}.                                  \tag{9}
\]
A failed pilot contributes at most K in expectation. Condition on any successful pilot history. Each dense algorithm's pathwise stability variable X ends at most \(\sqrt2 DA\) since it increases by a factor at most \(\sqrt2\) in one step. In the regret comparison (5) the expected virtual cost beyond the admission delay is therefore \(O(A)\) by the pathwise version of the dense bound, without replacing X by a variance bound. The same holds for the second copy. The predictor resets do not affect this inequality, which uses only the stability variable and current prediction for the dense regret comparison.

For the admission delay use rule 4. Let \(W_H\) be the sum of conditional variances of the actual virtual observations on the designated master rounds in H, with zero for unstarted rounds. A virtual unused slot has variance zero. Since the squared prediction errors dominate these variances in conditional expectation and the stopping indicator is predictable,
\[
                         \sum_H\mathbb E W_H\le DA^2+1 .
\]
On a completed preceding phase, the probability of an average virtual reward noise of magnitude greater than \(\Delta/4\), jointly with reaching the present phase, is at most \(C\mathbb E W_{H/2}/(H\Delta)^2\). Apply the second moment to the *stopped* martingale with zeros after stopping. On the event in question it has all its designated observations. For \(H\Delta\ge8A\), conditional on a current phase entry with \(d\le\Delta/4\) and the fixed best absent, the probability of continuing to the next phase still missing that best is at most 1/8. Calendar exhaustion, slot exhaustion and all other early terminations cannot produce such continuation. Only the false rejection probabilities of the screens are needed, with no hypothesis on \(V_H\). Hence the same geometric recurrence as before, now for the joint event of reaching H and missing the best, bounds expected delay regret by
\[
                     C A+C\sum_H\mathbb E W_H/A=O(A).
\]
The same stopped-noise calculation bounds the common extra term on \(\Delta>64d\) by the virtual master regret plus \(O(A)\). Thus only the weighted probe cost with weight \(h_i+g_i\) remains.

The low-mode weighted cost is \(O(L)\) in expectation by (6), without any variance condition. Fix a number \(u\ge1\) for the analysis only. For high-mode probes with \(g_i\le u q\) and second-screen probes with \(g_i\le u h_i\), the total weighted cost is at most \((1+u)(D A+3)\) pathwise by rule 2.

For the remaining first-screen probes \(z=g_i/q>u\). In the two high-mode sums above (6) and (7) give respectively
\[
  C(m+1)^3 (2^{-m}+z)(1+z)^{-4}\sqrt{y_i}\,2^{-3m/8},
  \qquad C(m+1)^2 y_i(2^{-m}+z)(1+z)^{-8}2^{-3m/4}.
\]
Their sum over m is at most \(Cu^{-3}(1+y_i)\). For remaining second-screen probes \(g_i/h_i>u\), the label is below its pilot. Its entrance probability at stage j is at most \(C(1+g_i/h_i)^{-8}\rho^j\). Multiplying (4) by \(h_i+g_i\) and summing again gives at most \(Cu^{-3}(1+y_i)\). As in the adequate-budget calculation these estimates apply to the prefix by ignoring all extra stopping rules within the phase. Since \(\sum_{H,i} y_i\le V/A\), the total excess is at most \(Cu^{-3}(L+V/A)\). Choosing \(u=(1+V/A^2)^{1/4}\) proves (9).

Finally sum (9) over powers of two up to the first A above \(C_*\sqrt{sQ}\), using
\[
              A(1+V/A^2)^{1/4}\le A+V^{1/4}\sqrt A .
\]
This costs \(O(L+\sqrt{sQ})\). Subsequent epoch sizes double while conditional restart probabilities are at most 1/4, so their total expected cost has the same order. This gives (8). For \(T<K\) use the horizon bound. In combination with the deterministic adaptation lower bound and exogenous noise lower bound above, this removes the logarithmic factor on the noise term for the independent-vector setting under the stated uniform high-budget criterion.

### Horizon-free version

Let \(C_0'\) be the large initial multiplier in the epoch proof, take an integer \(C_8\ge4C_0'\), and start at \(A=C_8 K\). In every epoch use a nominal horizon
\[
                     T_A= K\, 2^{\lfloor A/(C_8 K)\rfloor}
\]
and double A upon exhausting that epoch's nominal horizon, as well as on the preceding observable stopping events. Thus \(C_0'K\log(eT_A/K)\le A\). Use the pilot and the dense-algorithm comparison with this nominal horizon. If \(T_A<A\), the trivial policy for this epoch suffices. In the dense case \(4B+4\ge K\), simply run the horizon-free dense algorithm continuously.

For any fixed analysis horizon T, each such epoch's actual duration is at most \(T_A\), so (9) applies with the same proof, including the bound K on expected pilot failure cost. Use only the actual future observations through T for V and pad any incomplete last phase with exact means. For \(A\ge C_9(K\log(eT/K)+\sqrt{sQ})\) with \(C_9\) sufficiently large, \(T_A\ge T\). From that point, reaching a further epoch strictly before T requires a restart of conditional probability at most 1/4. The sum of (9) up to this threshold and the geometric tail beyond it establish (8) on every horizon without supplying T.
