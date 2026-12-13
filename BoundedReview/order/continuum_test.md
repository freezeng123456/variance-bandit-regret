# Adapting to all finite orders at once

I used only [the finite-list analysis](FRONTIER.md) and [the paired-policy theorem](../reconstruction/THEOREM.md). Use their public-history model, fixed \(K\ge2,Q>0\) and natural logs. Write \(H=\log T, B=\log H\). Parametrize orders by \(\lambda=1-1/r\), and set
\[
 W_\lambda=\max\{B,H e^{-B\lambda}\},\qquad U_\lambda=e^{W_\lambda}\quad(0\le\lambda<1).
\]
The policy knows the family but has no order input. Require \(R_r\le U_\lambda\) simultaneously at each sufficiently large horizon.

## Answer

Put
\[
 C=\int_0^1\left(\frac1{\log(1+x)}-\frac1x\right)dx,\qquad
 M=B\left(\log\frac{B}{\log B+1}+C\right).
\]
Then
\[
 \boxed{\inf_{\pi\ \text{feasible}} R_\infty
        =(K-1)M+O_{K,Q}(M^{3/4}).}
\]
In particular the leading equivalent is \((K-1)B\log B\), and the first correction is \(-(K-1)B\log\log B\). As in the references, the lower bound only needs alternatives legal against all policies. The upper bound allows the promise to hold just under play. A bounded list of finite orders, even moving with T, yields only \(\Theta_{K,Q,d}(B)\). Thus no fixed list gives this price.

The continuum can be handled directly. A polynomial grid of constraints suffices for the lower bound, with one union bound. The common policy needs a scalar minimum and never has to estimate a moment. There is no charge per change of active order.

## A clock for both bounds

Let y be a positive exponent and set
\[
 u=\log(BH/y),\qquad x=(u+1)/B,\qquad f(u)=\log(1+x).
\]
As y goes from \(B^3\) to H, u goes from \(u_1=B-2\log B\) down to \(u_0=\log B\). The unclipped minimum of \(\lambda y+H e^{-B\lambda}\) occurs at \(\lambda=u/B\), with value \(xy\). The corresponding one-step decrease of u is f. The time integral satisfies
\[
 \int_{u_0}^{u_1}\frac{du}{f(u)}
 = B\int_{(\log B+1)/B}^{1-(2\log B-1)/B}\frac{dx}{\log(1+x)}
 =M+O(\log B).
\]
Indeed the integrand minus \(1/x\) extends continuously to zero with value \(1/2\). We retain the exact discrete logarithm in f because replacing it by x across this whole range costs order B.

## Lower bound

Use the deterministic reference and single-alternative construction in the paired-policy theorem, with \(\delta=1/B\) and \(c=\min(1/2,Q/3)\). For a fixed challenger consider only the grid \(\lambda_i=i/D, 0\le i<D, D=\lceil B^2\rceil\). Each alternative has conditional mean \(1-\delta\) on the challenger. It pays zero before revelation with probability \(\min\{\delta,c/(HtS^{1-\lambda_i})\}\) given survival probability S along the public path. Every such kernel is legal against every policy by the survival density and Minkowski estimate there.

On a reference tape let \(t_1,\ldots,t_n\) denote pulls of that challenger, \(t_{n+1}=T+1\), and \(s_{i,j}\) denote minus log survival at order i after j pulls. Put \(s_{i,0}=0, z_{i,j}=t_j e^{-s_{i,j-1}}\). The skipped-round bound gives \(\mathbb E_0\sum_{j=1}^{n+1}z_{i,j}=O(BU_{\lambda_i})\) for each grid point. By Markov and a union bound, except on a set of probability \(O(B^{-2})\), all sums are at most \(B^5 U_{\lambda_i}\). On these tapes,
\[
 s_{i,j}=\max\{s_{i,j-1}+\log B,\,\lambda_i s_{i,j-1}+\log(Ht_j/c)\}
 \le(1+\lambda_i)s_{i,j-1}+W_{\lambda_i}+L,
 \qquad L=B+5\log B+\log(1/c).
\]
The exact recursion makes \(s_{i,j}\) increasing in i in the weak sense. The terminal constraint gives \(H\le s_{i,n}+W_{\lambda_i}+5\log B\) for every i.

Start \(y_0=0\) and iterate
\[
 y_{j+1}=\min_i\{(1+\lambda_i)y_j+W_{\lambda_i}+L\}.
\]
The minimizing indices can only decrease as y increases, since lines have increasing slopes. At each real pull the exponent of the current minimizer is bounded by the new y. This follows by induction since a switch to a smaller index can only decrease the incoming exponent. Applying the terminal inequality for the next minimizer gives \(H\le y_{n+1}\).

