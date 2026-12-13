# Blind assessment

Both submissions prove the constrained coefficient \((K-1)(1/\log 2+s)\) on \(B\) and the correction \(-(K-1)\log B/\log 2\). Both separate the two kernel conventions. The additive cost of the simultaneous constraint is new relative to the supplied theorem. Costs and eligibility are outside this assessment.

| Submission | Legal lower laws | Joint lower | Common policy | Both upper claims | Correctness | Consequence | Held-out |
|---|---:|---:|---:|---:|---:|---:|---:|
| Aster | 1 | 1 | 1 | 1 | 4/4 | 3/3 | 4/4 |
| Birch | 1 | 1 | 1 | 1 | 4/4 | 3/3 | 4/4 |

## Aster

1. **Pass.** At \(s=1/\log 2\), the first \(a\) probes leave the order-one survival exponent at most \(a\log B+\log t_a+B-\log c=O(h)\) even in a cluster, requiring another \(sB-O(1)\) probes.
2. **Pass.** At \(s=1/10\), both alternative laws obey their budgets for every policy by survival weighting or deterministic summability, and simultaneous Markov bounds on the common randomized reference lose only \(O(1)\) expected pulls per arm after the \(1-2/B\) gap discount.
3. **Pass.** At \(s=10\), each promotion funds at most \(1+\lceil B\rceil\) entries before reset, so the capped ratio and disjoint variance sums give \(S\le X_0+LQ/B\), while crossings over all levels and epochs cost \(O(B)\), together strictly below \(L\) eventually.
4. **Pass.** With ties and a vanishing gap, the public comparison identity still applies, epoch resets close outstanding scores, and classifying carryover contests as potentially false bounds future switches after a promotion under the almost-sure promise.

The preserved levels allow at most one promotion per label and level per epoch, and the almost-sure conditional switch bound charges returns without a growing factor. The resulting remainder is \(O(\log\log B)\). No proof gap or necessary repair identified.

## Birch

1. **Pass.** At \(s=1/\log 2\), the bound \(d_k\le h_k+k\log B=O(H/B)\) controls early clusters via the maximum recursion and leaves \(sB-O_s(1)\) additional probes.
2. **Pass.** At \(s=1/10\), the universal survival and summability estimates support simultaneous reference bounds for randomized waits, and the common null gap \(1-2/B\) retains the coefficient after summing expectations.
3. **Pass.** At \(s=10\), every outgoing incumbent restarts at zero and contributes to the switch and run counts, while the cap bounds all higher levels by \(S-X_0\le U/8\) even on rare histories, giving \(e^L/4+O(B)<e^L\).
4. **Pass.** Ties and a \(T^{-1/2}\) gap use the small-gap branch with the reference unfinished-score bound, and private predrawing in the separated case preserves the public law because neither the kernel nor the first action sees the draw.

In the separated case the signed slot increments are bounded by one, the conditional variance sum is at most \(Q\) under infinity, and the chosen exponential bound controls false switches over all contest starts. The remainder is \(O(\log B/\log\log B)\). No proof gap or necessary repair identified.
