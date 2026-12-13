# Independent audit of the two schedules

**Verdict.** I found no failure in the bounded remainder in [the manuscript](order_refine.md), using the public-history model of the [reference theorem](../reconstruction/THEOREM.md) and the horizon-by-horizon constraint of the [joint lower argument](aster.md). In addition, the unconstrained hard-cap value is
\[
 \boxed{\frac{K-1}{\log 2}\big(B-\log\log B\big)+O_{K,Q}(1)},\qquad
 H=\log T,\quad B=\log H.
\]
This holds from the class of independent exogenous rewards with time-varying laws and fixed means up to the full public-history on-policy hard-cap class. The hard cap means \(V\le Q\) almost surely. Throughout, \(K\ge2,Q>0\) and, where applicable, \(s>0\) are fixed. The result controls the remainder without identifying an additive constant.

The joint value is
\[
 (K-1)\left(\frac{B-\log B-\log\log B}{\log 2}+sB\right)+O_{K,Q,s}(1).
\]
The joint lower bound uses a history-dependent order-one alternative. Restricting **both** classes to independent exogenous laws would make \(V\) deterministic and collapse the two promises, giving just the pure hard-cap value. Independence in the pure claim permits nonidentical laws across time. For the joint claim, take the infimum at horizon T over policies satisfying the order-one inequality there. Equivalently, the lower bound applies eventually along every feasible family and one family attains the upper eventually. A pointwise infimum over families allowed to exempt an arbitrary finite set of horizons would lose this interpretation.

## Lower test

Use the deterministic reference \((1-2\delta,0,\ldots,0)\), \(\delta=1/B\). For each \(i>1\) raise its mean to \(u=1-\delta\) by paying zero with probability
\[
 p_t=\min\{\delta,c/[t(1+\log t)^2]\},\qquad c=\min\{1/2,Q/3\},
\]
and \(u/(1-p_t)\) otherwise. Keep drawing independently at every time, even after revelation. Rewards lie in the unit interval and the variance is \(u^2p_t/(1-p_t)\le p_t\). The deterministic sum is at most \(2c\) by integral comparison. In particular the lower law is exogenous and legal for every policy.

For the joint test also use an order-one alternative with \(p_t=\min\{\delta,c/(HtS)\}\) before observed revelation and deterministic u afterwards. Here S is the product of the zero probabilities at prior observed pulls of i. Given the private tape, until revelation the observed history matches the reference, with prefix probability S. Thus \(\mathbb E_{\rm alt}v_t\le \mathbb E_0[Sp_t]\le c/(Ht)\). Summation proves legality for every policy, even when its actions respond to the public history. Both alternatives fix their reward laws before the current action. Only the equality of histories up to revelation matters for the independent case.

We may suppose hard-cap regret at most \(U_\infty=C_0 B\) for a fixed \(C_0\) above the claimed leading coefficient. In the joint case put \(U_1=L=e^h\), \(h=H/(sB)\). On the common reference path use times \(0=t_0<t_1<\cdots<t_N<t_{N+1}=T+1\) for pulls of i with endpoints adjoined. For each alternative separately let \(S_j=e^{-d_j}\) be survival through j observed pulls. Each skipped round before revelation costs at least \(\delta\). For \(Z=\sum_{j=0}^N t_{j+1}S_j\),
\[
 (1-\delta)\mathbb E_0 Z
 \le U_r/\delta+(1-\delta)^{-1}
\]
by adding \(\sum_j(t_j+1)S_j\) to weighted skipped lengths and using \(S_j\le\delta S_{j-1}\). Markov at \(U_r B^2\) and a union bound give, outside probability \(O(1/B)\), simultaneously for all relevant alternatives and j,
\[
 \log t_{j+1}\le d_j^{(r)}+\log U_r+2\log B. \tag{A}
\]

For infinity, \(d_j-d_{j-1}=\max\{\log B,\log t_j+2\log(1+\log t_j)-\log c\}\). First bound the double-log term by \(O(B)\). Then (A) implies \(d_j\le2d_{j-1}+O(B)\), so \(\log t_{j+1}=O(2^jB)\). Reinserting this gives the sharper recursion \(d_j\le2d_{j-1}+O(j+\log B)\). Since \(\sum_{j\ge1}j2^{-j}<\infty\), uniformly through the terminal index
\[
 \log t_{j+1}=O(2^j\log B).
\]
At \(j=N\) this gives \(N\ge\log_2(H/\log B)-O(1)\), the pure lower bound per arm.

