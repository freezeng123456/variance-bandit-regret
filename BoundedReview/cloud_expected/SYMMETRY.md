# Symmetric conditional noise removes the extra width cost

## Working brief

Does a narrow interval of possible means still force the extra testing term \(G\) if each observation is conditionally symmetric? For finite arms, no. The usual testing cost and ordinary noise give the minimax order, even for real observations and an unknown common location. The critical step is to clip around a conservative estimate of the smallest mean, with a radius increasing in the arm's sampling probability. Symmetry makes the bias favorable to the comparator. A short initial sample bounds the total cost of errors in the common location. Symmetric three-point alternatives preserve the testing lower bound, and smooth translations give the noise lower bound. The remaining transfer question is whether the same reduction works for a structured policy run on data-dependent subsets of a cloud. Its observations would need to retain symmetry about fixed means after all transformations.

## Claim

Use the model of [WIDTH](WIDTH.md), additionally requiring each potential loss to be symmetric about its fixed conditional mean given the pre-action history. A fresh action draw is conditionally independent of the potential vector. Let \(2\le K\le T\) and let \(b>0\) be a supplied bound on the diameter of the means. Their location is unknown. Write
\[
 v_t=\max_i {\mathbb E}_{t-1}(Y_{ti}-\mu_i)^2,\quad
 \mathbb E\sum_{t=1}^T v_t\le Q,\quad L=\log(eT/K),\quad q=Q/(K b^2).
\]
For real observations with finite conditional variances the expected minimax regret has order
\[
 \boxed{\min\left\{Tb,\; Kb\left(1+\frac{L}{\log(e+L/q)}\right)+\sqrt{KQ}\right\}.}       \tag{1}
\]
Take the fraction to be zero at \(Q=0\). This also holds on \([0,1]\) for \(0<b\le1,\ 0\le Q\le T/4\). The upper bound needs the cap only under the policy used. The lower bounds obey it under every policy, in expectation. No leading constant is claimed.

For \(q\gtrsim L\) the second entry is of order \(KbL+\sqrt{KQ}\). At \(Q=K\), \(b\log(T/K)\to0\), with \(Tb/K\) growing polynomially in \(T\), (1) is of order \(K\). The unrestricted lower bound \(G\) is then of order \(K\sqrt{\log T}\). Symmetry changes the rate.

## Upper bound

The case \(Q=0\) uses one observation per arm. For \(0<q<L\) use the moving-center algorithm of [WIDTH](WIDTH.md) at \(a=b\). Only its elementary projection bound and second moments enter that branch, so it allows real observations. In particular for \(J_0=\log(e+L/q)\), interval ratio \(\exp(J_0/2)\), and barrier parameter \(b/J_0\), its cost is
\[
 O(Kb(1+L/J_0)+Q/b+e^{J_0/2}J_0Q/b)
 = O(Kb(1+L/J_0)).
\]

Suppose \(q\ge L\). Use
\[
 m=\lceil \sqrt{KQ}/b\rceil,\quad \beta=8\sqrt Q,\quad c=10b .
\]
Play arbitrarily for the first \(m\) slots, ending at \(T\) if necessary. This costs at most \(\sqrt{KQ}+b\). For each later round form
\[
 C_t=\frac{1}{t-1}\sum_{s<t}Y_{sI_s}-2b,\qquad
 D_t=\frac{1}{t-1}\sum_{s<t}(Y_{sI_s}-\mu_{I_s}).
\]
Only \(C_t\) is needed by the policy. Played noise is a martingale difference by fixed conditional means and independence of the fresh action. Consequently
\[
 \mathbb E\sum_{t>m}D_t^2\le Q\sum_{u=m}^\infty u^{-2}\le 2Q/m.       \tag{2}
\]
For every arm, \(\mu_i-C_t\in[b-D_t,3b-D_t]\).

### Algorithm

Restart the [probability-bucket policy](../BUCKET.md) after the first \(m\) plays, with regularizer
\[
 R(x)=2\beta(\sqrt K-\textstyle\sum_i\sqrt{x_i})-2c\sum_i\log(Kx_i)
\]
on the simplex restricted to \(x_i\ge1/T\). Denote the minimizer of \(R(x)+\langle x,A\rangle\) by \(P(A)\) and initialize \(A=0\). Before play, sort each \(z_i=P(A)_i\) into the ratio-\(e\) intervals \([e^j/K,e^{j+1}/K)\) indexed by integers \(j\), intersected with \([1/T,1]\). Maintain separate raw readings by label and interval.

* Let \(h_i\) be the last raw observation from that arm and interval projected on \([C_t,C_t+3b]\). Use \(C_t\) if empty. Set \(p=P(A+h)\).
* Draw \(I\sim p\). Define
  \[
  r_i=6b+\frac{\beta\sqrt{p_i}}8,\qquad
  X_i=\operatorname{proj}_{[C_t-r_i,C_t+r_i]}Y_{ti}.
  \]
  Only \(X_I\) is needed. Add \(h+e_I(X_I-h_I)/p_I\) to \(A\), and store \(Y_{tI}\) in its current interval.

