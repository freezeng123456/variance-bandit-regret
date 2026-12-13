# The transition from average to pathwise variance budgets

## Working brief

**Question.** If a noisy search can respond to a learner's past actions, how does its minimax cost depend on the strength of the promised variance control?

**Assumptions.** K and a positive cap Q are fixed. Conditional means are constant, rewards are bounded, and the law can respond to public history before a fresh action is drawn. The learner knows the horizon and the order r of the budget moment.

**Evidence.** A rare history can receive disproportionately high variance when only its r-th moment is controlled. An [indistinguishability argument](MOMENT_LOWER.md) gives a candidate rate uniformly over r. Geometric waiting times give a matching inspection policy.

**Obstacle.** Ordinary play must resolve nearly tied means cheaply even when r approaches one. The constants in a fixed-r analysis can diverge too fast.

**Decisive test.** Track the moment dependence of a median of three groups and check both the uniform lower bound and the transition near \(r-1=\log\log T/\log T\).

## Statement

At each round the law of a vector \(Y_t\in[0,1]^K\) may depend on the public history. Its conditional mean vector \(\mu\) is fixed throughout the interaction. It is independent of the learner's current fresh action coin given the past. Only the selected coordinate is observed. Private coins used for marking probes are fresh too. Put
\[
 v_t=\max_i\operatorname{Var}_{t-1}(Y_{ti}),\qquad
 V=\sum_{t=1}^T v_t,\qquad \|V\|_r\le Q,
 \quad 1\le r\le\infty .
\]
The budget is evaluated under the policy. An almost sure cap is \(r=\infty\). All lower examples satisfy the constraint under every policy. Supply \(K\ge2,\ T,\ Q>0,\ r\). Keep K and Q fixed. With \(X=\log T,\ h=\log X,\ \theta=1-1/r\), define
\[
 M=M_r(T)=
 \begin{cases}
 X/h &\theta=0,\\[1mm]
 \log(1+\theta X/h)/\log(1+\theta)&\theta>0 .
 \end{cases}
\]
The proposed sharp equivalent for worst-case expected cumulative mean gap is
\[
             \boxed{\mathcal R_T=(1+o(1))(K-1)M}
                                                               \tag{1}
\]
uniformly over all supplied r, which may depend on T. For every fixed \(r>1\) the coefficient of \(\log\log T\) is \((K-1)/\log(2-1/r)\). For \(r=1\) the growth is \((K-1)\log T/\log\log T\). If \((r-1)X/h\to z\in[0,\infty)\), divide the latter answer by the factor \(z/\log(1+z)\) with value one at zero. In particular a fixed cap on **expected** variance and the same cap almost surely lead to different orders even with two sites. Under independent changing laws the predictable variance sum is deterministic, so this distinction needs a response to the history.

The [lower proof](MOMENT_LOWER.md) uses the likelihood of an unchanged transcript to allocate more variance on unlikely paths. Its last uniform version uses exactly M above. The rest of this note proves the matching upper bound. See the [independent lower check](MOMENT_LOWER_AUDIT.md) and [upper audit and shorter policy](MOMENT_AUDIT.md). The latter removes clipping and the regime split from the policy.

## 1. A uniform ordinary-play bound above the transition

Use \(1<s\le2\), \(\kappa=1-1/s\). For a run with conditional mean diameter at most w, in real-valued observations, we need an ordinary policy with starting-history conditional expected regret at most
\[
 C_K\left\{ w\,\frac{1+\log(1+\kappa X)}{\kappa}
         + \frac{a}{\kappa}
             [1+(Q_{\mathcal H}/a^2)^\gamma]\right\},
 \quad a\ge w,\qquad 1<\gamma<s,                                 \tag{2}
\]
where \(Q_{\mathcal H}=(\mathbb E[V_{\rm run}^s\mid\mathcal H])^{1/s}\) and \(C_K\) is independent of s. The policy need not know this conditional quantity. The width assumption is used only on the start histories where the bound is charged. If necessary one can use \(X=\log(eT)\) here for a short horizon.

