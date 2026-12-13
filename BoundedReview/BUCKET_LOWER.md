# Expected variance, arbitrary numbers of arms

## Brief

How large a regret can fixed means and adaptive noise force under a bound on expected total variance? Assume \(2\le K\le T\), rewards in \([0,1]\), and a predictable law independent of the current fresh action. The proposed lower order holds uniformly. The decisive construction makes its noise proportional to the inverse likelihood of matching the reference so far. A power weight on the time to the checkpoint makes each pull cover only \(O(\log(e+L/q))\) units of log time. Clipping the clock at \(K\) removes every extraneous \(\log K\). The main unresolved issue is the reverse inequality against adaptive laws that spend only when particular arms are overdue. A useful test is to bound the loss on those histories using unconditional expected spending, without conditioning on the final variance.

## Lower bound

Let \(B\) be any policy's worst expected cumulative gap. Before the fresh action at \(u\) a public-history kernel has fixed conditional means and maximum conditional coordinate variance \(V_u\). Require \(\mathbb E\sum_{u=1}^T V_u\le Q\), where \(0\le Q\le T/4\). Every kernel below satisfies the cap against **every** policy. Put
\[
 X=\log(T/K),\quad L=1+X,\quad q=Q/K,\qquad D=\log(e+L/q)
\]
with \(D=\infty\) at \(Q=0\). Then
\[
 B\ \ge\ \frac{K(1+L/D)+\sqrt{KQ}}{276}.
 \tag{1}
\]
The expression in the numerator is at most \(5T/2\) since \(1+\log(T/K)\le T/K\). Thus inserting a minimum with \(T\) changes order by at most a constant. This is one side of the proposed minimax comparison.

### Checkpoint construction

Suppose \(Q>0\). Choose \(0<\delta\le1/4,\ 0<\epsilon<1\). Under reference law 0 give deterministic rewards \((g,0,\ldots,0)\), where \(g=1-2\delta\). For each \(i>1\) and each \(x\in[0,X]\) separately, let \(\tau=K e^x,\ t=\lfloor\tau\rfloor\). Raise the mean of arm \(i\) to \(b=1-\delta\). For \(1\le u\le t\), define
\[
 w_u=\frac{1}{u\vee K}\left(\frac{u\vee K}{\tau}\right)^\epsilon.
\]
The first \(K\) terms total \((K/\tau)^\epsilon\). The rest sum to at most \(\int_K^\tau s^{\epsilon-1}\tau^{-\epsilon}\,ds\), so \(\sum w_u\le1/\epsilon\).

Let \(E_s\) denote agreement of observations through \(s\) with the deterministic reference for the realized actions. Start \(P_0=1\). On \(E_{u-1}\), at \(u\le t\), give arm \(i\) reward zero with probability
\[
 p_u=\min\{\delta,Q\epsilon w_u/P_{u-1}\},
\]
and reward \(b/(1-p_u)\) otherwise, independently of the fresh action. On a matching round set \(P_u=P_{u-1}p_u^{\mathbf 1\{A_u=i\}}\). After an observed mismatch or the checkpoint give the deterministic alternative means. Only public history is used. All rewards lie in \([0,1]\), and the changed arm's conditional mean is always \(b\).

For \(s\le t\), running the same policy on the reference and multiplying observation probabilities along each reference path gives
\[
 \mathbb E_{i,x}[\mathbf 1_{E_s} f]=\mathbb E_0[P_s f]
 \tag{2}
\]
for any bounded function of the history through \(s\). One can condition on the policy's entire independent seed first, which allows arbitrary private memory. On a matching prefix \(V_u=b^2 p_u/(1-p_u)\le p_u\), and it vanishes off that prefix or past \(t\). By (2), \(\mathbb E_{i,x} V_u\le Q\epsilon w_u\). This proves feasibility without bounding the realized sum.

Let \(N_i(t)\) be the pull count. All other arms lose at least \(\delta\) under the alternative, while \(i\) loses \(g\) on the reference. Hence
\[
 t\mathbb E_0 P_t
 \le \mathbb E_0[P_t(t-N_i(t))]+\mathbb E_0 N_i(t)
 \le B(\delta^{-1}+g^{-1}).
\]
For \(a>0\), call \(x\) successful on a reference path if \(S_t=-\log P_t\ge x-a\). As \(t\ge Ke^x/2\), the probability of failure at each \(x\) is at most
\[
 \gamma=2(B/K)(\delta^{-1}+g^{-1})e^{-a}.
 \tag{3}
\]

