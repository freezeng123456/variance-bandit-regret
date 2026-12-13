# Independent upper-bound review

## Working brief

**Question.** Does the inspection policy achieve the claimed leading constant uniformly over supplied moment orders, including the transition at \(r=1\)?

**Assumptions.** Fixed \(K\ge2,Q>0\), bounded observations, constant conditional means and a public-history kernel sampled independently of the current fresh coins. The lower argument is taken as given.

**Evidence.** I found no failing upper-bound regime. The median product, epochwise budget split and waiting-time recursion survive adaptive laws. Both ordinary-play regimes admit a single simpler policy. Its proof sums normalized errors over all batches before estimating regret.

**Obstacle.** Padding a weighted run by a common value costs zero comparator regret but may charge a large squared error relative to distinct centers. The stopped argument in the reviewed proof avoids this. The simpler policy below uses only deterministic own-mean padding.

**Next decisive test.** Check the summed error argument independently, especially the reverse geometric sum over reuses of a cached median and the endpoint \(\kappa=0\).

## Scope of review

I reviewed the 171-line version of [MOMENTS.md](MOMENTS.md) with SHA-256 prefix 18e721db543c, alongside [MOMENT_FINE.md](MOMENT_FINE.md) and [WEIGHTED.md](WEIGHTED.md). This report proves an upper bound only. It makes no claim about papers, lower bounds or implementation performance.

Throughout, the conditional law at a real slot is the public-history kernel even after adjoining past private policy coins. A fresh diagnostic mark is independent of the current vector. An ordinary action uses a separate fresh coin. These properties hold by construction for a public-history kernel with independent learner randomization. If the definition instead allowed the environment to depend on hidden private policy randomness while imposing mean stationarity only after averaging it out, one would have to check the enlarged filtration separately.

## A shorter ordinary-play argument

Use any \(0\le\kappa\le1/2\), \(s=1/(1-\kappa)\), \(\mathcal H\) the starting history, and \(Q_{\mathcal H}=(\mathbb E_{\mathcal H}V_R^s)^{1/s}\), where \(V_R\) counts only the real slots of this run. Let \(a\ge w>0\) be chosen at the start, with \(w\) a bound on the diameter of the active means. Use \(X_*=\log(eT)\) and
\[
 F_\kappa=\frac{\log(1+\kappa X_*)}{\kappa},
 \qquad L_\kappa=\min(X_*,1/\kappa)
\]
with both defined as \(X_*\) at zero. A single policy has conditional expected cumulative mean gap at most
\[
 C_K\left[wF_\kappa+aL_\kappa+a(Q_{\mathcal H}/a^2)^{1+\kappa}\right]. \tag{A}
\]
In particular there is no \(1/\kappa\) in the variance charge. All constants below are independent of \(\kappa\).

### Rules

Use the dyadic ordinary epochs, previous winner as filler, and quota groups of MOMENT_FINE. At size \(n=2^u\), a group fixed at its start uses fresh target probability \(m/n\) until \(m\) successes, fills all other slots with the filler and pads to length at least \(n\). When the filler equals the target, average all \(n\) target observations and call \(m\) of these slots probes. Use three successive groups with the same parameters for each batch and the median of the group averages. The conditional expected length of each group is at most \(2n\). After an adaptive stop or horizon, continue the proof with fresh coins and deterministic own-mean vectors. This increases accumulated gap weakly and contributes zero additional variance. A real run slot must be designated before the ordinary action coin. The diagnostic coin can decide that designation.

