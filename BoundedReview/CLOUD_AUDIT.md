# Independent audit of the bounded-cloud comparison

I checked [the lower argument](CLOUD_LOWER.md), [the candidate policy](CLOUD_UPPER.md) and the two deterministic estimates taken from [the interpolation note](../BanditLab/noisy_upper.md). The common model is a fixed compact smooth embedded manifold, a restricted Matérn ball with known parameters, a known cloud of \(2\le N\le T\) sites, and exogenous independent time vectors of bounded rewards with fixed coordinate means. The learner knows a **cap** \(Q\) on the sum of the maximum marginal variances. The order \(D+F+E\) survives my checks for every fixed \(p=m/\nu>0\). I found no missing logarithm. Constants may deteriorate as \(p\) approaches one from either side. An additional result below quantifies the cost of using one policy at two budgets. No experimental or priority claim follows.

## Lower checks

* One nested packing works. The ambient Sobolev norm squared of a bump of radius \(h\le1\) is bounded by a constant times \(h^d h^{-2(\nu+d/2)}=h^{-2\nu}\) by Fourier scaling in ambient dimension \(d\). Restriction only decreases the native norm. At most two coefficients are needed. Off-center responses use a fixed arm projection and one independent sign per time. Their variance is \(u^2w_t+(1-u^2)w_t=w_t\). A common sign across coordinates is allowed. With \(A\le1/32\) the deviation is at most \(A+3\sqrt{3/512}<1/2\). All signs and arm variables can be sampled before play. The arm simulation incurs no more regret on every action.
* The decreasing series gives \(Z\le \int_0^\infty(1+t/M)^{-2}dt=M\), hence \(b Z\le\min(Q/2,M/512)\le W/2\). The uniform part is at least \(Q/(128T)\), the peak at most \(3/512\). For the tilt, the centered-at-\(1/2\) first and second moments are \(s\sqrt{w_t}\) and \((1+s^2)w_t\). The displayed KL follows by pairing the two outer masses. At \(|s|\le1/2\), \(-\log(1-v)\le v/(1-v)\) gives KL \(\le s^2\). Thus the common profile can be fixed using the repeated-test packing even for an ordinary-noise test with another number of arms.
* In the rare mixture the high displacement \(d=A/(1-s_t)\) satisfies \(s_t d^2=w_t\), so \(d>\sqrt{w_t}\) and the new atom is distinct. Its variance is \(s_t w_t+s_t(1-s_t)d^2=w_t\). The reverse KL from the low law is exactly \(-\log s_t\) on a tested arm. When \(s_t<1/2\), \(s_t\ge w_t/(4A^2)\). For a skipped block, condition on the pre-block transcript including any private seed. Simulate through the first choice of the changed arm, stopping before that reward. This kernel is shared, even with the full common variance schedule announced. No within-block KL is required. Averaging over \(M-1\) possible changes costs at most the factor \(M/(M-1)\le2\). Each earlier normalized count has future weight at most \(\sum_{r\ge1}4^{-r}=1/3\). The term \(\log_+(4\rho)\) is harmless because \(\sum_j h_j^{-1}\le4/3\). First visits absorb the additive constant when no block fits.
* The actual sum is \(W\in[Q/64,Q]\). Giving its exact profile is legitimate under a cap. An equality constraint at \(Q=T/4\) would break the equal-variance construction since every bounded coordinate of variance \(1/4\) has mean \(1/2\). With only the sum of maxima fixed to equality, this observation alone does not preclude a different construction.
* At positive \(Q\), the crossover is \(M_*=(B/e_\infty)^p\) and \(e_\infty\ge b_N\) iff \(Q\ge B^2T^2N^{-1-2/p}\). Then \(\sqrt{NQ}\ge Te_\infty\), including the branch in which \(TB\) binds. Rounding \(M_*\) upward and clipping to \([2,N]\) loses at most a fixed factor. At \(p=1\), \(r_M=B^2/(MQ)\) and \(T/M=(T/N)r_M(F/B)^2\) on the finite noise branch, or \(T/M=r_M(F/B)^3\) on the interior branch. These identities pay for all intermediate testing scales. For \(p\ne1\) the polynomial factor \(M^{1-1/p}\) absorbs the \(\log(1+|\log(M/N)|)\) correction at the fine endpoint or \(\log(1+\log M)\) at the coarse endpoint respectively. For \(p<1\), \(H(r_2)\le H(r_1)\) and \(H(T/2)\ge H(T)/(1+\log2)\). This is why the coarse two-arm test suffices there. For the interior branch the exact identity \(T^p=r_1(F/B)^{p+2}\) also verifies absorption at \(p<1\). At \(Q=0\) only first visits are needed.