We modify [the fixed-order ordinary policy](MOMENT_FINE.md). Its bounded-hazard sampling, padding, dyadic epochs and gap accounting apply. Here are all changes. In a group, collect exactly m probes with conditional probability \(m/n\) until the quota is filled and pad its length to at least n. Use just **three** successive groups in a median, their parameters fixed before the batch. For a group mean G let \(U=nm|G-\mu_i|^2\). Conditional on group start,
\[
               \mathbb E[U\mid{\cal F}_{\rm start}]
              \le\mathbb E[V_{\rm group}\mid{\cal F}_{\rm start}].
\]
This follows by orthogonality of centered selected increments, also with random quotas fixed before the group. When the filler is the target the average of all n slots works. For any two groups \(j<k\), denoting run-start expectation by \(\mathbb E_{\mathcal H}\),
\[
 \mathbb E_{\mathcal H}\min(U_j,U_k)^{1+\kappa}
 \le\mathbb E_{\mathcal H} U_j^\kappa U_k
 \le\mathbb E_{\mathcal H} U_j^\kappa V_k
 \le(\mathbb E_{\mathcal H} U_j)^\kappa
                    (\mathbb E_{\mathcal H}V_k^s)^{1/s}
 \le Q_{\mathcal H}^{1+\kappa}.                                   \tag{3}
\]
Here \(V_k\) denotes the kth group's variance spend. Use \(1/\kappa\) and s as Hölder exponents. There are three pairs. A median error requires two group errors at least that large in absolute value, so (5) of the fixed-order proof holds with
\[
   d_0=2(1+\kappa),\quad
   \alpha=\tfrac12+\kappa/8,\quad
   p=d_0(1-\alpha),\quad \gamma=1/[2(1-\alpha)],
   \quad \beta=1-\kappa/16,\quad c=1+\kappa/8 .
\]
Use these exponents in that policy. In particular refresh an arm with \(m_i=\lceil n/(1+h_i)^{2\alpha}\rceil\) unless its previous normalized apparent gap \(h_i>n^\beta\). On a skip use the most recent calibration taken at one or the distinct powers \(2^{\lceil c^j\rceil}\), where the calibration quota is one per group.

For \(0<\kappa\le1/2\), \(p-1\ge 5\kappa/8\), \(1-1/(2c)\le\alpha\beta\), and \(1<\gamma<s\). The last calibration at \(n'\) has \(n/\sqrt{n'}\le\sqrt2 n^{\alpha\beta}\). Thus the fresh and cached excess argument of [the ordinary policy](MOMENT_FINE.md) has constants uniform in \(\kappa\). More explicitly its previous-excess recursion is
\[
 A_n\le C_K[B+z(1+A_{n/2})^\alpha],\qquad
 z=\max(1,\sqrt{Q_{\mathcal H}}/a),\qquad B=z^{1/(1-\alpha)}.
\]
The normalized excess norm \(A_n\) uses exponent p, with \(1/p=1/d_0+\alpha/p\). The inequality \(ux^\alpha\le x/100+C u^{1/(1-\alpha)}\) has a common C over this range. Since \(\alpha\le9/16\), dividing by B gives \(\sup_n A_n\le C_K B\) uniformly. The three geometric sums for winner errors, fresh sizes and rounding cost at most \(C/\kappa\) times their fixed-scale bounds, since \(p-1,2\alpha-1,1-\beta\) are at least constant multiples of \(\kappa\). The number of distinct calibration epochs is at most \(C(1+\log(1+\kappa X))/\kappa\). Count at most \(1/\kappa+1\) distinct rounded exponents before they reach \(1/\kappa\), and use their geometric progression thereafter. This proves (2).

For two possibly interrupted runs, set \(a=1\) for widths at most one. By Hölder, the unconditional cost on any start-measurable event A satisfying the width condition is at most
\[
 C_K\left\{\Pr(A)w\frac{1+\log(1+\kappa X)}{\kappa}
      +\frac{1+Q^\gamma}{\kappa}\right\}                            \tag{4}
\]
whenever \(s\le r\). Indeed \(\mathbb E[\mathbf1_A Q_{\mathcal H}^\gamma]\le Q^\gamma\). Ordinary slots may be interleaved with diagnostics decided before the fresh ordinary action coin. At interruption, unperformed slots can be filled by deterministic mean vectors in the proof, with no additional variance.

