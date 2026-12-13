# A pure log barrier for small expected variance

## Brief

Can a single log barrier replace the square-root regularizer in the small-budget argument? Under stationary conditional means and fresh actions, yes. Reuse the most recent observation made at a comparable or lower sampling probability. This prevents an overdue arm from carrying a large bias after a high-probability observation. Reuse is allowed across many probability levels, so one observation may influence several later plays. The decisive test bounds the expected number of those plays by tracking how fast a probability can rise before the next play. Symmetry among unplayed labels controls the first observations. The policy below needs no separate diagnostic schedule. Its proof concerns regret order and gives no performance comparison.

## Setting and rule

Let \(2\le K\le T\). Use losses in \([0,1]\), fixed conditional means \(\mu_i\), and a public-history law independent of the fresh choice on each round. Write \(v_t\) for the maximum conditional coordinate variance, and assume \(\mathbb E\sum_t v_t\le Q\). Write \(L=\log(eT/K)\), \(q=Q/K\). This is an alternative to the probability intervals of [expect_grow.md](BUCKET.md), using the same one-sided clipping principle.

Choose \(c>0,\ B>1\). For a vector \(a\), define
\[
 R(x)=-2c\sum_i\log(Kx_i),\qquad
 P(a)=\arg\min_{x\in\Delta_K}(\langle a,x\rangle+R(x)),\qquad
 P_i(a)=\frac{2c}{a_i+\lambda(a)} .
\]
The multiplier is the unique number making all denominators positive and probabilities sum to one. Initialize \(A_0=0\). At round \(t\),

1. Compute \(z_t=P(A_{t-1})\). For each label \(i\), use as \(m_{ti}\) the raw loss observed on the most recent play \(s<t\) of \(i\) with \(z_{si}\le Bz_{ti}\). If there is no such play, use zero.
2. Draw \(I_t\) from \(p_t=P(A_{t-1}+m_t)\). On playing \(j\), store the pair \((z_{tj},\ell_{tj})\) and put
\[
 d_t=\max(\ell_{tj}-m_{tj},-c),\quad
 \widehat\ell_t=m_t+e_jd_t/p_{tj},\qquad A_t=A_{t-1}+\widehat\ell_t .
\]
Older observations of \(j\) with probability \(z_{sj}\ge z_{tj}\) can be discarded, since every future query accepting them accepts this later observation. The remaining records are ordered by increasing \(z\). No probability cutoff is used by the rule.

Write \(C=1+1/(2c)\). The multiplier on adding \(m_t\) changes by an amount in \([-1,0]\), by summing probabilities. Hence \(1/p_{ti}\) and \(1/z_{ti}\) differ by at most \(1/(2c)\), so
\[
 C^{-1} z_{ti}\le p_{ti}\le C z_{ti}.
 \tag{1}
\]

## Bias charged to a fixed arm

Call a play populated if an earlier observation supplies its prediction. Conditional expectation gives
\[
 \mathbb E_{t-1}\widehat\ell_{ti}=\mu_i+b_{ti},\qquad
 b_{ti}=\mathbb E_{t-1}(m_{ti}-\ell_{ti}-c)_+\ge0 .
\]
For an empty prediction \(b_{ti}=0\), by nonnegativity of losses. For a populated prediction
\[
 b_{ti}\le[(m_{ti}-\mu_i)^2+v_t]/(4c)
\]
by \((x-c)_+\le x^2/(4c)\). Fix an arm \(i\). With \(H_t\) the event its prediction is populated,
\[
 \mathbb E\sum_t\mathbf1_{H_t}(m_{ti}-\mu_i)^2
 = \mathbb E\sum_{t:I_t=i}\mathbf1_{H_t}(m_{ti}-\mu_i)^2/p_{ti}
 \tag{2}
\]
by predictability.

Group the right side by source play \(s\) of \(i\). If \(t_1<t_2<\cdots\) are the plays using \(s\), then \(z_{ti}\ge z_{si}/B\) on that list, and \(z_{t_{h+1},i}<z_{t_h,i}/B\), since otherwise the newer \(t_h\) would be eligible. Thus pathwise
\[
 \sum_{t:\ {\rm play\ using}\ s}p_{si}/p_{ti}
 \le C^2 \frac{B}{1-1/B}.
\]
Insert this in (2), then remove all restrictions on source plays except \(I_s=i\). Conditioning at \(s\) yields
\[
 \mathbb E\sum_t b_{ti}\le
 \frac{Q}{4c}\left(1+C^2\frac{B}{1-1/B}\right).
 \tag{3}
\]
The identity (2) includes exposure on histories where the arm is never played again.

## Stability and empty predictions

For \(\Phi(a)=\min_x\{\langle a,x\rangle+R(x)\}\) and \(y=P(A_t)\), optimality at \(A_{t-1}+m_t\) gives
\[
 \langle p_t,\widehat\ell_t\rangle-\Phi(A_t)+\Phi(A_{t-1})
 \le\langle p_t-y,\widehat\ell_t-m_t\rangle-D_R(y,p_t).
\]
Indeed, the old objective at \(p_t\) is at least its minimum. Retain only the played coordinate's divergence. With \(r=y_j/p_{tj}\), the bound is
\[
 d_t(1-r)-2c(r-1-\log r)\le d_t-2c\log(1+d_t/(2c))
 \le d_t^2/(2c)
 \tag{4}
\]
since \(d_t\ge-c\). At an empty prediction \(0\le d_t\le1\), so the middle expression is also at most one.