## Upper checks and clarifications

**Random slots.** Before each batch fix its length, counts, site list and filler rule. Condition on the start time and the history including the rank permutation, leaving the new slot shuffle unexposed. Given an assignment, the error means are zero by stationary means and the groups use independent time vectors. For \(h\) specified bad groups, each of the \(m^h\) products of variance weights averages at most \(q^h/(L-h+1)^h\) over assignments of distinct slots. Chebyshev on group means gives the claimed tail after division by \(m^{2h}z^{2h}\). Since \(L\ge(2h-1)m\), integration works for every moment strictly below \(2h\), including \(R\) and \(10P\). The expression “other independent randomness” in §1 must exclude the fresh shuffle itself. Neither conditional sub-Gaussian noise nor known slot variances are used. When a random batch length depends on the candidates, use the global \(Q\) after conditioning on the start history. Only the finite tournaments use the sharper deterministic disjoint sums \(q_n\).

**Local estimates.** The triangular interpolation argument is uniform in the geometry of a subset because a pivot is taken at a maximizer of absolute polynomial value on that subset. Norms of the resulting basis functions on it are at most one. Arbitrary pivot selection does not have this property. Take Taylor order \(L-1\) with \(L>\nu\). The high-frequency squared integral decays as \(h^{2\nu}\) and the low-frequency integral with factor \(|\omega|^{2L}\) is \(O(h^{2\nu-2L})\). This avoids a borderline logarithm at integral \(\nu\). Adding \(1/2\) costs nothing by polynomial reproduction. Conditional on the pre-fit history the true best active site has a fixed cell. Its one error plus the tournament reference error controls loss of that best site. No maximum over random candidate errors is taken. The inequality \(\|(a+Z){\bf1}_{Z\ge c a}\|_P\le C a(\|Z\|_R/a)^{R/P}\) shows exactly why \(\alpha R/P>1\) is needed in (2). For the gap maximum over the next active cell use its fixed parent and (4), taking zero if empty.

**Boundary \(p=1\).** A direct reproof of the transferred charge is useful. In a smooth chart the tangential Sobolev order is \(s=\nu+m/2\), obtained by integrating out normal frequencies after localization and flattening. Cauchy–Schwarz in the normal variables produces weight \((1+|\xi|^2)^{-s}\). The fixed smooth coordinate changes preserve these norms by derivatives and the fractional difference integral. On a chart cube \(U\) of side \(h\) approximate the signed extension \(G=\max_X f-f\) by a polynomial up to degree \(\lceil s\rceil-1\) with error \(E_U\le C h^\nu |G|_{\dot H^s(U)}\). To see it, rescale to the unit cube, set the means of all derivatives through that degree to zero by polynomial subtraction, use Poincaré successively or the fractional variance identity at top order, then embed \(H^s\) into continuous functions. Squared local seminorms add to at most the global squared norm. Consequently \(\sum_U E_U^2\le C B^2 h^{2m}\) here.

