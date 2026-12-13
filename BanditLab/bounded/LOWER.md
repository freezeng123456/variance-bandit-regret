# Repeated testing with bounded rewards and stationary means

Let \(K\ge2\), \(T\ge1\), and let reward vectors in \([0,1]^K\) be independent across time, with means \(\mu_i\) constant in time. Only the chosen coordinate is observed. Assume
\[
              \sum_{t=1}^T\max_i \operatorname{Var}(Y_{ti})\le Q.
\]
Set \(Q_*=\min(Q,T/4)\) because a bounded coordinate has variance at most \(1/4\). Use natural logarithms and \(\log_+(x)=\max(0,\log x)\). For \(Q_*>0\) put
\[
 d=\left[\log(1+\log_+(T/K))
          -\log(1+\log_+(K/Q_*))\right]_+,
\]
and set \(d=0\) at zero budget.

**Lower bound.** Every policy has worst-case expected cumulative gap at least an absolute constant times
\[
          \boxed{\min\{T,\ \sqrt{KQ_*}+K(1+d)\}}.
 \tag{1}
\]
The result holds even if the learner knows the full sequence of actual marginal variances in advance. In the constructions below the coordinates are independent and all arms at time t have the same variance. The reward laws change with t, while their means stay fixed.

For fixed K and fixed positive Q, the additional cost grows as \(K\log\log(T/K)\) at large T. The subtraction in d matters when Q shrinks. For example if \(Q_*/K=(T/K)^{-\beta}\) with fixed \(0<\beta<1\), then d tends to \(\log(1/\beta)\). The matching [tournament proof](TOURNAMENT.md) establishes the upper bound.

## A common variance profile

For \(T<K\) the usual uniform hidden-best-arm example with deterministic rewards costs \(\Omega(T)\). At \(Q_*=0\) the same example costs \(\Omega(\min(T,K))\). Assume henceforth \(T\ge K\) and \(Q_*>0\). Define
\[
 W=\min(Q_*,T/64),\qquad
 b=\tfrac12\min(Q_*/K,1/64),\qquad
 z_t=(1+t/K)^{-2},\qquad Z=\sum_{t=1}^Tz_t\le K,
\]
and prescribe each coordinate's variance to be
\[
                  w_t=(W-bZ)/T+b z_t .
 \tag{2}
\]
The integral comparison for a decreasing function gives \(Z\le K\). We have \(bZ\le W/2\), \(W\ge Q_*/16\), and
\[
 \sum_t w_t=W\le Q,\qquad
 \frac{W}{2T}\le w_t\le \frac{3}{128},\qquad
 w_t\ge b(1+t/K)^{-2}.
\]
In particular this spends the full allowed budget for \(Q\le T/64\). For a larger budget we may leave some unused.

**First visits.** Give every ordinary arm the law \(1/4\pm\sqrt{w_t}\) with equiprobable signs. Change one uniformly hidden arm to \(3/4\pm\sqrt{w_t}\). All values are in the required range. Couple with the all-ordinary experiment until the first visit to the hidden arm. Its probability of remaining unvisited by round t is at least \(1-t/K\). The first \(\min(T,\lfloor K/2\rfloor)\) rounds give \(\Omega(\min(T,K))\) regret. The same proof with \(w_t=0\) gives the deterministic cases above.

**Ordinary stochastic cost.** Use the support \(1/2-2\sqrt{w_t},1/2,1/2+2\sqrt{w_t}\). For \(|s|\le1/2\), the probabilities
\[
         P_s=\big((1-s)^2/8,\ (3-s^2)/4,\ (1+s)^2/8\big)
\]
give mean \(1/2+s\sqrt{w_t}\) and variance \(w_t\). Direct calculation gives
\[
 {\rm KL}(P_0,P_s)=-\tfrac14\log(1-s^2)
                   -\tfrac34\log(1-s^2/3)\le s^2 .
\]
Take \(\Delta=\sqrt{KW}/(8T)\). Use \(P_0\) on all arms under the null, and in alternative i change only arm i to \(P_{s_t}\) with \(s_t=\Delta/\sqrt{w_t}\le\sqrt{2K/T}/8\). Denote the transcript laws by \(\mathbb P_0,\mathbb P_i\), and let \(N_i\) count pulls of i. The adaptive chain rule gives
\[
 \frac1K\sum_i {\rm KL}(\mathbb P_0,\mathbb P_i)
 \le \frac{2T\Delta^2}{KW}\sum_i\mathbb E_0 N_i
 =\frac{2T^2\Delta^2}{KW}.
\]
By total variation, Pinsker and Jensen, \(K^{-1}\sum_i\mathbb E_i(N_i/T)\le 1/K+1/8\). Thus the expected regret in some alternative is \(\Omega(T\Delta)=\Omega(\sqrt{KQ_*})\).

## A rare observation shared by the low and high laws

