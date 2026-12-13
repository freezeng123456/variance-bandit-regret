# Independent audit and a sharp price of adaptation on deterministic instances

## Audit of the weighted policy

I find no error in [the proposed proof](WEIGHTED.md). The fixed-comparator bound (1) requires a fresh action independent of current losses conditional on past information, with the action distribution measurable before the draw. Constant conditional means give the claimed gap bound for \(Q=\sum_t\mathbb E\max_i\operatorname{Var}_{t-1}(\ell_{ti})\). Marginal stationarity alone does not establish this identity. The sparse claim needs a known bound \(1\le s\le K\) on the number of positive conditional variances at each time, with arbitrary changes in support.

In the coordinate stability calculation the second derivatives are \(2/r^2\) and \(\beta_t x^\alpha(1-\alpha)r^{\alpha-2}\). On \(0<r\le2\) they are at least \(1/2\) and \(\beta_t x^\alpha(1-\alpha)/4\). Taylor's factor \(1/2\) and quadratic maximization give the stated \(2z_t/\beta_t\). The dropped potential terms are nonpositive. The coefficient is \(1+2(1+\sqrt 2)\). The weighted-mean comparison is pathwise even for the terminal normalization, and only the fixed-center loss uses conditional independence. For sparsity, \(Bs^\alpha/(1-\alpha)\le 4es\log(eK/s)\). The corner cases \(T=K\), unplayed arms, and zero noise cause no singularity.