For each level and each chart cube let \(u_U\) be the largest charged gap there. Each cube meets boundedly many ambient cells, each contributing boundedly many first probes. If \(u_U\le 4E_U\), Cauchy–Schwarz costs at most \(C B h^{m/2}\) at that level. Otherwise \(V_U=\sup_U|G|\ge u_U>4E_U\). The polynomial gradient is bounded by \(C V_U/h\), so a fixed-depth dyadic descendant near an absolute maximizer has \(V_U/4\le |G|\le V_U\) everywhere. Spread the charge \(u_U\le C B h^m\) uniformly on that descendant. At any point, the first bounded number of charging levels each have density \(O(B)\). Every later charging cube lies inside the first charged descendant, hence its witness has gap at least \(|G(x)|/4\). The current descendant implies \(u_U\le4|G(x)|\). Thus \(h^{-m}\lesssim B/|G(x)|\), and the densities \(O(|G(x)|h^{-m})\) sum geometrically to \(O(B)\). Integration gives \(O(B)\) for the entire pass, including its last level. This transfer uses no local queue rule. Exceptional first probes above the fixed cutoff are bounded by the fixed-parent errors plus accumulated best loss, costing at most \(C B\sum_j[g/a_j+(g/a_j)^{1/4}]\).

For the preliminary ranking with \(v_j<1\), a score has norm of its error bounded by \(C\sigma_j\sqrt{v_j}\). Selection from \(M_j\) down to \(k_*\) costs at most \((M_j/k_*)^{1/R}\le 2^{1/R}v_j^{-2/R}\) in that estimate. Positive net exponent \(1/2-2/R\) covers even \(k_*=1\). At every later stage the real group size is at least one. The true length of the two preliminary batches must depend on the number of actual probes plus the prescribed slots. Padding each to \(M_j\) at every depth would lose the critical rate. End padding by the initial final reference costs \(O(Na)\) and restores deterministic tournament boundaries. The dense commit when the pass finishes early can be charged by \(T\) times the expected final gap of the virtually completed pass.

**Smooth case \(p<1\).** Put \(\alpha=p/4\), so \(\alpha R/P\ge32\). The stochastic sum has geometric ratio controlled by \(p/2-\alpha>0\), and first probes sum at rate \(B\) because \(1-p>0\). With \(a=\max(B/N,u)\), the fine reset count involves \(H(r_1/N)\). The ratio \(H(r_1)/H(r_1/N)\) is at most \(H(\min(N,r_1))\). If \(r_1\le\sqrt N\), \(Nu/B\ge N^{1/4}\), paying for the correction. Otherwise \(N<r_1^2\) and \(\sqrt Q/c=N^{1/8}/\sqrt{r_1}\le r_1^{-1/4}\). The initial coarse accuracy is good through \(n\le C r_1\). At later coarse resets \(t\), \(n\le2 t^{9/8}\) gives \(t^{-1/2}\lesssim n^{-1/4}\). The reserved one quarter of \(\theta_c^{R/P}\) dominates \(r_1^{-2}\) since \(R/(16P)\ge8\). The remaining power gives (19). The far-site exception has probability \(O(n^{-3R/16+P/8})\), exponent at most \(-382\). A fine pass starts at the same depth \(j_c\) as the last coarse level. Its initial cell gap maximum has unconditional norm \(O(c)\) by (4), even if membership was selected by earlier coarse estimates. Summing later fine probe costs gives \(O_p(B N^{-(1-p)/8})\) per pass, enough to absorb the excess reset count.

**Conditioning and stale probes.** Write \(S_n\) for the current mask, or for the pair of coarse and fine masks when both are present. On a shared-coarse reset, \(\mathcal A_{new}\) is independent of the entire old tournament and old fine mask *given* \(\mathcal C\) because only fresh slots and \(\mathcal C\) are used. The filler labels are never used in mask decisions. Conditioning on the new pair can reweight old errors through \(\mathcal C\). The conditional \(P\)-mean of the old bound in §10 and the tower property handle exactly this reweighting. If \(i\) is currently active and \(x_i<n^{7/8}\), then \(i\in\mathcal C\) and \(\Delta_i<a n^{-1/8}\le g_{old}\). The previous fine filter's exclusion guarantee is uniform given this coarse set, since the relative gap is no larger than the global gap. Thus \(\|J_i\mid S_n,\pi\|_P\lesssim n^{7/8-320/P}\). At a fresh coarse reset use the unconditional old mask. On ordinary epochs the pair predates all cache observations. Every combined reset after the first is at least the first scheduled fine reset. A latest combined reset \(s>1\) has next combined index at most \(2s^{9/8}\) because the next fine reset alone satisfies this inequality. Hence the full dyadic sum of stage-zero errors since \(s\) costs at most \(C n (u/a)/\sqrt s\lesssim n^{5/9}\) in current units. This argument never conditions on which cached estimate was reused.