## 2. A common schedule

For large T replace r by \(r'=\min(r,\sqrt{\log h})\) and use the corresponding \(\theta'=1-1/r'\) and \(M'=M_{r'}(T)\). This is legitimate by monotonicity of moment norms. Uniformly \(M'\sim M\), since when truncation occurs both denominators approach \(\log2\) and both numerators are asymptotic to h. To simplify notation write r, \(\theta\), M for the **reduced** values from this point on.

Use a tolerance \(\tau\), initial size \(n_0\) and increment A as follows. Sizes may be real since they specify waiting-time means.
\[
\begin{array}{c|ccc}
 &\tau& n_0&A\\ \hline
 \theta X\le h^2 & h^{-2} & h^{10} & (\log M)/r-10\log h\\
 \theta X> h^2 & 1/\log h & \sqrt M &(\log M)/(2r)
\end{array}                                                       \tag{5}
\]
All sizes exceed one and A is positive for sufficiently large T. Use any ordinary policy at smaller horizons. Define
\[
 n_{j+1}=e^A n_j^{1+\theta},\qquad
  J=\min\{j\ge1:n_j\ge T\}.
\]

* Begin with a pilot of one observation per arm. For each in turn, probe at the first success of a fresh coin of probability \(1/n_0\) on each slot. Fill other slots arbitrarily. Freeze these observations as v. The expected cost is at most \(K n_0\). Truncate every instruction at T.
* Epochs \(j=0,\ldots,J-1\) each take a fresh probe per label in fixed order with the same geometric rule at probability \(1/n_j\). Declare conflict when any probe differs from its pilot value by more than \(\tau\). At the first conflict stop all checks and restart an ordinary all-arm policy permanently. If all J epochs pass, continue ordinary play to the end with the frozen pilot.
* Before any conflict, all nonprobe slots after the pilot use one uninterrupted fine policy on the set \(U=\{i:v_i\ge\max v-4\tau\}\). After conflict use a fresh full policy. Their definitions in the two regimes are given below. With one active label play it directly.

Every completed epoch probes each label once at most, at gap cost at most \(K-1\). These probes cost at most \((K-1)J\) in total. Early interruption can only reduce this charge.


## 3. Why an inaccurate pilot cannot persist cheaply

Call a pilot safe if \(\|v-\mu\|_\infty\le2\tau\). It then includes a best label in U and all active means lie between \(\max v-6\tau\) and \(\max v+2\tau\). The probability of **any** conflict is \(O(Q/(n_0\tau^2))\). Indeed one of the pilot or probe errors must exceed \(\tau/2\). At a prospective diagnostic time, the probability of marking that slot is predictable and at most \(1/n_0\), independent of the current observation. The expected sum of squared diagnostic errors is therefore at most \(Q/n_0\). In particular the restart probability vanishes.

Let \(p_j\) be the probability of reaching the beginning of epoch j with an unsafe pilot. For \(p_J\) use entry into the terminal unchecked phase. On this event fix one label with discrepancy above \(2\tau\), chosen from the pilot and truth. To reach the next phase, its probe must err by more than \(\tau\). Let \(V_j\) be the actual variance spend in epoch j, zero when unstarted and counting no suffix after a conflict. By the predictable marking rule and Hölder,
\[
 p_{j+1}\le\frac{\mathbb E[\mathbf1_{\{\mathrm{unsafe\ entry\ }j\}}V_j]}{n_j\tau^2}
            \le \frac{p_j^\theta q_j}{n_j\tau^2},
 \qquad q_j=\|V_j\|_r,\qquad
                         \sum_{j<J}q_j^r\le Q^r .                   \tag{6}
\]
For r equal to one replace the power of \(p_j\) by one. This calculation uses no conditional cap after a rare entry. A conflict or truncation before the chosen probe can only prevent the required successful passage. Counting the true variance on unmarked ordinary slots only enlarges the bound.

Write \(x_j=n_j p_j,\ S=\sum_{j=0}^J x_j\). The expected cost of ordinary play based on unsafe records is at most \(KS\), since a reached epoch has expected duration at most \(Kn_j\) and the terminal phase lasts at most \(T\le n_J\). The schedule cancels the time powers exactly. Summing (6) and using Hölder on the sequence yields
\[
 S\le n_0+e^A\tau^{-2}\sum_{j<J}q_j x_j^\theta
    \le n_0+ e^A\tau^{-2}Q S^\theta,\qquad
 S\le 2n_0+(2 e^A \tau^{-2} Q)^r .                                  \tag{7}
\]
Use the first inequality directly at r equal to one. In the first row of (5), \(r=1+o(1)\) and \(M\ge c X/h^2\), so (7) is \(o(M)\). In the second row \(M\gtrsim h\), \(r\le\sqrt{\log h}\), and
\[
             (2 Q(\log h)^2)^r\sqrt M=o(M).
\]
Thus unsafe ordinary play and the pilot cost are negligible uniformly.

## 4. Safe play and restarts

**First row.** Use the [weighted policy](WEIGHTED.md) at parameter \(1/2\). In the full restart use its original range. In the fine policy clip observations to \([\max v-7\tau,\max v+3\tau]\) and normalize this interval to \([0,1]\). Safe active means have margin at least \(\tau\) to each endpoint. Conditional on the initial observations, the true active means are fixed centers. Conditional second moments around them after clipping are no larger than the original variances. The conditional change in any mean is at most \(v_t/\tau\), since a clipped observation originally deviated by at least \(\tau\).

The fixed-center comparison (1) in the weighted proof allows the clipped means to vary. Use the ordinary subsequence through its actual stopping time. For the stopped proof use T in comparator smoothing and sum the deterministic potential only through the actual final step. Its smoothing cost is bounded by the nominal T bound, its predictor telescoping cost by the same log term, and inverse-probability estimates and second-moment charges are evaluated only when active, before the fresh fine draw. Thus no artificial variance charge is needed. Use this stopped form throughout.

With safe start, averaging the conditional bounds by Jensen and paying the two mean changes gives
\[
           O_K(\tau X+\sqrt Q+Q/\tau).
\]
For the full restart on an event of probability P, the cost is
\(O_K(P X+\sqrt{P Q})\). The bound above gives \(P=O_Q(h^{-6})\). Both costs are \(o(M)\), since
\[
  M\ge (X/h)\frac{\log(1+h)}h \qquad(\theta X\le h^2).
\]
Indeed \(\log(1+\theta)\le\theta\) and \(\log(1+z)/z\) is decreasing. The logarithm in this last lower bound is useful for \(\tau X\).

**Second row.** Use (2) with \(s=\min(2,r),\ \kappa=\min(1/2,\theta)\), taking \(a=1\) and widths \(8\tau\) and one for the fine and full runs. The fine policy needs no clipping. Here
\[
       1/\kappa=o(M),\qquad
       [1+\log(1+\kappa X)]/\kappa=O(M) .
\]
To see this, \(\theta X/h>h\), so \(\log(1+\theta X)\le2\log(1+\theta X/h)\) for large h and \(\kappa\ge\theta/2\). Bound (4) gives \(o(M)\) in both runs since \(\tau\to0\) and the restart probability vanishes.

## 5. Counting inspections

Finally \(J\le(1+o(1))M\) uniformly. For \(\theta=0\), \(J\le1+X/A\) with \(A\sim h\). Otherwise iteration gives
\[
   J\le 1+\frac{\log(1+\theta X/A)}{\log(1+\theta)} .
\]
In row one, \(\log M=h+O(\log h)\), \(r=1+o(1)\), hence \(A/h\to1\) uniformly. In row two, if \(\theta\le e^{-h/2}\), then \(\log M\ge h/2\) for large h and r approaches one. Thus \(A\gtrsim h\), costing at most an additive constant in the numerator, which already exceeds \(\log h\). Otherwise \(\log(1+\theta X/h)\ge h/2-\log h\) and \(A\ge1\) eventually, so the increase in its numerator is at most \(\log h\). This proves the count and completes the proposed equivalent.

The construction distinguishes the order of a supplied moment. It does not estimate that order. It is asymptotic, with fixed K and fixed positive Q. Neither numerical competitiveness nor uniformity in a growing K or a shrinking Q follows.