### Cost of covering log time

Fix one reference path. If the pull times of \(i\) are \(u_j\), write \(x_j=\log((u_j\vee K)/K)\) and \(x_0=0\). For a given \(x\), the negative log likelihood immediately after pull \(j\le N_i(t)\) obeys
\[
 S^{(j)}=\max\{S^{(j-1)}+\log(1/\delta),\
  (1-\epsilon)x_j+\epsilon x+\log(1/(q\epsilon))\},
 \qquad S^{(0)}=0 .
\]
Use endpoints independent of \(x\):
\[
 H_0=\frac a{1-\epsilon},\qquad
 H_j=\max\left\{H_{j-1}+\frac{\log(1/\delta)}{1-\epsilon},\
 x_j+\frac{a+\log(1/(q\epsilon))}{1-\epsilon}\right\}.
\]
Induction gives \(S^{(j)}\le\epsilon x+(1-\epsilon)H_j-a\). Thus success implies \(x\in[x_j,H_j]\) for \(j=N_i(t)\), using a possibly empty interval if the endpoint lies below its start. The intervals begin in increasing order. The portion up to \(H_{j-1}\), whenever present, was covered by the preceding interval. Every pull therefore adds at most
\[
 k=\frac{\max\{\log(1/\delta),a+\log(1/(q\epsilon))\}}{1-\epsilon}
\]
to the covered length, even when many pulls occur in the first \(K\) rounds. Integrating (3) over \(x\), using the same reference paths for all alternatives, proves
\[
 B\ge g\sum_{i>1}\mathbb E_0 N_i(T)
 \ge g(K-1)\frac{(1-\gamma)X-H_0}{k}.
 \tag{4}
\]

### Constants, edges and crossover

* A uniform hidden arm pays one while all others pay zero. Even given this structure, a deterministic search along the all-zero path visits at most \(s\) distinct labels by time \(s\); averaging over the hidden label and policy seed gives \(B\ge\sum_{s=1}^K(1-s/K)=(K-1)/2\ge K/4\).
* For the middle term assume \(B\le KL\), else the claim is immediate. At \(X\ge64\) use \(\delta=1/4,\epsilon=1/2,\ a=\log(24L)\). Then \(\gamma\le 1/2,\ H_0\le X/4\) and \(k=2\max\{\log4,\log(48L/q)\}\le10D\). Equation (4) gives \(B\ge KX/(160D)\ge KL/(260D)\). For \(X<64\), \(L<65\) and the hidden-arm bound suffices. The middle term is zero at \(Q=0\).
* For \(Q>0\), let rewards be \(2\sqrt{Q/T}\) times independent Bernoulli variables, all with success probability \(1/2\) in a new null law. Under alternative \(i\), raise its probability by \(\eta=\sqrt{K/T}/8\). Every variance is at most \(Q/T\). The null-to-\(i\) path divergence is \(-\tfrac12\log(1-4\eta^2)\mathbb E_{\rm null}N_i(T)\le3\eta^2\mathbb E_{\rm null}N_i(T)\), by the chain rule. Pinsker and Jensen bound the average total variation by \(\sqrt{3\eta^2 T/(2K)}\le1/6\). Thus the average alternative fraction of optimal pulls is at most \(1/K+1/6\le2/3\), giving \(B\ge\sqrt{KQ}/12\).

Adding the three rearranged bounds proves (1). For \(0<q\le L\), \(D\asymp1+\log(L/q)\), and \(L/D\) dominates \(\sqrt q\) up to constants since \((1+\log y)/\sqrt y\) is bounded for \(y=L/q\ge1\). If \(q\le L e^{-L}\), the search term suffices in order. If \(L\le q\le L^2\), then \(L/D\asymp L\) and \(\sqrt q\le L\). For \(q\ge L^2\), \(\sqrt q\) dominates. All ranges are intersected with \(q\le T/(4K)\).

### Leading coefficient in the intermediate range

If \(D\to\infty\) and \(L/D\to\infty\), uniformly in \(K\),
\[
 B\ge (1-o(1))(K-1)L/D .
\]
Indeed assume \(B\le(K-1)L/D\), take \(\delta=\epsilon=1/D\), and \(a=\log(4LD)\). Then \(\gamma\le 1/D,\ H_0=O(\log L)=o(L)\), and \(k=D+O(\log D)\). Substitute in (4). This includes fixed positive \(Q\) and fixed \(K\), but also growing \(K\) and subexponentially small per-arm budgets on the log-time scale. It is a lower coefficient only.
