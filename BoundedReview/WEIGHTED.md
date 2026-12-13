# Unknown noise by weighting each observation twice

For \(K\ge2\), \(T\ge K\), independent exogenous time vectors in \([0,1]^K\), fixed coordinate means and \(Q=\sum_t\max_i\operatorname{Var}(\ell_{ti})\), the policy below has expected cumulative gap
\[
 O\big(\min\{T,\ K\log(eT/K)+\sqrt{KQ}\}\big)
\]
without knowing \(Q\) or \(T\). Losses are one minus rewards. Feedback is only the selected coordinate. The same argument permits conditional mean stationarity and expected conditional variance budgets.

The coordinator proposed adaptive optimistic FTRL with capped stability charges. The additional step here uses each charge's coefficient as the observation weight in the *next* prediction. This gives a deterministic square-loss comparison against any fixed center, including in adversarial sequences. The FTRL geometry and capped charge have close precedent in [Nguyen et al., §4, Eq. (13) and following display](https://arxiv.org/pdf/2502.08143#page=10). No priority claim is made.

## Policy and more general guarantee

Fix \(0<\alpha<1\) and use \(\alpha=1/2\) for the stated rate. Let
\[
 B=(K^{1-\alpha}-1)/\alpha,\qquad
 \beta_1=1/B,\qquad m_{1i}=1/2,\quad W_{1i}=0.
\]
At each t play from the unique interior minimizer \(p_t\) over the simplex of
\[
 \langle \textstyle\sum_{s<t}\widehat\ell_s+m_t,p\rangle+R_t(p),\quad
 R_t(p)=\frac{\beta_t}{\alpha}\Big(K^{1-\alpha}-\sum_i p_i^\alpha\Big)
              -2\sum_i\log(Kp_i).
\]
On pulling i put \(x=p_{ti}\), \(d=\ell_{ti}-m_{ti}\). With \(e_i\) the coordinate vector, set
\[
 \widehat\ell_t=m_t+e_i d/x,\quad
 w_t=\min\{\beta_t,x^{-\alpha}/(1-\alpha)\},\quad
 z_t=w_td^2,\quad
 \beta_{t+1}^2=\beta_t^2+z_t/B .
\]
Update only the played predictor and its weight,
\[
 W_{t+1,i}=W_{ti}+w_t,\qquad
 m_{t+1,i}=m_{ti}+\frac{w_t}{W_{t+1,i}}d .
\]

Let \(\mathcal F_{t-1}\) include all previous observations. Suppose the current loss vector is conditionally independent of the fresh arm draw given this history. For any deterministic center \(a\in[0,1]^K\), put
\(v_{ti}=\mathbb E[(\ell_{ti}-a_i)^2\mid\mathcal F_{t-1}]\).
Expected regret against any fixed arm is at most
\[
 K+2K\log(T/K)+(3+2\sqrt2)
 \left(1+K\log(eT/K)+
 \sqrt{\frac B{1-\alpha}\sum_{t=1}^T\mathbb E\|v_t\|_{1/\alpha}}\right).       \tag{1}
\]
This statement compares to the best arm in hindsight for deterministic oblivious losses. For random losses the benchmark is the best fixed arm in expectation. No stochastic independence between arms is assumed.

## Proof

**Stability.** Write \(L_t=\sum_{s\le t}\widehat\ell_s\), \(\Phi_t(L)=\min_p(\langle L,p\rangle+R_t(p))\), and let y minimize at \(L_t\) using \(R_t\). By optimality at \(L_{t-1}+m_t\),
\[
 \langle\widehat\ell_t,p_t\rangle
 \le\Phi_t(L_t)-\Phi_t(L_{t-1})+
 \langle\widehat\ell_t-m_t,p_t-y\rangle-D_{R_t}(y,p_t).
\]
Indeed the regularized objective at \(L_t\) evaluated at \(p_t\) exceeds its minimum by the displayed last two terms. The potential difference telescopes as an upper bound because \(R_{t+1}\ge R_t\) and \(\Phi_1(0)=0\).

Each coordinate's divergence is nonnegative. Keeping only i and writing \(r=y_i/x\), the stability term is at most
\[
 d(1-r)-2(r-1-\log r)-\beta_t x^\alpha
           \big(1+\alpha(r-1)-r^\alpha\big)/\alpha .
\]
Maximize over \(r>0\). Beyond 2 this expression is decreasing since \(|d|\le1\) and \(2(1-1/r)>1\). On \(0<r\le2\), the barrier divergence is at least \((r-1)^2/4\), and the Tsallis divergence is at least \(\beta_t x^\alpha(1-\alpha)(r-1)^2/8\) by the second derivatives. Maximizing against either quadratic gives an upper bound \(2z_t/\beta_t\).

Since \(z_t\le\beta_t\) and \(B\beta_t\ge1\), \(\beta_{t+1}/\beta_t\le\sqrt2\). Hence \(\sum z_t/\beta_t\le(1+\sqrt2)B\beta_{T+1}\). Use comparator \(u=(1-K/T)e_j+\mathbf 1/T\) in the final potential. Its barrier cost is at most \(2K\log(T/K)\), and its Tsallis cost at most \(B\beta_{T+1}\). Conditional unbiasedness and smoothing cost at most K give expected regret against arm j bounded by
\[
 K+2K\log(T/K)+(3+2\sqrt2)\mathbb E[B\beta_{T+1}].                    \tag{2}
\]