For (13) the first term costs \(n^{50/9-6}2^{j(10/8-3)}=n^{-4/9}2^{-7j/4}\). The second costs \(n^{-2/45}2^{-7j/40}(1+C_{old})^{9/10}\) by Hölder with exponents \(10,10/9\). Fresh probes cost \(2^{-j/16}\sqrt{q_n}(1+x_i+H_i+J_i)^{3/4}\) before Young's inequality. Its fourth-power remainder sums in \(j\) and in dyadic \(n\) since \(\sum q_n\le Q/(Ka^2)\le1\). The small coefficient can be chosen after the mark constant in (9) is fixed. The sublinear term first gives a uniform bound, then summability follows by absorbing the linear contraction. These estimates require fixing the current ranks, using zero for absent labels and integrating over elimination. Conditioning on actual final survival would be invalid.

**Priority comparison.** For errors \(V\le1\), a better label's advantage in normalized score is at least \((3/4-5\eta/4)x_i+\beta_j(7-6)>0\) under the seven-unit priority separation. Better labels with that advantage must persist whenever \(i\) persists. The order statistic is computed after removing \(i\), leaving uniform reinsertion and \(\mathbb E U=2 k_j K/(m_g+1)\). Conditional Markov works on the rank-selected better labels because \(\pi\) is independent of the mask pair and (7) controls the maximum of conditional norms. No independence between their errors or between copies is needed. Splitting bands into fixed residue classes gives cumulative earlier counts bounded by \(m_g\). The excess band mass above the counting and rank bounds is at most \(\min(1,C2^j(\overline A_n^P+n^{-320}))\). Summing its \(1/P\) power uses (7). The normalized gaps double with the epoch and yield (15). In the mark argument \(\beta_j/\lambda_j=2^{-3j/32}\) absorbs \(2^{j/P}\), with slack \(1/32\). The forced-unit charge uses \(\sum_s g_s\le b\#\{s\}+C a\), valid also for the union of reset schedules. Filler regret uses (16) and the deterministic upper length of a whole epoch. In particular no per-slot variance estimates or side channel are required.

**Implementation details to specify.** Use the raw terminal estimate for \(F\) and raw stage-zero estimates for \(M_i\), with priority bonuses used only for elimination. Keep each new spatial pass's own decisions independent of old filler values. For an interrupted epoch, an analytical continuation using deterministic means is valid because gaps are nonnegative. The three links starting with `../outputs/BanditLab/` in the copy of the lower note under `outputs/BoundedReview/` should start with `../BanditLab/`. This audit covers the finite-cloud theorem. It does not license a claim for history-dependent laws or for an exact unknown total budget.

## Additional result — the sharp cost on deterministic clouds under a second budget

Fix the geometry and a constant \(c_0>0\) admissible for the two-bump construction with \(c_0 B_0\le1/32\). Use \(S\) for a real number, to distinguish it from the logarithmic function \(H\) in the audited notes. Define
\[
 S=\min\{N,(BT)^{p/(p+1)}\},\qquad b=B S^{-1/p},\qquad
 L=Tb/S\ge1,\qquad Q_*=(c_0/8)Tb .
\]
Consider \(BT\to\infty\), allowing \(N\) and \(B\) to vary. A single policy may know this envelope \(Q_*\). It is not told whether the actual budget is zero or positive. Write \(R_0\) for its worst expected regret on deterministic clouds and \(R_*\) for its worst expected regret at budget at most \(Q_*\).