The span of \(h\) is at most \(3b\). The same clamped multiplier argument as in WIDTH gives \(e^{-1}z_i\le p_i\le e z_i\), since \(xR_i''(x)\ge\beta/2\ge4b\). No current observation enters either probability.

### Bias

Write \(B_{ti}={\mathbb E}_{t-1}X_i-\mu_i\), also the bias of the estimated loss, and let \(u\) be any fixed simplex comparator. We must upper bound \(\mathbb E\sum_{t>m}\langle u-p,B_t\rangle\).

On \(|D_t|\le b\), put \(\delta_i=\mu_i-C_t\in[0,4b]\). For \(\psi_r(x)=\max(-r,\min(r,x))\), the paired average
\[
 g(a)=\tfrac12[\psi_{r_i}(\delta_i+a)+\psi_{r_i}(\delta_i-a)]
\]
lies in \([0,\delta_i]\) by oddness, monotonicity and the unit Lipschitz bound. It equals \(\delta_i\) for \(0\le a\le r_i-\delta_i\). Symmetry lets us average \(g(|Y_{ti}-\mu_i|)\) conditionally, hence
\[
 0\le -B_{ti}\le4b\,\frac{v_t}{(2b+\sqrt{Qp_i})^2}.
\]
Only the played probabilities pay. In particular \(\langle u-p,B_t\rangle\le 4b K v_t/Q\). On \(|D_t|>b\), the paired average lies between zero and \(\delta_i\) for either sign of \(\delta_i\). Thus \(|B_{ti}|\le3b+|D_t|\le4D_t^2/b\) and the comparator difference costs at most \(8D_t^2/b\). By (2), total expected bias is \(O(Kb+Q/(bm))\).

### Stability

The standard optimistic potential calculation in BUCKET, still valid on the restricted simplex, bounds the excess over the potential increment by the supremum over \(w>0\) of
\[
 d(1-w)-2c(w-1-\log w)-\beta\sqrt{p_I}(1-\sqrt w)^2,\qquad d=X_I-h_I .
\]
Since \(d\ge-9b-\beta\sqrt{p_I}/8\), the derivative is nonpositive for \(w\ge2\). For \(0<w\le2\), the two divergences before multiplication are bounded below by \((1-w)^2/8\) and \((1-w)^2/6\), respectively. Maximizing the quadratic gives at most \(2d^2/(b+\beta\sqrt{p_I})\).

Put \(\epsilon_t=Y_{tI_t}-\mu_{I_t}\). The mean's distance to either projection interval is at most \(|D_t|\). By nonexpansiveness, if the reading stored for this play came from round \(s\), then
\[
 |d|\le|\epsilon_t|+|\epsilon_s|+2|D_t|.
\]
On a first visit replace \(|\epsilon_s|\) by \(3b\). Charge the \(D_t^2\) terms using the denominator \(b\) and (2). Charge noise terms using \(\beta\sqrt{p_{tI_t}}\). Each source has at most one next visit, with \(p_{sI_s}/p_{tI_t}\le e^3\) pathwise. Thus the total expected noise charge is bounded by a universal multiple of
\[
 \frac1\beta\mathbb E\sum_{t>m}\frac{\epsilon_t^2}{\sqrt{p_{tI_t}}}
 \le\frac{\sqrt K\,Q}{\beta}.
\]
The remaining first-visit charges are \(O(b)\) each in low intervals \(j<0\), of which there are at most \(K\lceil\log(T/K)\rceil\) arm-interval pairs. In each high interval \(j\ge0\), the charge per arm is \(O(b^2\sqrt K e^{-j/2}/\beta)\), summing to \(O(Kb)\) since \(\beta\ge8b\sqrt K\).

Use \(u=(1-K/T)e_*+\mathbf1/T\) for a best arm. The comparator costs \(Kb\) in smoothing and at most \(2\beta\sqrt K+2cK\log(T/K)\) in potential. Combining the estimates gives \(O(Kb L+\sqrt{KQ})\), using \(Q/(bm)\le\sqrt{Q/K}\). The deterministic cap \(Tb\) always holds.

## Matching lower bounds

Use rewards and maximize, which is equivalent by reflection. Give every arm baseline \(1/2\) and describe increments. Set \(A=b/4\). For the bounded case all constructions stay inside \([0,1]\).

**Search.** A uniformly hidden deterministic increment \(A\) costs at least \(A(K-1)/2\) on average by counting first visits on the all-zero reference path.