The first iterate reaching \(B^3\) is at most \(2B^3+B+L\) by the last grid line. Thus its u is at least \(u_1-O(1)\). For \(B^3\le y<H\), round \(u/B\) *up* on the grid. This is a finite order, with \(W_{\lambda_i}\le y/B\) and slope error at most \(1/B^2\). Since \(L/y=O_Q(B^{-2})\), the decrement of u is at most
\[
 f_+(u)=\log(1+x+C_Q/B^2)
\]
for a fixed positive \(C_Q\). This function has derivative at most \(1/B\). Each step, truncated at \(u_0\) if necessary, therefore contributes at most \((1-1/B)^{-1}\) to the integral of \(1/f_+\). Replacing f by \(f_+\) changes the integral by at most \(O_Q(\int_{u_0}^{u_1}(1+u)^{-2}du)\). It follows that \(n\ge M-O_Q(\log B)\), including the terminal step and initial overshoot. Multiplying by the good probability and by the reference gap \(1-2/B\), then summing over challengers on the common reference, gives
\[
 R_\infty\ge(K-1)M-O_{K,Q}(\log B).
\]

## One policy for the entire family

Use the paired-policy theorem's comparisons, score resets and stopping level \(n=\min\{j:A_j\ge T\}\). Choose
\[
 A_0=M^{3/4},\quad w=\lceil A_0\rceil\text{ warmup pulls per arm},\quad b=2M^{-1/4},
 \qquad
 A_{j+1}=b^3\min_{0\le\lambda\le1}
   \big\{e^{(1-\lambda)W_\lambda}A_j^{1+\lambda}\big\}.
\]
For the endpoint use \(W_1=B\), so this branch is simply \(A_j^2\). The minimum exists by continuity. Equivalently one can minimize in \(a=1-\lambda\) the convex scalar function \(a(\max\{B,e^{Ba}\}-y)\) on \([0,1]\), with \(y=\log A_j\).

### Number of levels

Write \(y=\log A_j\). Its increment is
\[
 3\log b+\min_\lambda\{\lambda y+(1-\lambda)W_\lambda\}.
\]
As long as \(y\le B\), the minimum equals y. Since \(\log A_0+3\log b=\log 8\), the shifted coordinate \(y+3\log b\) starts positive and doubles there. For \(B\le y\le B^3\) the minimum is at least \(y/2\), using \(W_\lambda\ge\sqrt H\) if \(\lambda\le1/2\). These two stages take \(O(\log B)\) steps altogether.

For \(B^3\le y<H\) use the clock above. If \(\lambda\ge x\) then \(\lambda y\ge xy\). For \(\lambda<x\), use \(1-\lambda\ge1-x\) and \(e^z\ge1+z\) to get
\[
 \frac{B}{y}[\lambda y+(1-\lambda)W_\lambda]
 \ge B\lambda+(1-x)e^{u-B\lambda}
 \ge u+1+\log(1-x).
\]
The u decrement is thus at least
\[
 f_-(u)=\log\left(1+x+\frac{\log(1-x)}{B}-\frac{1}{B^2}\right),
\]
since \(3|\log b|/y\le1/B^2\) eventually. On our interval \(f_-\) is increasing, since \(B(1-x)\ge2\log B-1\), and \(f_-\gtrsim x\). For the latter bound, split at \(x=1/2\), using \(-\log(1-x)\le2x\) below that point and \(-\log(1-x)\le\log B\) above. Each full step consumes at least one unit of the integral of \(1/f_-\). With \(x_0=(1+\log B)/B\), the excess over the integral of \(1/f\) is at most
\[
 O\left(\int_{x_0}^1\frac{-\log(1-x)+1/B}{x^2}dx\right)=O(\log B).
\]
The singularity at one is integrable. Including a last truncated step gives \(n\le M+O(\log B)\).

### Uniform regret

Here are the changes needed to the paired theorem's account for our tuning. The public conditional-variance calculation is unchanged. The expected false switch count is at most \(KQ/(A_0b^2)=O_{K,Q}(M^{-1/4})\). The expected switch count stays \(O_K(1)\), and the expected sum of outgoing gaps is \(O_{K,Q}(w^{-1}+(A_0b^2)^{-1})\). Consequently the warmup and challenger terms together are at most
\[
 (K-1)n+O_{K,Q}\left(w+nb+n/w+\frac{n}{A_0b^2}+\sqrt{n/A_0}+1\right)
 \le (K-1)M+O_{K,Q}(M^{3/4}).
\]
These steps need only \(\mathbb E V\le Q\). For the optimal challenger put \(S=\sum_{j=0}^n A_j\mathbb E N_j\) with levels counted as in the paired theorem. At infinity the endpoint branch gives \(S\le O_K(A_0)+bQS\), hence incumbent regret \(O_{K,Q}(M^{3/4})\). At each finite order, disjoint level spends and Hölder give
\[
 S/U_\lambda\le O_K(A_0/U_\lambda)+bQ(S/U_\lambda)^\lambda.
\]
Since \(z^\lambda\le 1+z\) for nonnegative z (factor one at zero order parameter), and \(U_\lambda\ge H\), the right-hand inequality implies \(S/U_\lambda=o(1)\) uniformly. Incumbent regret is at most \(2(1+b)S+1\). All other terms are \(O_{K,Q}(M)=o(H)\). This proves the actual finite-order inequalities simultaneously, with slack.

## Comparison with any bounded list