[Nguyen et al., Algorithms 3–4 and Appendix D.2–D.3](https://arxiv.org/pdf/2502.08143#page=38) already include an arbitrary predictable hint before specializing to reservoir sampling. Their intermediate stability estimate is closer than their final theorem. The weighted predictor and its comparison are the steps to distinguish. [Zhang, §2 and Theorem 4.1](https://arxiv.org/pdf/2610.26116#page=3) permits changing independent reward laws and supplies the budgets for that theorem. This check establishes no priority.

## A sharp deterministic guarantee

For \(K\ge2,\ T\ge K\) let \(R_0\) be the supremum expected gap regret on deterministic stationary rewards. Among policies with worst-case regret \(O(\sqrt{KT})\) on all independent exogenous stationary-mean instances in \([0,1]\),
\[
 R_0\ \ge\ (1/2-o(1))(K-1)\log(T/K),\qquad T/K\to\infty .
\]
One anytime policy has simultaneously
\[
 R_0\le \tfrac12(K-1)\log(T/K)+O(K),\qquad
 R\le \tfrac12(K-1)\log(T/K)+O(K+\sqrt{KQ})
          +\mathbb E R_{\rm restart}.
\]
Here the restart incurs zero on deterministic instances and at most \(O(K\log(eT/K)+\sqrt{KQ})\) in general using the weighted policy at \(\alpha=1/2\). Thus the sharp coefficient concerns the deterministic subclass. The full policy adapts to unknown \(Q,T\). No claim about small finite-sample constants follows.

### Lower bound

The fixed-\(K\) half-coefficient lower bound has a direct precedent in [Salomon, Audibert and El Alaoui, Theorem 6](https://jmlr.org/papers/volume14/salomon13a/salomon13a.pdf#page=11). On stationary i.i.d. laws, a worst-case \(O(\sqrt T)\) policy is \(1/2\)-consistent. For a zero arm and best mean \(b\in(0,1)\), the infimum information cost is \(-\log(1-b)\), so the regret coefficient per arm tends to \(1/2\) as \(b\downarrow0\). The elementary argument below permits growing \(K\) and explicit budget caps.

On the null use rewards \(((1-\varepsilon)p,0,\ldots,0)\), \(0<p\le1/2,\ 0<\varepsilon<1\). Alternative \(i\ge2\) replaces arm \(i\) by independent Bernoulli\((p)\). With \(n_i=\mathbb E_0 N_i\), a shared private random tape and no successes along the null trajectory give
\[
 R_i\ge\varepsilon p\,\mathbb E_0[(T-N_i)(1-p)^{N_i}]
 \ge\varepsilon p(T-n_i)(1-p)^{n_i}.
\]
The function of \(N_i\) is convex on \([0,T]\). Thus if all alternatives have regret at most \(R>0\),
\[
 R_0\ge (K-1)(1-\varepsilon)p\min\left\{\frac T2,
 \frac{[\log(\varepsilon pT/(2R))]_+}{-\log(1-p)}\right\}.
\]
Even if only alternatives with one noisy arm and budget at most \(q\le T\) must achieve \(R=O(\sqrt{Kq})\), put \(L=\log(q/K)\), \(p=q/(TL)\), \(\varepsilon=1/L\) as \(L\to\infty\). Then \(Tp(1-p)\le q\), the logarithm is at least \(L/2-2\log L-O(1)\), \(p/[-\log(1-p)]\to1\), and \(pT/L\to\infty\). This gives \((1/2-o(1))(K-1)\log(q/K)\), including \(q=T\).

### Policy before the first discrepancy

Play each arm once. Freeze the resulting rewards \(a_i\), \(b=\max_i a_i\), and \(g_i=b-a_i\). For \(e=0,1,\dots\) epoch \(e\) consists of rounds \(t+1,\ldots,2t\), where \(t=K2^e\). Put \(c=(\log 2)/2\) and
\[
 u_{ei}=\frac{c}{\max\{g_i,c\,2^{-e}\}},\qquad
 N_{ei}=\left\lfloor\sum_{j=0}^e u_{ji}\right\rfloor,\qquad
 n_{ei}=N_{ei}-N_{e-1,i},\qquad N_{-1,i}=0 .
\]
Each tied leader gets \(u_{ei}=2^e\). Since \(0\le n_{ei}\le2^e\), the counts fit. Fill unused slots with a fixed apparent leader, then uniformly permute the entire multiset, including these fillers, using fresh independent randomness each epoch. On observing any reward different from its arm's frozen value, restart the weighted policy on the next round, discarding the prefix. No horizon is needed.

### Cost of the prefix

Condition on the initial observations. With fixed best arm \(i_*\) and true means \(\mu_i\), write
\[
 \mu_*-\mu_{I_s}=(\mu_*-b)+g_{I_s}+(a_{I_s}-\mu_{I_s}).
\]
Charge \(K\) for initialization. Include the triggering pull in the prefix. Through the last started epoch \(E\), the apparent gaps cost at most
\(\sum_i g_iN_{Ei}\le c(K-1)(E+1)\le (K-1)\log(T/K)/2+c(K-1)\).
The sum of absolute last terms costs at most one in expectation. At each prefix pull the absolute difference in means is bounded by the conditional probability of a discrepancy, and a discrepancy terminates the prefix. These observations already give the deterministic bound.

Suppose \(\delta=\mu_*-b>0\). Set \(g=g_{i_*}\), \(h=\mu_*-a_{i_*}=\delta+g\in(0,1]\), and \(v_s=\operatorname{Var}(Y_{s,i_*})\). A probe of this arm at time \(s\) has probability of discrepancy at least \(h\) by boundedness. Cauchy–Schwarz applied to \(Y_{s,i_*}-a_{i_*}\) restricted to discrepancies gives the stronger match bound
\[
 m_s=\Pr(Y_{s,i_*}=a_{i_*})\le v_s/(v_s+h^2).
\]
Expose an independent hypothetical schedule continuing forever without restart. Survival to epoch \(e\) implies all earlier probes of \(i_*\) matched on this schedule. Conditional on the initial observations, independence across times and of the schedule gives an upper bound by the product of epoch-wise match probabilities. Within a complete epoch of length \(D\), the \(n\) designated probes are a uniform sample without replacement, so the probability they all match is at most
\[
 \left(D^{-1}\sum_s m_s\right)^n
 \ \le\ (1+D h^2/Q)^{-n}.
\]
The first inequality is the elementary symmetric mean inequality. Averaging any pair of nonnegative entries at fixed sum increases or preserves the elementary symmetric polynomial since only the pair-product term changes. Iterated averaging gives the constant vector. The second inequality uses concavity in \(v_s\) and \(\sum_s v_s\le Q\). For \(Q=0\) there is no underestimation.

Epochs with \(th<64K\) cost at most \(128K\) in total for the \(\delta\) term. Otherwise \(2^eh\ge64\). For \(j\ge j_0=\lceil\log_2(1/h)\rceil\), \(u_{j,i_*}\ge c/h\). All epochs strictly before \(e-6\) therefore give survival at most
\[
 \exp[-h N_{e-7,i_*}]
 \le \exp[1-c(e-6-j_0)]\le C\sqrt{K/(th)}.
\]
The last six completed epochs each have length at least \(t/64\) and jointly contain at least \(6c/h-1\ge1/h\) designated probes. Their additional match probability is at most
\[
 (1+th^2/(64Q))^{-1/h}\le (1+th/(64Q))^{-1}.
\]
Multiplying these two bounds and charging at most \(t\delta\le th\) per reached epoch yields total cost at most
\[
 128K+C\sum_{e:\,th\ge64K}\frac{\sqrt{Kth}}{1+th/(64Q)}
 =O(K+\sqrt{KQ}).
\]
The terms on either side of \(th=64Q\) are bounded by geometric series. The bound is uniform in the initial observations. Conditional on the stopping history, the unused suffix retains its original independent laws and variance budget at most \(Q\), so the restart bound follows, including suffixes shorter than \(K\).

The survival proof uses exogenous vectors. Adaptive conditional laws need a separate argument for the random probe slots. The weighted policy alone already covers that wider model.

## A separation for adaptive laws

Keep the same uniform target \(R=O(A+\sqrt{KQ})\), \(A=K\log(eT/K)\). For predictable laws with fixed conditional means and budget
\(Q=\sum_s\mathbb E\max_i\operatorname{Var}_{s-1}(Y_{si})\),
the sharp leading coefficient on deterministic instances rises from \(1/2\) to **one**. This argument requires a budget in expectation and permits the next reward law to depend on previous observed actions and rewards.

**Necessity.** In the lower bound above, change the alternative only after arm \(i\)'s first *observed* success. Thereafter make it deterministic at \(p\). The mean remains \(p\) and the null coupling is unchanged. Write \(\tau\) for the number of active rounds including the success round, or \(T\) if none. Then \(Q_i=p(1-p)\mathbb E_i\tau\). The expected number of active pulls of \(i\) is at most \(1/p\) since the expected success count on these pulls is \(p\) times their expected number, and at most one success occurs. Thus
\[
 R_i\ge \varepsilon p\,\mathbb E_i\tau-\varepsilon,
 \qquad Q_i\le R_i/\varepsilon+1 .
\]
Substitute into the target and absorb \(C\sqrt{KR_i/\varepsilon}\le R_i/2+C^2K/(2\varepsilon)\). This gives \(R_i=O(A+K/\varepsilon)\). With \(L=\log(T/K)\) and \(p=\varepsilon=1/L\), every \(R_i=O(A)\) and the null bound's logarithm is at least \(L-3\log L-O(1)\). Hence \(R_0\ge(1-o(1))(K-1)L\).

**Sufficiency.** Use the same prephase with \(c=\log 2\) and schedule all probes in fixed order within each epoch. Apparent gap regret is at most \((K-1)\log(T/K)+O(K)\). The played-arm discrepancy charge still costs at most one. Conditional on the initial observations with \(\delta>0\), each scheduled best-arm probe, if reached, has conditional probability of discrepancy at least \(h\). For \(th\ge K\), the count bound alone gives
\[
 \Pr(\text{reach epoch }e\mid a)
\le \exp[-hN_{e-1,i_*}]\le \exp[1-c(e-j_0)]\le 2\exp(1) K/(th),
 \qquad j_0=\lceil\log_2(1/h)\rceil .
\]
The underestimation term costs \(O(K)\) per epoch, also when \(th<K\), and vanishes on deterministic instances. Conditional on any restart history apply the weighted bound to the remaining horizon. Averaging its square-root term by Jensen costs at most \(O(\sqrt{KQ})\), as the expected remaining variance sum is at most \(Q\). This attains the target and \(R_0\le(K-1)\log(T/K)+O(K)\).

The adaptive lower bound does not apply to an almost-sure cap on the variance sum or to oblivious independent time vectors. Both sharp coefficients compare the same uniform adaptation target, and both policies use a weighted restart.

### Why the budget convention matters

The \(1/2\) coefficient extends to adaptive conditional laws under a **pathwise** cap \(\sum_s\max_i v_{si}\le Q\) almost surely, where \(v_{si}=\operatorname{Var}_{s-1}(Y_{si})\) is predictable. Use the original \(c=(\log 2)/2\), fill the epoch counts with the apparent leader and draw sequentially without replacement, with each fresh action independent of current rewards given the past. All actual best-arm slots, including any fillers, count as probes. Only the late-epoch survival argument needs replacement.

Condition on reaching a block of nine complete epochs with shortest length \(D\) and \(Dh\ge K\). The planned number \(N\) of best-arm pulls satisfies \(N\ge9c/h-1\ge2/h\). Let \(r=(Q/(Dh))^{1/3}\). The case \(r\ge1\) is trivial, and \(Q=0\) precludes underestimation. In each epoch of length \(D'\), call a slot late if fewer than \(rD'\) slots remain including it. Conditional on the block's starting history, the expected number of reached late probes is at most \(rN\), by continuing the permutation for counting purposes after any discrepancy. Before these late slots the conditional probe probability is at most \(N/(rD)\). Along the active prefix at most \(Q/(hr)\) rounds have best-arm variance above \(hr\). Predictability bounds the expected number of reached early probes with such large variance by \(NQ/(hr^2D)=rN\).

Markov's inequality bounds the probability of at least \(N/2\) such early high-variance or late probes by \(4r\). On survival outside this event, at least \(1/h\) probes have variance at most \(hr\). At each such probe the conditional match probability is at most \((1+h/r)^{-1}\). Induction up to the first \(\lceil1/h\rceil\) qualifying probe times bounds the probability that these probes are reached and all match by \((1+h/r)^{-1/h}\le r\). This argument does not condition on the eventual count. Block survival is therefore at most \(5r\).

Use the last 27 completed epochs as three consecutive blocks, when \(th\ge 2^{27}K\). Multiplying conditional bounds gives survival through these epochs at most \(\min\{1,125\cdot 2^{27}Q/(th)\}\) given arrival. Earlier probes give \(O(\sqrt{K/(th)})\) by the conditional discrepancy hazard alone. The previous dyadic summation and restart apply. The constants are for proving the asymptotic distinction only. The lower bound already uses independent laws with deterministic budgets, so the pathwise coefficient is sharp.

### Interpolation by variance-budget moments

Let \(V=\sum_s\max_i\operatorname{Var}_{s-1}(Y_{si})\), \(Q_r=\|V\|_{L^r}\). For every fixed \(1<r<\infty\) the sharp deterministic-subclass coefficient under the adaptive guarantee \(O_r(A+\sqrt{KQ_r})\) is
\[
 \alpha=\frac{r}{2r-1}.
\]
Here the policy knows \(r\), and requires neither \(Q_r\) nor \(T\). The endpoints above are \(1\) and \(1/2\). Constants in the argument need not be uniform in \(r\).

**Lower.** For the stopped alternative \(0\le V\le pT\) and \(\mathbb E V\le R_i/\varepsilon+1\), hence \(Q_r\le(pT)^{1-1/r}(R_i/\varepsilon+1)^{1/r}\). Writing \(z=T/K,\ L=\log z,\ u=R_i/K\), and \(p=\varepsilon=1/L\), the guarantee gives
\[
 u\lesssim_r 1+L+(pz)^{(r-1)/(2r)}(u/\varepsilon+1/K)^{1/(2r)}
 \quad\Longrightarrow\quad
 u=O_r\left(1+L+(pz)^{(r-1)/(2r-1)}\varepsilon^{-1/(2r-1)}\right).
\]
Indeed, if \(u\) exceeds twice the first contribution, isolate \(u^{1-1/(2r)}\). Substitution in the null bound gives \(\log(\varepsilon pT/(2R_i))\ge\alpha L-O_r(\log L)\), hence \(R_0\ge(\alpha-o(1))(K-1)L\).

**Upper.** Use the sequential random permutation prephase with \(c=\alpha\log 2\). The apparent gaps cost at most \(\alpha(K-1)\log(T/K)+O(K)\). The weighted restart is admissible since \(\mathbb E V\le Q_r\). Condition on initial rewards \(a\) with \(\delta>0\). Set \(x=th/K\), \(q=(\mathbb E[V^r\mid a])^{1/r}/K\), and write \(P_e\) for conditional survival to epoch \(e\). For \(x\ge 2^{27}\), the earlier probes before the last 27 completed epochs give \(P_e\le Cx^{-\alpha}\) by the count argument. For any \(d>0\), count survival only up to the first round in which the cumulative predictable variance would exceed \(Kd\), stopping the count before drawing that action. The three-block argument applies to this restricted event because the active variance sum is now bounded pathwise. The discarded histories have probability at most \((q/d)^r\). Therefore
\[
 P_e\le Cx^{-\alpha}d/x+(q/d)^r .
\]
Choose \(d=(q^r x^{1+\alpha})^{1/(r+1)}\), with a limit for \(q=0\). The underestimation charge in this epoch is bounded by
\[
 KxP_e\le CK\min\{x^{1-\alpha},\ q^{r/(r+1)}x^{(1-r\alpha)/(r+1)}\}.
\]
The first power grows and the second decays since \(r\alpha>1\). Sum dyadically on either side of \(x=q^{r/(r-\alpha)}\). The common value at the crossing is \(\sqrt q\) because \(r(1-\alpha)/(r-\alpha)=1/2\). Smaller epochs add \(O(K)\). Finally \(\mathbb E\sqrt q\le\sqrt{Q_r/K}\) by Jensen. This proves the uniform target, with deterministic regret at most \(\alpha(K-1)\log(T/K)+O(K)\).