**Noise.** Suppose \(Q>0\). Put \(s=\sqrt{Q/T}\) for real observations and \(s=\min(1/8,\sqrt{Q/T})\) for bounded observations. In the latter case \(s\ge\sqrt{Q/T}/4\) by the stated cap. On every arm draw independent increments from the symmetric density
\[
 f_s(x)=s^{-1}\cos^2(\pi x/(2s))\mathbf1_{\{|x|\le s\}}.
\]
In alternative \(i\) translate just that arm by \(\Delta=\min\{A,s\sqrt{K/T}/64\}\). Variances are unchanged and at most \(s^2\). Write \(N_i\) for the number of pulls. Couple the first \(a=\lceil8T/K\rceil\) samples of arm \(i\) in the null and alternative, sharing the other arms and the policy seed. The probability these sample lists differ under maximal coupling is bounded by
\[
 \operatorname{TV}\big(f_s^{\otimes a}, f_s(\cdot-\Delta)^{\otimes a}\big)
 \le \sqrt a\,\|\sqrt{f_s}-\sqrt{f_s(\cdot-\Delta)}\|_2
 \le \sqrt a\,\frac{\pi\Delta}{2s}<1/8 .
\]
The first bound uses tensorization of affinity and the second uses the square root's weak derivative in \(L^2\). No boundary likelihood ratio is needed. The two transcripts coincide unless the lists differ or \(N_i>a\) under the null. Averaging the latter probability over \(i\) gives at most \(T/(Ka)\le1/8\). Thus the average alternative expected fraction of optimal pulls is at most \(1/K+1/4\le3/4\). This yields \(\Omega(\min\{Tb,\sqrt{KQ}\})\).

**Testing.** The checkpoint argument of [LOWER](LOWER.md) needs a changed matching kernel. The details below give the constants. In the deterministic reference, arm 1 has increment \(A/2\), all others zero. For \(i>1\) and any \(x\in[0,X]\), \(X=\log(T/K)\), give arm \(i\) mean increment \(A\). Through checkpoint \(t=\lfloor K e^x\rfloor\) use
\[
 w_u=\frac1{2\sqrt{(u\vee K)K e^x}},\qquad
 p_u=\min\{1/2,Qw_u/(2A^2 P_{u-1})\}.
\]
Here \(P_0=1\). While public observations agree with the reference, give arm \(i\) increments \(0,A,2A\) with probabilities \(p_u,1-2p_u,p_u\), respectively. Update \(P_u=P_{u-1}p_u^{\mathbf1\{I_u=i\}}\) on continued agreement. Off agreement or after the checkpoint, give the deterministic alternative mean. Other arms remain deterministic. These laws are symmetric at every history. Symmetry puts a cap of \(1/2\) on a displaced imitating atom since its reflected atom has the same mass.

For any policy, the likelihood of continued agreement through \(u\) relative to the reference is \(P_u\), seen by fixing its seed. On the agreeing prefix the variance \(2A^2p_u\) is at most \(Q w_u/P_{u-1}\). Multiplying by the prefix likelihood and using \(\sum_{u\le t}w_u\le1\) proves the expected cap for every policy. The sum bound follows from integrating \(u^{-1/2}\) past \(K\).

Let \(R\) be worst expected regret, \(\rho=R/(KA)\ge1/4\) by search, \(a=\log(16\rho)\), and \(q_A=Q/(KA^2)\). The reference charges \(A/2\) per pull of \(i\), and the alternative charges at least \(A/2\) outside it. Consequently
\[
 t\mathbb E_0 P_t\le\mathbb E_0[P_t(t-N_i(t))]+\mathbb E_0N_i(t)\le4R/A.
\]
Thus \(1/P_t\ge e^{x-a}\) with reference probability at least \(1/2\) for each \(x\).

On a fixed reference path, let \(u_j\) be the successive visits to \(i\) and \(x_j=\log((u_j\vee K)/K)\). The reciprocal likelihood after visit \(j\) through the checkpoint satisfies
\[
 W_0=1,\qquad W_j=\max\{2W_{j-1},(4/q_A)e^{(x_j+x)/2}\}.
\]
For \(x\ge a\), define endpoints independent of \(x\) by
\[
 Y_0=e^{a/2},\qquad Y_j=\max\{2Y_{j-1},(4e^a/q_A)e^{x_j/2}\},\qquad h_j=2\log Y_j.
\]
Induction gives \(e^{a-x/2}W_j\le Y_j\) through the checkpoint. Hence \(1/P_t\ge e^{x-a}\) requires \(x\in[x_j,h_j]\) at the last visit, apart from the endpoint \(x=a\) with no visit. The starts and endpoints are nondecreasing. Starting with \([0,a]\), each new interval adds length at most
\[
 [h_j-\max\{x_j,h_{j-1}\}]_+\le 2\log\max\{2,64\rho/q_A\}=k.
\]
Integrating coverage on \([a,X]\) gives \(k\,\mathbb E_0 N_i(T)\ge (X-a)_+/2\). Summing over \(i>1\) and charging the reference regret yields
\[
 (X-a)_+\le 8\rho k .
\]
When \(\rho\ge L\) the desired testing term is already paid. Otherwise \(a\le\log(16L)\), so for sufficiently large \(L\) the left side is at least \(L/2\), and \(k=O(\log(e+L/q_A))\). Bounded \(L\) is covered by search. Since \(q_A=16q\), this proves the testing contribution in (1).

All three lower bounds transfer to a fixed packing in the linked cloud construction, choosing \(A\) within its allowed bump amplitude and multiplying each latent increment by its nonnegative bump. A visit to a positive bump reveals its latent increment, and the peak has the largest variance. This gives a lower bound on the cloud. The matched upper bound here concerns finite labels of known mean diameter. It does not establish a complete structured-cloud upper bound.