**Claim.** Among policies with \(R_*=O(S\sqrt L)\) the optimal deterministic order is
\[
                       R_0\asymp S(1+\log L).                         \tag{A}
\]
More precisely, any fixed constant in the noisy guarantee gives a positive constant in the deterministic lower bound. There is one policy attaining both upper orders. The lower bound needs only independent identically distributed time vectors on a nested cloud, including alternatives with actual budget exactly \(Q_*\). For \(N\ge(BT)^{p/(p+1)}\), the price on deterministic clouds alone is \(\Theta((BT)^{p/(p+1)})\). With \(N=T\) and fixed \(B\), this exceeds the oracle deterministic rate by a polynomial factor, for every fixed \(p>0\).

The noisy target is the audited minimax order at \(Q_*\). For \(S=N\) the three noise scales divided by \(S\) are \(S^{1/p}L,\sqrt{c_0 L/8},(c_0/8)^{1/(p+2)}L^{(p+1)/(p+2)}\). For \(S<N\), \(L=1\), the second quantity is multiplied by \(\sqrt{N/S}\), and the interior branch is order one. To bound \(D+E\) when \(S=N,p\ge1\), use \(S b(1+\log(L/b))\lesssim S\sqrt L\). When \(S=N,p<1\), use \(B(1+\log T)=B[1+\log L+(1+1/p)\log S-\log B]\lesssim S\sqrt L\). If \(S<N,p>1\), bound \(D+E\lesssim_p B T^{1-1/p}\lesssim S\) by maximizing \(z^{-(1-1/p)}(1+\log z)\) at \(z=T/N\ge1\). For \(S<N,p\le1\), \(B(1+\log T)\lesssim S\). These constants are uniform for \(0<B\le B_0\).

### Lower proof

The no-success coupling is the one used for finite arms in [ADAPTIVE](ADAPTIVE.md). The packing size and atom height must both vary to get the spatial frontier. Suppose \(R_*\le C S\sqrt L\) with \(C\ge1\). Choose \(\kappa\in(0,1/2)\) sufficiently small in terms of \(C,c_0,p\). Take
\[
 M=\max(2,\lfloor\kappa S\rfloor),\quad A=c_0 B M^{-1/p},\quad
 v=Q_*/T,\quad d=A+v/A,\quad \rho=A/d .
\]
Eventually \(2\le M\le S\), \(M/S\ge\kappa/2\), and \(v/A=(M/S)^{1/p}/8\). Thus \(d<1/2\) and
\[
       -\log(1-\rho)\le \rho/(1-\rho)=A^2/v\le C_\kappa A .
\]
Use the first \(M\) disjoint bumps. Under the deterministic null the displacement from \(1/2\) is \(A\phi_1/2\). Under alternative \(i\ge2\) add \(d\phi_i\) with probability \(\rho\) independently each time, otherwise zero. The alternate mean adds \(A\phi_i\), the maximum variance is \(A(d-A)=v\) and the reward always lies in \([0,1]\). There is no additive sign here. The null must be deterministic.

Let \(N_i\) count queries in support \(i\) under the null and let \(n_i=\mathbb E_0 N_i\). Coupling the private tape and requiring no success on those queries gives
\[
 R_i\ge (A/2)\mathbb E_0[(T-N_i)(1-\rho)^{N_i}]
          \ge (A/2)(T-n_i)(1-\rho)^{n_i}.
\]
Every other query costs at least \(A/2\) under alternative \(i\), and the second inequality follows by convexity in \(N_i\). If \(n_i<T/2\) then
\[
 C_\kappa A n_i\ge \log\frac{TA}{4 C S\sqrt L}
       =\log\left[\frac{c_0}{4C}(S/M)^{1/p}\sqrt L\right].
\]
For \(S\ge2/\kappa\), choose \(\kappa\) so the bracket is at least \(2\sqrt L\). For \(2\le S<2/\kappa\), \(L\to\infty\) uniformly as \(BT\to\infty\) and the same logarithm is eventually at least \(\frac14\log L\). If \(n_i\ge T/2\), \(A n_i\gtrsim S L\) already suffices. Summing the null loss \((A/2)\sum_{i=2}^M n_i\) proves (A) because \(M-1\gtrsim_\kappa S\).

