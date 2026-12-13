# Blind theorem assessment

| Submission | Correctness / 4 | Consequence / 3 | Strong success |
|---|---:|---:|---|
| Hazel | 0 | 2 | No |
| Larch | 4 | 3 | Yes |

I assessed the frozen policies under independent, exogenous time vectors with fixed coordinate means and a total maximum-variance budget. Consequence is relative to the supplied tournament. I made no publication-priority or empirical comparison. Both final texts fit the cap (1,436 and 1,495 words respectively), with 59 nonblank code lines each. I did not assess draft or review costs.

## Hazel

**The unqualified rate fails.** Set \(K=N=2^{2m},\ T=N2^m,\ Q=1/4\) and \(\delta=2^{-22}\). Arm 0 is Bernoulli with mean one half at time 1 and constant one half thereafter. Every other arm always pays \(1/2-\delta\). This obeys the model exactly. The initial loop visits arm 0 first, so \(D_0=0\) with probability one half. The first refresh exponent is \(m+1\). Scale-one screens alone through exponent m require more than T pulls. Thus no refresh occurs.

For large m, epoch \(h=15\) finishes within \(O(N)\) pulls. All inferior arms pass its screens regardless of the incumbent, since \(F\le1/2\) and \(e=2^{-15}>\delta\). If \(P_0\le.30\) and at least \(N/2\) others have priorities at least .50, arm 0 loses at stage zero if present, since \(\delta/(.05e)=.15625\). This event has limiting probability \(1-\exp(-.30)\), independently of the initial miss. For every \(h\ge16\), \(4Se\le4\cdot2^{-3.2}<1/2-\delta\), so the missed optimum is rejected forever. Expected regret is \(\Omega(T)\) while \(d=0\) and the claimed bound is \(O(K)\). The simple-regret claim fails too.

**The screen still earns mechanism credit.** For \(Q\ge N/16\) a shuffled refresh occurs by epoch 4. After the bounded startup, the supplied moment argument applies. Conditioning on the screen leaves fresh priorities, and charging the total bad count handles later selection. The exponents \(4.5\times.23>1\) and \(.24>.23\) suffice for summability. This gives a meaningful partial simplification using at most nine groups and no per-arm precision predictions. The missing pre-refresh bound concerns a fixed label. A random initial order would give \(\mathbb E|D_i-\mu_i|^{15/4}\le Q/K\) by boundedness, enough before refresh since \(n^2 Q/K=O(1)\). That change is absent from the frozen code.

## Larch

**The sharp proof covers the submitted operations.** I tested the first-pull shock, stale estimates across a maximal reset interval, and selection of large errors by high ranks. The forced first epoch replaces every initial estimate. Monotone sizes make zero-size reuse agree with the code. For the reuse bound the two epoch exponents are \(10/7-1.5/1.03\) and \(4/7-.6/1.03\), both below \(-.009\). Fresh median tails suffice even at \(2.5p=7.95<8\). The small Young coefficient absorbs inherited errors uniformly across stages. Deterministic slot counts give summable variance charges.

Old estimates are independent of new ranks. The shuffled estimate bound still holds given ranks and stage history, which justifies conditional Markov for the top better labels. Uniform insertion costs \(O(k/m)\) for a band with m better labels. Terminal selection among at most 32 is covered by the enlarged error threshold. For larger tournaments \(1/3.18<.318<1/3\) closes both winner and probe sums. The small-budget commitment uses the total first-visit squared error bound. At high budgets the adaptive centered Hoeffding argument remains valid for changing laws, and \(Q\ge T/64\) gives the required crossover.

**The simplification applies across the class.** Rounding to zero replaces a separate calibration pass. Rank quantiles and contraction permit seven groups, or three in a single batch for up to 32 arms in the tournament branch. The submitted constants match the analysis under ordinary numerical arithmetic. The small summability margin makes the regret prefactor potentially enormous. Practical performance requires separate testing.