Set
\[
 d=2(1+\kappa),\quad \alpha=1-1/d,\quad \rho=\kappa/4,\quad
 \beta=1-\rho,\quad c=1+\rho .
\]
Calibrate at \(n'=2^{u_j}\) where \(u_0=0,\ u_{j+1}=\lfloor c u_j\rfloor+1\). Each calibration takes one batch of quota one per arm and stores its median. With \(e_n=a/n\) let \(h_i=(\max_l Y_l^- - Y_i^-)/e_n\) from the preceding epoch's estimates, initially zero. Use the latest cached calibration median for \(Y_i\) if \(h_i>n^\beta\). Otherwise take a new regular batch with \(m_i=\lceil n/(1+h_i)^{2\alpha}\rceil\). A maximizer of the resulting estimates is the next filler. In each epoch at least one regular batch is fresh, so it suffices to charge the complete extended epochs \(n\le T\).

There are \(O(F_\kappa)\) calibration epochs. At \(\kappa=0\) every epoch is one. Otherwise \(u_{j+1}-u_j\ge(1+\rho u_j)/2\), so \(1+\rho u_j\ge(1+\rho/2)^j\). The condition \(u_j\le\log_2 T\) yields the claim.

### Product summed across batches

For a group \(j\) in a batch \(b\), define \(U_{bj}=nm|G_{bj}-\mu_i|^2\) and its variance spend \(V_{bj}\). On a skipped batch set both to zero. Conditional on group start, \(\mathbb E U_{bj}\le\mathbb E V_{bj}\) under that conditioning. The selected centered increments are orthogonal, with conditional second moments at most \((m/n)v_t\). A deterministic time cutoff and Fatou justify unbounded waiting. For identical filler and target the left side has an additional factor \(m/n\le1\). The parameters are fixed throughout each batch. A completed earlier \(U_{bj}\) is measurable at a later group start. Thus for any pair \(j<k\), when \(\kappa>0\),
\[
\begin{aligned}
 \sum_b\mathbb E_{\mathcal H}\min(U_{bj},U_{bk})^{1+\kappa}
 &\le\sum_b\mathbb E_{\mathcal H} U_{bj}^{\kappa}V_{bk}\\
 &\le\left(\sum_b\mathbb E_{\mathcal H} U_{bj}\right)^\kappa
       \left(\sum_b\mathbb E_{\mathcal H} V_{bk}^{s}\right)^{1/s}
 \le Q_{\mathcal H}^{1+\kappa}.
\end{aligned}
\]
The middle step applies Hölder on the product of conditional probability and batch counting measure. Each column of groups is disjoint in time, so \(\sum_b V_{bk}^s\le V_R^s\). At zero use \(\min(U_{bj},U_{bk})\le U_{bk}\). A median error forces two absolute group errors at least as large, giving for \(Z_b=\sqrt{nm}|Y_b-\mu_i|/a\)
\[
 \sum_b\mathbb E_{\mathcal H} Z_b^d\le 3(Q_{\mathcal H}/a^2)^{1+\kappa}. \tag{B}
\]
Include each actual calibration batch exactly once in this sum.

### Reuse of medians and a deterministic contraction

Let \(x_i=n\Delta_i/a,\ \eta=1/100\), \(S_n=\max_i(|Y_i-\mu_i|/e_n-\eta x_i)_+\), \(D_n=(S_n-1)_+\), with both preceding quantities initialized at zero. Comparing previous estimates to the best mean gives
\[
 (1-\eta)x_i-4S_{n/2}\le h_i\le (1+\eta)x_i+4S_{n/2}
\]
for \(n>1\). The upper inequality holds at initialization, where \(x_i\le1\).

A fresh estimate has normalized error at most \((1+h_i)^\alpha Z_b\) by its quota. On a skip at \(n\) using calibration \(n'\), the bound becomes \((1+h_i)^\alpha b(n,n') Z_b\), with
\[
 b(n,n')=n^{1-\alpha\beta}/\sqrt{n'} .
\]
Indeed \(h_i>n^\beta\). Since \(1/2\le\alpha\le2/3\),
\(\alpha\beta\ge1/2+\kappa/6\ge1-1/(2c)\). Until the next calibration \(n\le(n')^c\), so \(b\le1\). For each fixed \(n'\) the dyadic coefficients \(b^d\) grow by a factor \(2^{d(1-\alpha\beta)}\ge 2^{2/3}\) per epoch and end at most at one. Their sum is bounded by \(1/(1-2^{-2/3})\) uniformly, regardless of which skips occur.

Write \(R_{ni}\) for the corresponding \(Z_b\) or \(bZ_b\). By (B) and the reuse sum,
\(\sum_{n,i}\mathbb E_{\mathcal H} R_{ni}^d\le C(Q_{\mathcal H}/a^2)^{1+\kappa}\).
Young's inequality with fixed \(\lambda=1/256\) gives \(R(1+h)^\alpha\le\lambda(1+h)+CR^d\). The coefficient is uniform since \(d=1/(1-\alpha)\in[2,3]\). Using \(\lambda(1+\eta)<\eta\) gives
\[
 S_n\le\lambda+4\lambda S_{n/2}+C\sum_i R_{ni}^d,\qquad
 D_n\le4\lambda D_{n/2}+C\sum_i R_{ni}^d.
\]
It follows that \(\sum_n\mathbb E_{\mathcal H}D_n\le C(Q_{\mathcal H}/a^2)^{1+\kappa}\).

### Cost accounting

* For fixed positive gap, \(x_i\) doubles, so the portion at \(x_i\le16\) sums to at most 32. Zero gaps cost zero. A win at \(x_i>16\) forces \((1-\eta)x_i\le2S_n\), so \(x_i\le C D_n\). Given this win the conditional expected length of the next epoch is \(O_K(n)\). Thus all filler charges, including initialization, cost at most \(C_K a(1+\sum_n\mathbb E_{\mathcal H} D_n)\).
* For the unrounded regular charge \(3a x_i/(1+h_i)^{2\alpha}\) at \(x_i>16\) and \(h_i\ge x_i/4\), sum \(O(a x_i^{1-2\alpha})\) over doubling gaps. The sum is \(O(a L_\kappa)\) by \(2\alpha-1=\kappa/(1+\kappa)\) and the finite epoch count. Otherwise \(h_i<x_i/4\) forces \(x_i\le C D_{n/2}\). The small-gap portion again sums to \(O(a)\).
* Rounding adds at most \(3a x_i/n\) on a fresh batch. Here \(x_i\le C(n^\beta+1+D_{n/2})\), including initialization. The sum of \(n^{\beta-1}\) is \(O(L_\kappa)\) since \(1-\beta=\kappa/4\).
* Calibration probes cost at most \(3Kw\) per calibration. Adding the bounds gives (A).

For a start-measurable event \(A\) where the width is valid, \(1+\kappa\le s\le r\) gives \(\mathbb E[\mathbf1_A Q_{\mathcal H}^{1+\kappa}]\le Q^{1+\kappa}\) by Jensen and monotonicity. With \(a=w\), the bound on that event is
\[
 C_K\left[\Pr(A)w F_\kappa+ Q^{1+\kappa}w^{-1-2\kappa}\right], \tag{C}
\]
since \(L_\kappa\le C F_\kappa\). Use \(\kappa=0\) below the transition cut, and \(\kappa=\min(\theta,1/2)\) above it. The safe run uses \(w=8\tau\) and the restarted run \(w=1\). Below the cut the bounds are \(O_K(\tau X+Q/\tau)\) and \(O_K(P X+Q)\), with \(P\) the restart probability. Above it the variance terms are at most \(O_Q(1+(\log h)^2)=o(M)\) and \(F_\kappa=O(M)\). Thus (C) suffices throughout. At \(\kappa=0\), an even shorter variant takes one group per arm, skips no arms and uses no calibrations. The same contraction uses \(\sum\mathbb E Z_b^2\le Q_{\mathcal H}/a^2\).

## One inspection schedule for every supplied order

Keep the original moment reduction \(r\leftarrow\min(r,\sqrt{\log h})\) and recompute \(\theta,M\) with the reduced order. Use the ordinary policy (C) with \(\kappa=\min(1/2,\theta)\) throughout. Replace both rows of the inspection table by
\[
 L=\log M,\qquad \tau=L^{-2},\qquad n_0=L^6,\qquad A=L/r-6\log L.
\]
The pilot, diagnostic epochs, restart and safe set are unchanged. The lower estimate \(M\ge\log(1+X/h)\) follows from concavity. Thus \(L\ge\log h-O(1)\), \(r\log L/L=o(1)\) and \(A\sim L/r\to\infty\) uniformly. The pilot costs \(O_K(L^6)\). The original survival inequality gives \(S\le2L^6+M(2Q/L^2)^r=o(M)\), and the restart probability is at most \(4Q/L^2\). In (C) the two variance charges are \(O_Q(1+L^4)\).

For both the inspection count and ordinary-play term put \(z=\theta X/h,\ H=\log(1+z)\). Then
\[
 M=\frac Xh\frac{\theta}{\log(1+\theta)}\frac{\log(1+z)}z,
 \qquad h-\log h-H\le L\le h-\log h+O(1)
\]
by \(\log(1+z)\ge z/(1+z)\) and continuity at zero. If \(H\le\sqrt h\), then \(L\sim h\), \(\theta\le h\exp(\sqrt h-h)\) and \(A\sim h\). Concavity gives \(\log(1+\theta X/A)\le(1+o(1))H\), with separate count \(J\le1+X/A\) at zero. The same concavity gives \(\log(1+\theta X_*)\le (hX_*/X)H\), hence \(F_\kappa/M=O(h)=O(L)\). If \(H>\sqrt h\), then both \(\log(1+\theta X/A)\) and \(\log(1+\theta X_*)\) are at most \(H+\log(2h)=(1+o(1))H\). In that case \(F_\kappa/M=O(1)\) since \(\kappa\ge\theta/2\). Altogether \(J\le(1+o(1))M\) and the two ordinary leading terms in (C) sum to \(O_{K,Q}(F_\kappa/L^2)=o(M)\). This removes the threshold from the policy while retaining the same coefficient.

## Checks on the original derivation

**Original ordinary proof.** The single-pair bound (3) holds for random quotas decided before the first group, by the same tower step as (B). For the original parameters \(p-1=3\kappa/4-\kappa^2/4\ge5\kappa/8\), \(\gamma=(1-\kappa/4)^{-1}<s\) and \(\alpha\beta=1/2+3\kappa/32-\kappa^2/128\ge1-1/(2c)\). The calibration calendar with repeated rounded exponents removed gives \(n'\ge n^{1/c}/2\). The fresh and skipped excess estimates in MOMENT_FINE depend on bounded Young coefficients and Hölder with constant one. Dividing by \(B=z^{1/(1-\alpha)}\) leaves a contraction for large excess uniformly since \(\alpha\le9/16\). The three dyadic sums lose at most \(C/\kappa\) each, additively. Before exponent \(1/\kappa\) there are at most \(1+1/\kappa\) distinct integer exponents. Those after that threshold up to \(\log_2 T\) number \(O((1+\log(1+\kappa X))/\kappa)\). The start-conditional budget charge averages by \(s\le r\) and \(\gamma<s\). The original (2) holds for its specified \(\gamma\). The notation \(1<\gamma<s\) should be read as existence of that choice.

**Stopped weighted policy.** The barrier curvature on \(0<y_i/p_i\le2\) gives the quadratic coefficient \(1/4\) and the power regularizer gives \(\beta_t p_i^\alpha(1-\alpha)/8\). Beyond ratio two the stability expression decreases. The bound \(2z_t/\beta_t\), telescoping potential and predictor square-loss identity hold pathwise through the realized last slot. For \(N\le T\) active slots use the fixed nominal \(T\) comparator, the upper bound \(K\log(eT/K)\) for visit costs, and \(\beta_{N+1}\). Unbiasedness and weighted second moments are charged only on slots designated before the fresh ordinary draw. A zero-slot run costs zero. On a safe start each active mean is at distance at least \(\tau\) from the clipping endpoints. Projection decreases the squared deviation from that arm's true mean. Its expected absolute change in observation is at most \(v_t/\tau\) before scaling. The two comparison biases cost at most \(2Q/\tau\). After undoing the interval normalization the square-root term costs \(O_K(\sqrt Q)\). These justify the stated stopped bound. The unused common-value padding suggestion should be omitted or replaced by deterministic own-center padding, which costs zero additional squared deviation and gives nonnegative extra comparison gap against a true maximizer.

**Pilot and hazards.** Safety retains a best label and gives width \(8\tau\). A conflict forces some diagnostic error above \(\tau/2\), giving \(P\le4Q/(n_0\tau^2)\) by predictable marking. With an unsafe pilot fix the smallest index among labels whose absolute errors exceed \(2\tau\). The event of reaching the next epoch requires observing this label with error above \(\tau\) during the current epoch, and only while still in that epoch. Its current mark probability is at most \(1/n_j\). This proves (6) without conditioning on future survival. The event of entry can depend arbitrarily on the past. All real epoch variance spends are disjoint, including the conflict slot and excluding its subsequent suffix. Thus \(\sum q_j^r\le Q^r\) after the finite-order reduction. The conditional expected waiting cost per reached epoch is at most \(Kn_j\). The terminal phase has length at most \(n_J\). Partial epochs also have at most \(K-1\) positive-gap labels among their distinct probes, each costing at most one.

**Survival sum.** Multiplication by \(n_{j+1}=e^A n_j^{1+\theta}\) yields \(x_{j+1}\le e^A\tau^{-2}q_jx_j^\theta\). Sequence Hölder gives \(S\le n_0+e^A\tau^{-2}Q S^\theta\), with direct summation at \(r=1\). Either \(S\le2n_0\) or \(S\le(2e^A\tau^{-2}Q)^r\). In the small-\(\theta\) row this second quantity equals \(M(2Q)^r h^{-6r}\). In the other row its ratio to \(M\) is \((2Q(\log h)^2)^r/\sqrt M\), which vanishes since \(M\gtrsim h\) and \(r\le\sqrt{\log h}\).

**Uniform counting and transition.** Replacing \(r\) by \(\min(r,\sqrt{\log h})\) changes \(M\) uniformly by a relative \(o(1)\) because whenever active both numerators are \(h-\log h+o(1)\) and both denominators tend to \(\log 2\). In row one \(M\ge X\log(1+h)/h^2\), \(r=1+o(1)\), \(A/h\to1\), and the pilot, restart and safe-run costs vanish relative to \(M\). Concavity of \(\log(1+u)\) makes replacing \(h\) by \(A\) a relative \(o(1)\) even as \(\theta X/h\to0\). At zero the count is at most \(1+X/A\). In row two \(\theta M\ge\log(1+h)\), \(\kappa\ge\theta/2\) and \(\log(1+\theta X)\le2\log(1+\theta X/h)\), giving \(F_\kappa=O(M)\). If \(\theta\le e^{-h/2}\), then \(M\ge e^{h/2}\log(1+h)\), so \(A\gtrsim h\). The extra numerator in the count is \(O(1)\) against at least \(\log(1+h)\). Otherwise the numerator is at least \(h/2-\log h\) and replacing \(h\) by \(A\ge1\) costs at most \(\log h\). This proves the uniform upper coefficient \(K-1\). For \((r-1)X/h\to z<\infty\), \(\theta X/h\to z\) and \(\theta/\log(1+\theta)\to1\), giving the stated ratio \(\log(1+z)/z\) with value one at zero.
