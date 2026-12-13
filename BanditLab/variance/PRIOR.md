# Announced noise, cumulative regret and a bounded-reward obstruction

I found no primary source establishing the exact iterated-logarithm rate for **ordinary cumulative regret** with fixed means on a fixed finite arm set and independent Gaussian noise of known standard deviation \(v_t=1/t\). The search covered heteroscedastic, vanishing and time-dependent noise, prefixed variance sequences, cumulative variance budgets, fixed-action linear and kernel bandits, harmonic precision and log-star lower bounds. This is a search finding. Priority remains unverified.

Here \(V\) bounds \(\sum_t v_t^2\) almost surely, \(v_t\) is the common sub-Gaussian scale announced before action selection and \(L(T)=\log^* T\) counts logarithms until reaching one. For **fixed** \(K\ge2\) and fixed positive range bound, the accompanying arguments specialize to \(\Theta(1+L(T))\) on this one schedule. The upper bound uses \(V\le\pi^2/6\). In the testing lower bound the changed arm’s prefix divergence is at most a constant times \(\sum_{t\le n}t^2=O(n^3)\), sufficient for the same tower of deadlines. Writing **variance** \(1/t\) instead gives \(V\asymp\log T\), so the same budget upper bound alone would leave a gap.

## What prior results establish