For the finite-list theorem each branch with \(0<\lambda\le1\) needs at most
\[
 1+\frac{\log(1+\lambda H/W_\lambda)}{\log(1+\lambda)}
 \le 1+\frac{B\lambda+\log(1+\lambda)}{\log(1+\lambda)}
 \le 2+2B
\]
steps on its own from zero, including the target branch \(\lambda=1,W_1=B\). The zero branch needs one step. Each appears in at most one run of the envelope, so a list of bounded cardinality needs \(O_d(B)\) steps. The target alone forces \(\Omega(B)\).

More precisely, for fixed distinct positive parameters \(0<\lambda_1<\cdots<\lambda_d=1\), put \(\lambda_0=0\). Then the optimal value is
\[
 (K-1+o(1))B\sum_{i=1}^d\frac{\lambda_i-\lambda_{i-1}}{\log(1+\lambda_i)}.
\]
Indeed on the interval \((1-\lambda_i)B+\sqrt B\le\log y\le(1-\lambda_{i-1})B-\sqrt B\) the envelope divided by y is \(1+\lambda_i+o(1)\). Smaller slopes have prohibitively large intercepts, and the ith intercept divided by y vanishes. Between these intervals only \(O_d(\sqrt B)\) log length is omitted, with growth factor bounded below by \(1+\lambda_1\) and above by 3 after the initial step and before the target. The optional zero branch does not affect the estimate.

## How many orders can force the continuum price?

Let \(P_d\) be the supremum of the optimal value over all lists of d finite orders, chosen separately at each horizon. Put \(L_*=\log(B/\log B)\). Uniformly for integers \(d\ge1\),
\[
 P_d=(K-1)B d(1-e^{-L_*/d})+O_{K,Q}(B).
\]
This is a relative asymptotic whenever d tends to infinity. In particular if \(d\sim\alpha\log B\) with \(0<\alpha<\infty\), the largest possible fraction of the continuum leading value tends to \(\alpha(1-e^{-1/\alpha})\). A list can force the full leading constant precisely when \(d/\log B\to\infty\). This is a worst-list statement.

For the upper bound restrict the policy's minimum to the given list and the endpoint. With the same \(A_0,b,w\), all the regret estimates continue to hold, and the steps are at least as large as for the full family. The startup and \(u\in[u_0,4\log B]\) cost \(O(B)\) levels by the bounds above. On \([4\log B,u_1]\) write \(t_i=B\lambda_i\), including \(t=B\), and put \(h(v)=\min\{t_i:t_i\ge v\}\). For \(v=u-2\log B\), every branch has
\[
 \frac B y[\lambda_i y+(1-\lambda_i)W_{\lambda_i}]\ge h(v).
\]
Indeed \(t_i\ge v\) suffices by itself. Otherwise \((1-\lambda_i)e^{u-t_i}\ge(4\log B/B) B^2>B\). The decrement of u is at least \(\log(1+h(v)/B-1/B^2)\), an increasing function in the weak sense. Its reciprocal is at most \(B/h(v)+O(1)\) uniformly here. Integrating as above, the remaining count is at most
\[
 B\int_{2\log B}^{B}\frac{dv}{h(v)}+O(B).
\]
Split this integral at the distinct available \(t_i\) above \(2\log B\). Each piece of logarithmic length l contributes \(1-e^{-l}\). There are at most \(d+1\) pieces with total length at most \(L_*\). Concavity bounds the sum by \((d+1)(1-e^{-L_*/(d+1)})\le d(1-e^{-L_*/d})+1\). The regret error \(O_{K,Q}(M^{3/4})\) is \(o(B)\).

For the lower bound let \(D=\min(d,\lceil L_*^2\rceil)\). Space \(t_0=u_0,t_1,\ldots,t_D=u_1\) in geometric progression, and impose the D finite constraints \(\lambda_i=t_i/B\), \(1\le i\le D\). Pad the list if needed. Repeat the common-reference lower proof on these D grid points. The same union bound works, and the last intercept is now \(B^2+O_Q(B)\), still giving at most constant u overshoot at startup. At \(t_{i-1}<u\le t_i\), the ith line gives \(W_{\lambda_i}\le y/B\) and step decrement at most \((t_i+2)/B\). In particular every step has bounded decrement. Each interval therefore has at most constant length lost to entry overshoot, even if skipped altogether. Counting steps starting in each interval gives at least
\[
 B\sum_{i=1}^{D}\frac{t_i-t_{i-1}}{t_i+2}
   -O_Q\left(B\sum_{i=1}^D\frac1{t_i}\right)
 = B D(1-e^{-\log(u_1/u_0)/D})-O_Q(B)
\]
steps, up to the single terminal step. For the error, \(\sum_{i=1}^D t_i^{-1}\le D/[u_0\log(u_1/u_0)]=O(1)\) by geometric summation. Replacing \(t_i+2\) by \(t_i\) costs at most twice that reciprocal sum times B. Finally \(\log(u_1/u_0)=L_*+o(1)\), and the truncation at \(\lceil L_*^2\rceil\) changes the expression inside the B factor by at most a constant since \(0\le L_*-D(1-e^{-L_*/D})\le L_*^2/(2D)\). Summing over challengers proves the claimed lower bound.
