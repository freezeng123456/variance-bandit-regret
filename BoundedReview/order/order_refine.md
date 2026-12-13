# Two schedules close the additive gap

Use the notation of the [problem](problem.md) and put \(h=H/(sB)\), \(L=e^h\). At fixed \(K,Q,s\), the constrained value at all sufficiently large horizons is
\[
 \boxed{(K-1)\left(\frac{B-\log B-\log\log B}{\log 2}+sB\right)+O_{K,Q,s}(1).}
\]
The lower bound is already in the [joint lower argument](aster.md), before absorbing the correction into the remainder. Specifically, its \(a=\lfloor\log_2(h/\log B)\rfloor\) gives at least \((K-1)(a+sB)-O(1)\) against the deterministic reference. That proof uses alternatives legal under every policy for their respective promises. The new part is the matching upper bound under the on-policy convention.

## Policy

Use the [paired policy](../reconstruction/THEOREM.md) with two schedules, fast and slow. They have **separate** scores and levels for every label but a common incumbent, initially label one. No warmup is needed. At the beginning of each pair, inspect the empirical mean of the current incumbent's previous first-slot rewards throughout the game. Run the fast schedule if this mean is below \(1/4\) or no such reward exists. Otherwise run the slow schedule. This choice is public and precedes both rewards. The first slot always plays the incumbent. The second makes the chosen schedule's usual fresh draw with probabilities fixed before the first slot. Only the chosen schedule can update scores and promote challengers in this pair.

On a switch, erase both scores of the entering and outgoing labels. Preserve all levels and every other score. Every \(d=\lceil B\rceil\) switches start a new epoch by clearing all scores and levels. Keep the empirical means across these resets. The leftover round, if any, uses the incumbent.

Write \(b_j=(j+1)^{-2}\). In each schedule challenge each other label at its own active level j with probability \(1/A_j\), mutually exclusively. Add the first reward minus the challenger reward to its score on a challenge. Crossing \(+b_j\) inclusively promotes the challenger one level and zeroes its score. Crossing \(-b_j\) inclusively makes it incumbent. The first level n with \(A_n\ge T\) is inactive. All levels start at zero. Put
\[
 C=1+(2^K-1)(1+2K+2KQ),\qquad D=2(1+Q)C,
 \qquad A_{j+1}=b_j^2 A_j\min(A_j,L/B^3)/D.
\]
Use \(A_0=c_0\) for fast and \(A_0=c_0\sqrt B\) for slow, with \(c_0\ge K\) fixed and sufficiently large.

Before the cap, including the first index reaching it,
\[
 2^{-j}\log A_j=\log A_0-\sum_{u<j}2^{-u-1}[\log D+4\log(u+1)].
\]
Choose \(\log c_0\) at least ten above the infinite sum. Then the sizes are increasing with \(A_j b_j^2\ge1\) and \(\sum_{j<n}A_j^{-1/2}=O(1)\). Indeed, before the cap \(\log A_j\ge 10\cdot2^j\), and after it each log increment is \(h-O_s(\log B)\) through any fixed multiple of B in the index. The cap first occurs by \(\log_2 h+O(1)\) for fast and \(\log_2 h-\log_2\log B+O(1)\) for slow. At most \(\lceil H/(h-O_s(\log B))\rceil=sB+O(1)\) further steps suffice, taking that multiple larger than \(s+1/\log2+2\). Consequently
\[
 n_f\le\log_2 h+sB+O(1),\qquad
 n_s\le\log_2 h-\log_2\log B+sB+O(1).
\]
Use arbitrary play at small infeasible horizons.

## Accounting with a common incumbent

Both promises give \(\mathbb EV\le Q\). The reference proof's pair noise and stopped-square identities apply with the predictable indicator of either schedule. A contest is a single label's interval between score resets within one schedule, with intervening pairs in the other schedule contributing zero increments. Count a switch as false if its winning contest encountered no strictly worse incumbent. With F false switches and M total switches, the weighted square bound and the reference segment argument give
\[
 \mathbb EF\le 2KQ\sup_{a\in\{f,s\},j<n_a}(A_{a,j}b_j^2)^{-1}\le 2KQ,
 \qquad M+1\le(2^K-1)(F+1).
\]
Both scores are erased on entry and exit, so every nonfalse return still requires a strictly worse incumbent since the last exit. In particular expected epochs are at most \(1+C/B\). Under infinity the conditional expectation of one plus the number of future switches is at most C at any pair boundary. Treat switches won by any of at most \(2K\) currently unfinished contests as false and use the conditional square estimate for new contests, since the remaining variance is almost surely at most Q. This argument uses only the actual interaction.