**Weighted predictor.** For any arm consider its played losses in chronological order \(l_j\), weights \(w_j\) and running total \(S_j=\sum_{h\le j}w_h\). Denote the weighted mean before visit j by \(\bar l_{j-1}\), using \(1/2\) initially. The minimum weighted sum of squares about a constant increases by
\(w_j(1-w_j/S_j)(l_j-\bar l_{j-1})^2\)
at visit j, as follows by completing the square. Consequently the cumulative weighted prediction loss exceeds the sum of squares against any center by at most \(\sum_j w_j^2/S_j\).

Let \(\beta=\beta_{T+1}\) and normalize these weights by \(\beta\), writing \(b_j=w_j/\beta\le1\) and \(U_j=S_j/\beta\). For n visits,
\[
 \sum_{j\le n}\frac{b_j^2}{U_j}
 \le \sum_{j\le n} b_j\min(1,1/U_j)
 \le \int_0^{U_n}\min(1,1/u)\,du
 \le f(n).
\]
Here \(f(n)=n\) through one and \(1+\log n\) thereafter. Concavity across arms gives \(\sum_i f(N_i)\le K\log(eT/K)\), including zero visits. The entire argument is deterministic, so random weights and random normalization present no problem.

Thus, with \(A=K\log(eT/K)\) and \(X=B\beta\),
\[
 X^2=1+B\sum_t z_t
 \le1+B\sum_t w_t(\ell_{t,I_t}-a_{I_t})^2+AX .
\]
Solve this quadratic *before* taking expectations. Conditional independence and Hölder give
\[
 \mathbb E_{t-1}[w_t(\ell_{t,I_t}-a_{I_t})^2]
 \le\frac{\sum_i p_{ti}^{1-\alpha}v_{ti}}{1-\alpha}
 \le\frac{\|v_t\|_{1/\alpha}}{1-\alpha}.
\]
Jensen now gives (1) from (2).

## Consequences and checks

* Set \(a_i=\mathbb E\ell_{ti}\) for constant conditional means. At \(\alpha=1/2\), \(\|v_t\|_2\le\sqrt K\max_i v_{ti}\) and \(B/(1-\alpha)=4(\sqrt K-1)\). This proves the target simultaneously for all noise budgets. The cases \(K=1\) or \(T<K\) have the elementary zero or horizon bounds.
* For deterministic sequences put \(Q_\infty(a)=\sum_t\|\ell_t-a\|_\infty^2\). The same policy with \(\alpha=1/2\) gives \(O(A+\sqrt{K\min_aQ_\infty(a)})\). In the stochastic case one must condition *before* taking the coordinate norm to obtain the sharper maximum of conditional variances.
* If at most s arms have positive conditional variance at each time, allow this set to change arbitrarily. With fixed conditional means and known s, take \(\alpha=1-1/(2+\log(K/s))\). Since \(\|v_t\|_{1/\alpha}\le s^\alpha\max_i v_{ti}\) and \((K/s)^{1-\alpha}\le e\), (1) gives \(O(A+\sqrt{s\log(eK/s)Q})\). It requires no sparsity of the arm means. This is an upper bound only.
* The proof also gives the all-arm total squared variation rate \(O(A+\sqrt{\log(eK)\sum_t\mathbb E\|v_t\|_1})\) by choosing \(s=1\) in the preceding formula for \(\alpha\), then using \(\|v_t\|_{1/\alpha}\le\|v_t\|_1\). These last two choices need not coincide with the policy tuned to the dense envelope.
* The weighted means and all regularizers are defined without \(T\). This does not imply a known-budget minimax algorithm, nor empirical superiority over MOSS.

## Scope of nearby results

[Nguyen et al., Theorem 7 and §4](https://arxiv.org/pdf/2502.08143#page=10) optimize a total squared Euclidean variation term to order \(\sqrt{Q_2\log K}\), using reservoir predictions, uniform mixing, and stability-penalty matching. Even ignoring the lower-order reservoir cost, \(\mathbb E Q_2\le KQ\) leaves an extra \(\sqrt{\log K}\). Their soft sparsity discussion in §3.2 concerns uncentered losses. [Ito, Theorem 3, Eq. (6)](https://proceedings.mlr.press/v134/ito21a/ito21a.pdf#page=4) has a played-arm square residual giving \(O(K\log(eT)+\sqrt{KQ\log(eT)})\) under the constant center.

[Zhang, Theorem 4.1, Eqs. (13)–(15)](https://arxiv.org/pdf/2610.26116#page=7) covers the exact fixed-mean, changing-law case with supplied budgets up to logarithms. [Zhang's path-length paper](https://arxiv.org/pdf/2608.15996#page=1) uses squared consecutive sup norms. That quantity can exceed the variance budget by order K. For independent Bernoulli\((1/K)\) coordinates the per-round maximum marginal variance is \(O(1/K)\), yet the chance that at least one coordinate changes between two times stays bounded below. [Zhang's first-order result](https://arxiv.org/pdf/2610.39457#page=1) controls cumulative best-arm loss, which can be of order T even for deterministic losses. None of those displayed bounds by itself implies (1). This is a targeted literature check only.