On an arm's sequence of empty plays each \(z_{ti}\) decreases by a factor greater than \(B\) from the preceding empty play. Count first the empty plays with \(z_{ti}\ge1/(CT)\). At a label's first visit, if \(r\) labels have never been visited, all \(r\) have \(A_{t-1,i}=0\) and hence equal \(z\), at most \(1/r\). The count on that label is at most \(1+\log(CT/r)/\log B\). Since \(\sum_{r=1}^K\log(K/r)\le K\), summing gives at most \(K[1+(\log C+L)/\log B]\). The expected number of plays below the cutoff over all arms and rounds is at most \(K\) by (1). Empty plays thus cost at most
\[
 K[2+(\log C+L)/\log B].
 \tag{5}
\]

## One observation's repeated influence

Fix a play \(s\) of arm \(i\) and condition on the history through its outcome. Let \(U\) be its next play. Use zero influence if there is no next play through \(T\). If \(M_s\) is the number of later plays using \(s\), then
\[
 M_s\le 2+
 \mathbf1_{\{U\le T\}}\frac{\log_+(z_{Ui}/z_{si})}{\log B}.
 \tag{6}
\]
Indeed, the first use is at \(U\) or has \(z<z_{Ui}/B\), later uses decrease geometrically, and the smallest eligible value is \(z_{si}/B\). Here \(\log_+ x=\max(0,\log x)\).

We bound the upward change before the next play. On any round abbreviate \(p=p_t,\ z=z_t,\ z'=z_{t+1}=P(A_t),\ j=I_t\). From \(p\) to \(z'\) only objective coordinate \(j\) changes. If \(d_t\le0\), the multiplier increases, \(z'_j\le2p_j\) by \(d_t\ge-c\), and all other probabilities decrease weakly. If \(d_t>0\), the played probability decreases and the others increase. In either case \(z_{s+1,i}/z_{si}\le2C\) on the original play of \(i\).

Write \(\Delta=[\lambda(A_{t-1}+m_t)-\lambda(A_t)]_+\). For \(d_t>0\), along the positive coordinate increment at \(j\), differentiating the normalization shows that the magnitude of the multiplier derivative is
\[
 \frac{x_j^2}{\sum_k x_k^2}
\]
at the current minimizer \(x\). This ratio decreases along the increment because \(x_j\) decreases and every other coordinate increases. Hence
\[
 \Delta\le\frac{p_j}{\sum_k p_k^2}\le1/p_j,\qquad
 \mathbb E_{t-1}\Delta\le1.
 \tag{7}
\]
These also hold for \(d_t\le0\). For \(i\ne j\), \(z'_i/p_i\le 2+1/c\). Indeed, on an increase \(z'_i\le p_i+p_j\). When \(p_i\ge c p_j\) this suffices, and when \(p_i<c p_j\), \(p_i\Delta< c\) gives \(z'_i/p_i=1/(1-p_i\Delta/(2c))\le2\).

By \(\log u\le u-1\) and the multiplier bounds,
\[
 \log_+(p_i/z_i)\le p_i/(2c),\qquad
 \log_+(z'_i/p_i)\le z'_i\Delta/(2c)\quad(i\ne j).
\]
Consequently
\[
 \mathbb E_{t-1}[\mathbf1_{\{I_t\ne i\}}\log_+(z_{t+1,i}/z_{ti})]
 \le p_{ti}\frac{3+1/c}{2c}.
 \tag{8}
\]
Given the history through \(s\), the expected sum of \(p_{ti}\) from \(s+1\) to \(U\wedge T\) inclusive equals the probability of another play through \(T\), at most one. The inclusion event \(U\ge t\) is predictable. Sum (8) on those rounds and add the initial jump bound. By (6),
\[
 \mathbb E[M_s\mid\mathcal H_s]\le
 H:=2+\frac{\log(2C)+(3+1/c)/(2c)}{\log B}.
 \tag{9}
\]
No conditioning on a future play or variance realization was made.

On a populated play using \(s\), \(d_t^2\le2[(\ell_{ti}-\mu_i)^2+(\ell_{si}-\mu_i)^2]\). The expected sum of noise squares at the actual plays is at most \(Q\). The source charges have expected sum at most \(HQ\) by (9), conditioning after each observation. Thus (4) on populated visits costs at most \((1+H)Q/c\).

## Result

Use \(u=(1-K/T)e_{i_*}+\mathbf1/T\) for a fixed best label. Telescope (4), using \(\Phi(0)=0,\ \Phi(A_T)\le\langle u,A_T\rangle+R(u)\), \(R(u)\le2cK\log(T/K)\). Smoothing costs at most \(K\), and only \(u\) pays the nonnegative bias in (3). The expected cumulative mean gap is at most
\[
 K\left[3+\frac{\log C+L}{\log B}+2c\log(T/K)\right]
 +\frac Qc\left[1+H+\frac14\left(1+C^2\frac{B}{1-1/B}\right)\right].
 \tag{10}
\]
For \(0<q<L\), let \(D=\log(e+L/q)\), \(c=1/D,\ B=e^{D/2}\). Then \(C,H=O(D)\), and (10) is \(O(K(1+L/D)+Q D^3e^{D/2})=O(K(1+L/D))\), since \(D^4 e^{D/2}/(e^D-e)\) is bounded for \(D\ge\log(e+1)\). For \(q\ge L\), the [weighted policy](WEIGHTED.md) gives \(O(KL+\sqrt{KQ})\). For zero budget, sample every arm once and commit. Along with the trivial horizon bound and [expect_lower.md](BUCKET_LOWER.md), these establish the proposed order. The pure barrier is used in the small-budget branch only.