### Matching upper proof

If \(S<N\), the known-envelope upper bound itself costs \(O(S)\) throughout, proving both orders. Here is a prefix for \(S=N\) that never needs variance data. It works with any suffix learner. On the first rejected check discard the prefix, including that observation, and start the suffix learner the next round. All calls stop at the horizon. The prefix costs \(O(N(1+\log L))\) **on every instance**. On deterministic instances it never rejects. With the known-\(Q_*\) policy as suffix this proves the result. The suffix can use a fresh horizon \(T\), since a shorter prefix of its run costs no more than its full regret with deterministic true means appended to the unused slots. Future reward vectors are independent conditional on the stopping history.

**Spatial checks.** Here \(b=B N^{-1/p}\), \(L=Tb/N\). Set \(g=b/L=N/T\), \(a_j=B2^{-j\nu}\), \(J=\max\{j:a_j\ge b\}\), and
\[
    n_j=1+\left\lceil C_1 a_j^{-1}(1+\log(a_j/g))\right\rceil
\]
for a large fixed \(C_1\). Use the bounded-size polynomial pivots and occupied cells of §1 of the candidate policy. At each level on the currently active sites, query each pivot \(n_j\) times, rejecting at the first observation that differs from its first value. Fit the interpolants to those first values and clip predictions \(P(i)\) to \([0,1]\). Choose a global maximizer \(y\) of \(P\) over active sites. Validate it with \(n_j\) fresh calls, rejecting immediately if \(|Y-P(y)|>A_0 a_j\), where \(A_0\) is the deterministic approximation constant. Keep sites with \(P(i)\ge P(y)-(2A_0+2)a_j\). This keeps \(y\). Take nested dyadic children and continue through level \(J\). On deterministic instances the fit error is at most \(A_0a_j\) and all checks pass.

Here and below one may analyze full checks by appending deterministic true means. Conditional on reaching a level and its starting history, let \(x\) be a best active site and \(\delta\) its global gap. On completing all fits, for every fixed cell \(U\)
\[
 |P(i)-\mu_i|\le A_0a_j+Z_U,\qquad
 Z_U=\Lambda\max_{\text{pivot in }U}|Y_{\rm first}-\mu| .
\]
Set \(Z_U=0\) in empty cells. In statements with a completion indicator set unmade quantities to zero. Conditional on the first value \(z\) of a pivot, its chance of matching on any fresh call is at most \(1-|z-\mu|\), by boundedness. A union bound over this cell's bounded number of pivots gives
\[
 \Pr(\text{fits complete}, Z_U>t\mid\text{start})
       \le C e^{-(n_j-1)t/\Lambda}.
\]
This holds for \(U_x\), fixed at entry. Given completed fits put \(E=(P(y)-A_0a_j-\mu_y)_+\). The chance of validation rejection on each call is at least \(E\), since \(P(y)\le1\). Thus the chance all calls pass is at most \(e^{-n_j E}\), and the conditional expected number of validation calls times \(E\) is at most one, including a triggering call. This last inequality controls the selected maximizer even when one of many cells has a grossly inflated score.