For the joint bound set \(a=\lfloor\log_2(h/\log B)\rfloor\). Necessarily \(N>a\) since \(H/h=sB\to\infty\), and \(\log t_a=O(h)\). At order one
\[
 d_j=\max\{d_{j-1}+\log B,\log t_j+B-\log c\}.
\]
Thus \(d_a\le a\log B+\log t_a+B-\log c=O(h)\). Apply (A) only now to the order-one recursion, giving increments bounded above by \(h+O(B)\), and \(d_N\ge H-h-2\log B\). Consequently \(N\ge a+sB-O(1)\), using \(HB/h^2=o(1)\). In both tests the reference gap \(1-2/B\) and the exceptional event lose only \(O(1)\) when multiplying the deterministic lower bound of order B. Summing over the common reference proves the two lower claims.

## Upper tests

Use the manuscript's two schedules. For the pure hard cap remove the factor truncation, taking \(A_{j+1}=b_j^2 A_j^2/D\), and optionally omit all epoch resets. Keep the same entry and exit score erasures and keep levels across switches. The following checks cover both versions.

**Sizes.** Put \(q_j=\log D+4\log(j+1)\). Up to and including the first capped index, or always in the pure case,
\[
 2^{-j}\log A_j=\log A_0-\sum_{u<j}2^{-u-1}q_u .
\]
With the stipulated \(c_0\), the unused tail contributes at least \(q_j\) to \(\log A_j\), since q is nondecreasing. In particular \(\log A_j\ge10\cdot2^j+q_j\), ensuring growth even for large fixed D. In the pure case this gives
\[
 n_f=\log_2 H+O(1),\qquad n_s=\log_2(H/\log B)+O(1)
\]
by the initial log sizes \(\log c_0\) and \(\log c_0+\tfrac12\log B\), respectively. For the joint policy replace H here by \(h-3\log B\) to count steps to the cap. Subsequent log increments are \(h-3\log B-q_j=h-O_s(\log B)\) through any fixed sufficiently large multiple of B. At most \(sB+O(1)\) further steps suffice since \(H\log B/h^2=o(1)\). In both versions \(n_a=\Theta(B)\), \(\sum_{j<n_a}A_{a,j}^{-1/2}=O(1)\) and \(A_{a,j}b_j^2\ge1\). For the joint lower estimate on \(n_a\), every log increment is at most h.

**Pair filtration and stopped scores.** At the pre-pair history the schedule, incumbent J, levels, ongoing contests and challenge probabilities are known. After slot one, use a fresh draw with those same probabilities. For a selected schedule's active challenger i let \(\xi_i\) equal its challenge indicator times the difference of the two centered rewards. Given the pre-pair history \(\mathcal F\),
\[
 \mathbb E[\xi_i\mid\mathcal F]=0,\qquad
 \mathbb E[\xi_i^2\mid\mathcal F]\le A_{a,j}^{-1}(v_1+\mathbb E[v_2\mid\mathcal F]).
\]
The second reward is centered conditional on the intervening public history and second action. That removes the cross term even when \(v_2\) depends on the first reward. Other schedule increments are zero. For each contest expand its squared cumulative centered noise before and after each pair. When it ends, transfer that square to the completed sum. The old noise times the increment has zero conditional expectation. This works with any fixed level weights, including \(b_j^{-2}\), because the current contest is predictable and the weight stays fixed throughout it. Closing all contests at the horizon gives the square identity, including contests erased by a switch in the other schedule. There is no conditioning on which contest will win. The levelwise variance estimate applies specifically to **centered noise increments**.

**Switches.** An entering challenger that encountered no strictly worse incumbent has cumulative noise at most \(-b_j\), since each comparison's mean difference was nonnegative. The weighted square identity bounds its expected count F by \(2KQ\sup_{a,j}(A_{a,j}b_j^2)^{-1}\). Split the incumbent sequence just before each such entry. Within a segment, between successive occurrences of a given label some strictly worse label must occur. Both schedules' scores were erased at exit, so even a return via a different schedule requires this witness after exit. The intervening intervals for a fixed label are disjoint. Sorting by increasing mean gives recursively at most \(2^{k-1}\) occurrences of label k per segment, including ties. Thus \(M+1\le(2^K-1)(F+1)\), with M total switches.