Now take arm one to have law \(1/2\pm\sqrt{w_t}\) and each other arm the low law \(D_t=1/4\pm\sqrt{w_t}\), with equiprobable signs. This is the base experiment. Alternative i, for \(2\le i\le K\), changes only arm i. Let \(p_t\in(0,1)\) solve
\[
                     w_t=\frac{p_t}{4(1-p_t)^2}.
\]
The right side increases continuously from zero to infinity. Also \(p_t\le4w_t\le3/32\) and \(p_t\ge w_t\). With probability \(p_t\) use the entire low law \(D_t\). Otherwise return the single value
\[
                        \frac34+\frac{p_t}{2(1-p_t)} .
\]
This value is below one and outside the low support. The new mean is exactly \(3/4\). By total variance, the new variance is \(p_tw_t+p_t/[4(1-p_t)]=w_t\). Hence the full variance profile is identical across the base and every alternative. A pull of arm i in the base contributes exactly \(\log(1/p_t)\) to relative entropy against alternative i. At all other arms the contribution is zero.

Write R for the maximum expected cumulative regret over this family and \(r=R/K>0\). The first action cannot be optimal on all the models. Put
\[
 a=1+\log_+(K/Q_*),\qquad
 h_j=4^j a,\qquad
 m_j=\lceil e^{h_j}\rceil\quad(j\ge0),\qquad m_{-1}=0.
\]
Use disjoint blocks \(I_j=\{K m_{j-1}+1,\ldots,K m_j\}\) fitting inside the horizon. Let J be their number, so the completed blocks have \(0\le j<J\). Their lengths are \(K\ell_j\), with \(\ell_j=m_j-m_{j-1}\ge e^{h_j}/2\). From (2), for \(t\in I_j\),
\[
 \log(1/p_t)\le\log(1/w_t)
 \le \log128+\log_+(K/Q_*)+2\log(1+t/K)
 \le 12h_j.
 \tag{3}
\]

## The prefix information must be paid for

Let \(x_j=K^{-1}\mathbb E_0\sum_{t\in I_j}\mathbf 1\{A_t\ne1\}\), where \(A_t\) denotes the chosen arm. Under the base every such pull costs \(1/4\), so \(\sum_{j<J}x_j\le4r\). For a fixed i and j let \(E_{ij}\) be the event that no pull of arm i occurs in block j. Because each visited inferior arm takes at least one pull,
\[
 \frac1{K-1}\sum_{i=2}^K\mathbb P_0(E_{ij})\ge1-2x_j.
 \tag{4}
\]
Under alternative i each pull outside arm i costs at least \(1/4\), giving
\[
             \mathbb P_i(E_{ij})\le\frac{4r}{\ell_j}\le8r e^{-h_j}.
 \tag{5}
\]

The binary divergence between the two probabilities of \(E_{ij}\) is bounded by the relative entropy of the histories **before block j starts**. Given the prefix including the policy's private state, simulate until the block ends or the policy chooses i, stopping before any observation of i in this block. This uses only unchanged arms, so the same probability kernel produces the skip event in both models. Data processing proves the assertion. The chain rule and (3) now give
\[
 \frac1{K-1}\sum_{i=2}^K
   \operatorname{kl}(\mathbb P_0(E_{ij}),\mathbb P_i(E_{ij}))
 \le 24\sum_{\ell<j}h_\ell x_\ell.
 \tag{6}
\]
Here \(\operatorname{kl}\) denotes binary relative entropy. The bound counts actual previous inferior-arm visits under the base. Charging every past time would lose the desired scale.

From \(\operatorname{kl}(x,y)\ge x\log(1/y)-\log2\) and (5), each term on the left of (6) is at least
\[
 h_j\mathbb P_0(E_{ij})-\log_+(8r)-\log2.
\]
This remains valid when (5) exceeds one. Combining with (4) and dividing by \(h_j\),
\[
 1\le 2x_j+24\sum_{\ell<j}4^{\ell-j}x_\ell
                +\frac{\log_+(8r)+\log2}{h_j}.
 \tag{7}
\]
Sum (7) over all completed blocks. Each earlier \(x_\ell\) receives future weight at most \(\sum_{k\ge1}4^{-k}=1/3\) before the constant 24. Since \(\sum_{j\ge0}1/h_j\le4/3\),
\[
 J\le10\sum_{j<J}x_j+\tfrac43[\log_+(8r)+\log2]
   \le C(1+r).
\]
Thus the first-visit bound and this repeated-testing bound together give \(\Omega(K(1+J))\) when \(T\ge K\).

Finally \(m_J>T/K\) and \(m_J\le2e^{h_J}\), so \(1+\log(T/K)\le3\cdot4^J a\) and \(d\le\log3+J\log4\). Conversely when \(J\ge1\), \(m_{J-1}\le T/K\) gives \(d\ge(J-1)\log4\). This identifies the crossover to within universal constants. Combining the first-visit, ordinary stochastic and repeated-testing bounds proves (1). The construction never adapts the reward laws to the learner's trajectory.