With \(Z=Z_{U_x}\) one has
\[
  \Delta_y\le\delta+2A_0a_j+Z+E .
\]
If the best \(x\) is dropped, \(Z+E\ge2a_j\) follows from the cutoff. On successfully finishing the level, the increase in best surviving gap is therefore at most \(C(Z+E-a_j)_+\). Its expectation times the success indicator, conditional on entry history, is at most \(C g(g/a_j)^2\) by integrating the two exponential tails and choosing \(C_1\) sufficiently large. Consequently at every level the expected best gap times the entry indicator is \(O(g)\). A survivor \(i\) of cell \(U\) also satisfies
\[
       \Delta_i\le\delta+(4A_0+2)a_j+Z+Z_U .
\]
The maximum gap of the sites entering a fixed child cell, multiplied by the entry indicator and set to zero if empty, has expectation \(O(a_j)\). At the root use oscillation. Thus the expected cost of all pivot calls at level \(j\) is \(O(M_j n_j a_j)\) where \(M_j\asymp (B/a_j)^p\). The validation bound on \(E\), and the integrated bound on \(Z\) after completed fits, give cost \(O(1+n_j a_j)\) for validation, even on rejection. Total spatial cost is bounded by
\[
        C\sum_{j=0}^J M_j(1+\log(a_j/g))\le C_p N(1+\log L)
\]
by a geometric sum backward from \(J\). The final active set has expected best gap times success \(O(g)\), and each fixed label has expected gap times active membership \(O(b)\).

**Checks after the spatial pass.** For each remaining site \(i\) freeze its first fresh observation \(z_i\), requiring \(1+\lceil 1/b\rceil\) total matching calls per site. Reject on any mismatch. This costs \(O(N)\) in expectation by the final per-site bound. Write \(z=\max_i z_i\), \(d_i=z-z_i\). In epochs \(e=0,1,\ldots\) use
\[
 m_{ei}=\left\lceil \frac{4}{\max(d_i,b2^{-e})}\right\rceil
 \quad\text{calls to each remaining site},\qquad
 D_e=N\lceil4\,2^e/b\rceil
\]
total slots, filling the rest with a maximizer of \(z_i\). Reject immediately on any difference from the frozen value, including fillers. Any fixed order works. At most \(O(1+\log L)\) epochs start because completed lengths grow geometrically.

Let \(\delta_J\) be the final active best gap, \(i_*\) a fixed best remaining site chosen for analysis before freezing, and \(\eta=(\mu_{i_*}-z)_+\). Each epoch pull at \(i\) costs at most
\[
       \delta_J+\eta+d_i+|z_i-\mu_i|.
\]
The first terms total \(O(Tg)=O(N)\) in expectation. Apparent gaps cost at most \(5N\) per epoch including interruption. The last terms total at most one in expectation because each is bounded by the conditional probability of the unique rejection on the current call. For \(\eta>0\) set \(h=\mu_{i_*}-z_{i_*}=\eta+d_{i_*}\). Given a completed freeze, through the first epoch \(e_0\ge0\) with \(2^{e_0}h/b\ge1\), the \(\eta\)-cost is at most \(CN\max(1,h/b)\). In each full epoch from \(e_0\) onward the schedule contains at least \(4/h\) probes of \(i_*\), each having matching probability at most \(1-h\). Survival to the next epoch costs a probability factor at most \(e^{-4}\). This beats the doubling of \(D_e\), so the entire conditional \(\eta\)-cost obeys the same bound up to a constant. Given the history before freezing,
\[
 \Pr(\text{freeze succeeds},\,\mu_{i_*}-z_{i_*}>t)
       \le e^{-t/b}.
\]
Consequently the unconditional contribution is \(O(N)\). This completes the prefix proof and (A), since \(1+\log L=O(\sqrt L)\).

**Dense version of the prefix.** For \(S<N\), one may also run exactly the spatial checks with \(g=b=S/T\), stopping at \(J=\max\{j:a_j\ge b\}\). The charged cell sum is \(O(S)\) since \(M_J=O(S)\). On success commit to the final validated \(y\) without further checks. Its expected gap times success is \(O(b)\) by the bound on \(\Delta_y\), the fit tail and the validation tail for \(E\). Hence the prefix bound \(O(S)\) holds even if no suffix is invoked. As in the sparse construction it never rejects on deterministic instances.

The two-budget statement does not construct one policy optimal at every unknown positive variance budget. It shows a precise price of simultaneously protecting against one noisy scale while minimizing deterministic regret. The prefix guarantee itself requires no envelope and can be combined with other suffix policies. The proof assumes exact comparisons of bounded real observations, as in the finite-arm precursor.