At any pair-boundary stopping time under the hard cap, treat all subsequent switches won by contests already in progress as false, at most \(2K\) of them. Include the current incumbent at the start of the suffix. Run the square calculation conditionally for **new** contests only, with remaining variance at most Q almost surely. This bounds the conditional expectation of one plus future switches by the manuscript's C. The argument applies after a promotion regardless of how unlikely the promotion was. Under either promise \(\mathbb EM=O(1)\), hence the expected number of epochs is at most \(1+C/B\). With no resets it is one.

**Charging challengers.** In schedule a the expected excess over twice the incumbent gaps equals the expected sum of terminal scores. A positive crossing costs at most \(b_j+\Delta_i+|\xi_{i,\mathrm{last}}|\). Every label crosses upward at most once per level per epoch, since entry and exit never reduce levels within an epoch. Consequently the gaps cost at most \(n_a G(1+C/B)\), where \(G=\sum_i\Delta_i\). The thresholds are summable. If \(P_j\) counts such crossings, Cauchy–Schwarz bounds the expected sum of their last absolute noises by \((\mathbb E P_j\cdot KQ/A_{a,j})^{1/2}\), using all squared centered increments at that level. This is summable over j. Erased unfinished scores have magnitude at most one and number \(O_K(1+M)\). Negative terminal scores may be discarded. Hence \(R_a\le2W_a+n_aG+O(1)\) in the manuscript's notation.

**Charging incumbents.** Fix an optimal label. Its active contests at level j in schedule a start at zero and have terminal scores at least \(-2\), including any erasures before a comparison. Summing the conditional expected increments \(-\Delta_J/A_{a,j}\) on its active pairs therefore charges at most \(2X_j\) in expected incumbent gaps, with \(X_j=A_{a,j}\mathbb E N_j\). This uses a sum over all pairs, without conditioning on entry or survival. The inactive charge is at most \(T\Pr(N_{n_a}>0)\le X_{n_a}\). Initial, return and epoch entries give \(X_0=O(A_{a,0})\). No charge is needed when that label is incumbent.

A positive crossing by this label requires noise at least \(b_j\), so expected promotions are at most \(\mathbb E V_j/(A_{a,j}b_j^2)\) by the same square identity. Every positive-level challenger entry traces back to one promotion within that schedule and epoch. Its descendants at that level number at most one plus subsequent switches until reset. Under infinity the conditional bound just proved gives expectation at most C per promotion and \(V_j\le Q\mathbf1_{\{N_j>0\}}\). Thus \(X_{j+1}\le CQX_j/D\le X_j/2\), even without epochs. This yields \(W_f=O(1)\), \(W_s=O(\sqrt B)\).

Under order one use the deterministic bound \(1+\lceil B\rceil\) on descendants and the capped multiplier instead. Then \(X_{j+1}\le(1+\lceil B\rceil)L\mathbb E V_j/(DB^3)\). The pair sets for these variance sums are disjoint across j, so \(W_a=O(\sqrt B+LQ/B^2)\) and regret is \(o(L)\). This step explains why omitting epochs is justified for the pure claim alone.

**Classification.** The sum of centered first-slot rewards for label i through its mth reading or the horizon uses predictable selections. Its second moment is at most Q. The probability that m readings exist and their empirical mean errs by at least \(\epsilon\) is at most \(Q/(m^2\epsilon^2)\). Each label and record length is inspected at most once, since inspection forces the next first-slot reading of that label. The probability bound is unconditional and could change upon conditioning on existence or classification. Empty inspections number at most K, and the expected total inspections with fixed positive error is bounded. Records persist through resets.

Write \(u=\max_i\mu_i\). If \(u\le3/8\), then \(G\le3(K-1)/8\). Both schedules together have a strict leading saving since their upper counts have the same leading coefficient, and \(O(\sqrt B)\) is absorbed. If \(u>3/8\), each fast pair with incumbent mean at most \(5/16\) charges at least \(1/16\) to the incumbent gap. All remaining fast pairs have an empty record or an error of at least \(1/16\). Hence \(R_f=O(1)\). If some other label besides a chosen optimum has mean at least \(1/8\), then \(G\le K-1-1/8\), saving \(\Theta(B)\) against \((K-1)n_s\). Otherwise each suboptimal slow incumbent incurs empirical error at least \(1/8\), so \(W_s=O(1)\). In both high-mean cases \(R_f+R_s\le(K-1)n_s+O(1)\). Any leftover round adds at most one. Substituting the two slow counts proves the upper claims.