* [Jia, Qian, Rakhlin and Wei, NeurIPS 2024, §§2–3, pp. 3–4](https://arxiv.org/pdf/2410.12713#page=3) explicitly discuss a history-dependent variance selected before the action. [Algorithm 2 and Corollary 4.1, p. 8](https://arxiv.org/pdf/2410.12713#page=8) group rounds by disclosed noise scale for realizable contextual bandits. The high-probability rate is \(\widetilde O(\sqrt{A\Lambda\log(|\mathcal F|/\delta)}+d_{\rm elu}\log(|\mathcal F|/\delta))\). Their opening model assumes bounded rewards. [Theorem 4.1, p. 5](https://arxiv.org/pdf/2410.12713#page=5) uses constant variance. Hidden logarithms matter when the variance budget stays bounded.
* [He and Gu, ICLR 2026, Theorem 4.1, p. 5](https://arxiv.org/pdf/2503.12020#page=5) give a contextual lower bound for an entire sequence supplied in advance. [Theorem 5.2 and Remark 5.3, pp. 8–9](https://arxiv.org/pdf/2503.12020#page=9) treat adaptive variance selected before the decision set is constructed. [Remark 4.5, p. 7](https://arxiv.org/pdf/2503.12020#page=7) and [Corollary 5.6, p. 10](https://arxiv.org/pdf/2503.12020#page=10) explain why fixed actions are different. A noiseless initial spanning set can determine all means despite arbitrarily many later noisy rounds. A budget lower bound permits selecting a difficult schedule.
* [Zhao et al., ICLR 2026, Assumption 3.2 and Remark 3.4, p. 5](https://arxiv.org/pdf/2607.23679#page=5) consider a fixed linear action set with positive lower and upper scale bounds. [Theorems 5.3 and 6.1, pp. 9–10](https://arxiv.org/pdf/2607.23679#page=9) concern **simple regret** and reciprocal variances, with a correction for the most precise observations in the finite-set upper bound. They explicitly flag the difficulty of transferring this dependence to cumulative regret. An accurate recommendation at time T does not repay early exploration costs.
* [Iwazaki and Takeno, ICML 2025, Assumption 2.2, p. 4](https://arxiv.org/pdf/2502.06363#page=4) assume independent noises. [§6 and Corollaries 6.1–6.2, p. 10](https://arxiv.org/pdf/2502.06363#page=10) disclose proxies at the **end** of each round and obtain cumulative budget lower bounds using a constant variance choice. [Theorems 6.3–6.4, p. 11](https://arxiv.org/pdf/2502.06363#page=11) give finite-domain kernel bounds for \(V_T=\Omega(1)\), including the Matérn cumulative term \(\widetilde O(V_T^{\nu/(2\nu+d)}T^{d/(2\nu+d)})\) for \(d\le2\nu\). These results allow horizon logarithms and do not resolve the fixed-arm question.

## Two proof checks

**Predictable scales.** Even with a fixed almost-sure cap, conditioning on the entire realized scale sequence can reveal earlier noise. For example, let the first error be standard normal and announce \(v_2=1\) for a positive first error and \(v_2=0\) otherwise. The first error conditioned on \(v_2=1\) has positive mean. Use the conditional moment bound at each update with predictable precision weights. A deterministic cap supplied to the policy differs from an unknown, random terminal total. A proof for a known cap alone gives no automatic adaptation guarantee.

**KL direction.** [Scarlett and Cevher, Lemma 4, Eq. (24), p. 13](https://arxiv.org/pdf/1901.00555#page=13) bound mutual information using the average \(D(P_i\Vert Q)\). [Singh, AISTATS 2021, Lemma 8 and application to Theorem 9, pp. 7–8](https://proceedings.mlr.press/v130/singh21a/singh21a.pdf#page=7) use \(D(P_0\Vert P_i)\). For the intended distinct-pair separation this reverse-KL premise is insufficient. Take \(P_0=\delta_0\) and \(P_i=.99\delta_i+.01\delta_0\). The reverse divergences equal \(\log100\), eventually below \((\log M)/16\) for M alternatives, but reading the symbol has worst error .01. Even for equal-variance Gaussians, adaptive transcript divergences average pull counts under different laws. The prefix proof here legitimately uses reverse KL through **binary** data processing for an omission event. It never invokes the disputed many-way bound.

## A separate implication for bounded observations

[Zhang, arXiv:2610.26116, §2, pp. 3–4](https://arxiv.org/pdf/2610.26116#page=3) fixes independent-in-time reward laws on \([0,1]\). [Theorem 4.1, Eqs. (13), (15), p. 7](https://arxiv.org/pdf/2610.26116#page=7) leaves open removal of a logarithmic factor. With fixed means, the benchmark is \(\min\{T,A+\sqrt{AQ}\}\) for A arms and total per-round maximum variance bounded by Q. The following independent argument rules out a universal constant times this benchmark. It leaves room for a smaller logarithmic loss.

Take \(A=2,Q=1\). Arm one pays \(1/2\) deterministically. At time t set \(p=1/(32t^2)\). Arm two has one of two laws on \((0,1/4,3/4,1)\),

\[
 P_{-,t}=(5p,1-7p,p,p),\qquad P_{+,t}=(p,p,1-7p,5p).
\]

Their means are \(1/4,3/4\) and both variances equal \(9p/8\), with total below one. Let R be the larger expected cumulative regret of any policy in these two worlds. Write \(\tau_i\) for the ith arm-two pull, infinite if absent. Starting at \(h_0=0,H_0=1\), put

\[
 b_j=\lceil16\cdot2^j(1+R)H_j\rceil,\quad
 h_{j+1}=h_j+b_j,\quad H_{j+1}=32h_{j+1}^2 H_j.
\]

For \(h_{j+1}\le T\), let \(E_j\) denote meeting all deadlines \(\tau_i\le h_i\) through j and missing the next one. Under the plus law this costs at least \(b_j/4\), so \(P_+(E_j)\le4R/b_j\). On this event the prefix likelihood ratio through \(h_{j+1}\) is at most \(\prod_{i\le j}32h_i^2=H_j\), since each arm-two outcome has ratio at most \(1/p_{\tau_i}\) and the policy kernels cancel. Thus \(P_-(E_j)\le2^{-j}/4\). With probability at least one half all n deadlines through \(h_n\le T\) succeed under the minus law, implying \(R\ge n/8\).

Since \(h_j\le H_j\), \(\log H_{j+1}\le3\log H_j+O(j+\log(2+R))\). Hence \(\log H_n\le C3^n\log(2+R)\). If \(R<\log\log T\), take \(n=\lfloor\log\log T/(2\log3)\rfloor\) to ensure \(h_n\le T\) for large T. Either way \(R=\Omega(\log\log T)\). This construction exploits a bound on actual variance. Its rare large errors do not satisfy the much smaller sub-Gaussian proxy used in the Gaussian example.

### Matching upper bound on this two-arm slice

The same bounded-reward model with two fixed means, independent rounds and \(Q\le1\) admits \(O(1+\log\log(eT))\) expected regret **without individual variance announcements**. The following argument uses the oblivious law assumption from Zhang’s §2. Let \(g=\mu_1-\mu_2\), \(\Delta=|g|>0\), ignoring the trivial tie.

Start with \(d=z=1\). At each stage let \(n=1/d\). Partition the next \(10nz\) rounds into five groups, each consisting of n strata for each arm, each stratum of length z. In each stratum draw one independent uniform position at which to sample its designated arm. Play the previous leader at all other positions. For \(z=1\) every position is designated. For each group subtract the two designated sample means. Let D be the median of the five signed differences.

* If \(|D|\ge d\), set the leader according to its sign, keep d and replace z by \(2z^2\).
* Otherwise halve d and reset \(z=1\). Stop at T even inside a stage.

Conditional on the start history, each completed group difference has mean g. Its variance is at most \(1/(zn^2)=d^2/z\), since each stratum contributes its average variance for its assigned arm, and their summed variance before averaging is at most Q. The designated samples are independent across strata. Chebyshev’s inequality and a union bound over ten triples give
\[
 \Pr(|D-g|\ge x\mid\text{stage start})\le10(d^2/(zx^2))^3.
\]

Write \(r=\Delta/d\). Exploration costs at most \(5r\) per stage, including a truncated one. Charge exploitation in a successor to the current stage. Only success with the wrong sign can cost regret. This requires error at least \(d+\Delta\), so the conditional expected charge is at most
\[
 20r z^2\cdot10[z(1+r)^2]^{-3}\le200r.
\]
For each d the number of stages is \(O(1+\log\log(eT))\), since the successive z values are \(2^{2^j-1}\). For \(r\ge4\), reaching d requires failure at \(2d\), whose error is at least \(\Delta-2d\ge\Delta/2\). Summing the conditional failure bounds over that preceding scale’s possible z values gives probability at most \(C r^{-6}\), since \(\sum_j z_j^{-3}<\infty\). The sum of \(r\min(1,C r^{-6})\) over the dyadic scales is uniformly finite. This proves the asserted upper bound, matching the example for \(A=2,Q=1\) and zero mean variation.