For schedule \(a\in\{f,s\}\), define
\[
 W_a=\mathbb E\sum_{\text{pairs in }a}\Delta_J,\qquad
 R_a=\mathbb E\sum_{\text{pairs in }a}(\Delta_J+\Delta_{I_2}),\qquad
 G=\sum_i\Delta_i.
\]
Here J is the pre-pair incumbent. For either promise,
\[
 R_a\le 2W_a+n_a G+O(1). \tag{1}
\]
In fact the extra term beyond \(2W_a\) equals the expected sum of the terminal scores of all contests in this schedule. Each positive crossing contributes at most \(b_j+\Delta_i+|\xi_{\rm last}|\) with the reference centered noise. There is at most one such crossing per label and level per epoch. The gap terms therefore cost at most \(n_a G(1+C/B)=n_aG+O(1)\), the thresholds are summable and the last-noise terms cost \(O(\sum_j A_j^{-1/2})\) by Cauchy–Schwarz level by level. The expected number of crossings per level is bounded, and expected squared increments there sum to at most \(KQ/A_j\). Besides crossings, all unfinished scores erased at switches, epochs or the horizon together cost \(O(1)\) since each is bounded by one and \(\mathbb EM=O(1)\).

For either schedule, fix an optimal label. Let \(N_j\) count entries as challenger in this schedule at level j, including initializations, promotions, returns from incumbency and epoch restarts. Count entries even if the schedule never plays again. Set \(X_j=A_j\mathbb EN_j\). At active levels, the conditional expected score increment for the chosen optimal challenger on this schedule's pairs is \(-\Delta_J/A_j\). Its terminal scores are always at least \(-2\), including erasures caused by the other schedule. Charging inactivity by \(T\Pr(N_n\ge1)\) gives
\[
 W_a\le 2\sum_{j=0}^{n_a} X_j,\qquad X_0=O(A_0).
\]
Write \(V_j\) for the sum of both slots' maximum conditional variances over the pairs of this schedule starting with the specified challenger active at j. Expected promotions out of j are at most \(\mathbb EV_j/(A_j b_j^2)\) by the stopped-square bound and nonpositive drift. Each entry at a positive level descends from a unique promotion in the same epoch. A promotion generates at most \(1+d\) entries, and under infinity at most C in conditional expectation given the history just after promotion. Under infinity \(V_j\le Q\mathbf1_{\{N_j\ge1\}}\), so
\[
 X_{j+1}\le C Q X_j /D\le X_j/2,\qquad
 W_f=O(1),\quad W_s=O(\sqrt B). \tag{2}
\]
Under order one use the other branch of the schedule to get
\[
 X_{j+1}\le (1+d)L\mathbb EV_j/(D B^3),\qquad
 W_a=O(\sqrt B+LQ/B^2).
\]
Disjointness within each schedule gives the last estimate. Equation (1) yields total regret \(o(L)\) under order one, enough for the exact constraint.

## Why only the slow count matters

For any fixed label i and integer \(m\ge1\), the sum of centered first-slot readings of i stopped at the mth such reading or the horizon has second moment at most Q. This is a predictable selection of martingale differences, with expected sum of conditional variances at most Q. Hence for any fixed \(\epsilon>0\), the expected number of pairs whose incumbent has a nonempty first-slot record with empirical error at least \(\epsilon\) is at most
\[
 \frac{KQ}{\epsilon^2}\sum_{m\ge1}m^{-2}.
\]
Indeed the event that m readings exist and their mean errs by that much has probability at most \(Q/(m^2\epsilon^2)\) without conditioning on existence. Each positive record length is inspected at most once per incumbent label since the next first slot adds a reading. Empty records occur at most K times.

Now work under infinity and put \(u=\max_i\mu_i\).

* If \(u\le3/8\), then \(G\le3(K-1)/8\). By (1) and (2) both schedules together cost at most \(3(K-1)(n_f+n_s)/8+O(\sqrt B)\). Its leading coefficient is strictly below the asserted one.
* If \(u>3/8\), the expected number of fast pairs is \(O(1)\). Those with incumbent mean at most \(5/16\) cost at least \(1/16\) each in \(W_f\), while those with higher means have an empty record or empirical error at least \(1/16\). Therefore \(R_f=O(1)\).
* In this latter case, fix an optimal label. If another label has mean at least \(1/8\), then \(G\le K-1-1/8\). This fixed saving in (1) absorbs \(2W_s=O(\sqrt B)\) since \(n_s=\Theta(B)\) (the cap limits each log increment to at most h). Otherwise every wrong incumbent in a slow pair has empirical error at least \(1/8\). Thus \(W_s=O(1)\) directly from the record estimate.

In all cases the claimed upper bound follows, allowing one unit for a leftover round. No gap estimate is supplied to the policy. The argument leaves the bounded remainder, including integer rounding, undetermined.
