# A lower bound under a moment constraint on the variance budget

Let the rewards lie in \([0,1]\). At round \(u\) the reward vector has a law that can depend on past public actions and observed rewards, is conditionally independent of the fresh action, and has constant conditional mean vector \(\mu\). Write
\[
V_u=\max_j {\rm Var}(Y_{uj}\mid\mathcal H_{u-1}),\qquad
\left\|\sum_{u=1}^T V_u\right\|_r\le Q.
\]
The norm is evaluated under the interaction with the policy. In fact each constructed environment satisfies this bound under every policy. Regret is the expected cumulative gap to the best mean. All logs are natural.

## Result

Fix \(K\ge 2\), \(Q>0\) and \(1<R<\infty\). Put \(X=\log T\), \(h=\log X\), and
\[
M_r(T)=
\begin{cases}
X/h,& r=1,\\[2mm]
\displaystyle\frac{\log(1+(r-1)X/h)}{\log(2-1/r)},&1<r\le R.
\end{cases}
\]
Uniformly for \(1\le r\le R\), even if \(r\) varies with \(T\), the minimax expected regret is at least
\[
(1-o(1))(K-1)M_r(T).
\]
In particular the leading lower bound for fixed \(r>1\) is \((K-1)\log\log T/\log(2-1/r)\). The interpolation is a lower bound only. For \((r-1)X/h\to z<\infty\), its ratio to \((K-1)X/h\) tends to \(\log(1+z)/z\), interpreted as 1 at zero.

## Matching a deterministic reference

Take \(T\) large, \(\delta=1/h\), \(g=1-2\delta\) and \(b=1-\delta\). The reference environment gives the deterministic vector \((g,0,\ldots,0)\). Expectations in this environment have subscript 0. Write \(B\) for a policy's worst expected regret. We may take \(B\le KX\) since \(M_r(T)=O_R(X/h)\).

Fix \(i>1\) and an integer checkpoint \(1\le t\le T\). The alternative raises the mean of \(i\) to \(b\), leaving all other rewards unchanged. Write \(E_u\) for the event that the observations through round \(u\) agree with the reference on the realized actions. Start \(P_0=1\). For \(u\le t\), on \(E_{u-1}\) define
\[
w_u=\frac{1}{u(1+\log(t/u))^2},\quad c=\min\{\delta,Q/4\},\quad
p_u=\min\{\delta,cw_uP_{u-1}^{-1/r}\}.
\]
Arm \(i\) gives zero with probability \(p_u\) and \(b/(1-p_u)\) otherwise, using a fresh draw independent of the action. On a matching history update \(P_u=P_{u-1}p_u^{\mathbf 1\{A_u=i\}}\). After mismatch or the checkpoint, use deterministic rewards at the alternative means. All probabilities are positive, all rewards are bounded and every conditional mean is as claimed. The kernel uses only public history and the fixed checkpoint. Unobserved outcomes do not affect whether a history matches.

For \(s\le t\) and any bounded function \(f\) of the public history,
\[
\mathbb E_{\rm alt}[\mathbf 1_{E_s} f]=\mathbb E_0[P_s f].
\tag{1}
\]
Indeed, fix the policy's random seed and multiply the probabilities of matching observations along its deterministic reference path, then average over the seed. This also handles private policy memory. On a matching prefix \(V_u=b^2p_u/(1-p_u)\le p_u\), with \(V_u=0\) off that prefix or past \(t\). Consequently
\[
\|V_u\|_r^r\le\mathbb E_0[P_{u-1}p_u^r]\le(cw_u)^r\qquad(u\le t).
\]
Each bin \(j\le\log(t/u)<j+1\) has harmonic sum at most \(1+\log e=2\), so \(\sum_{u\le t}w_u\le 2\sum_{j\ge0}(1+j)^{-2}\le4\). Minkowski gives the required norm bound. It is essential here that the alternative can stop spending after a public mismatch.

Let \(N_i(t)\) count pulls through \(t\). On \(E_t\) each of the \(t-N_i(t)\) other pulls costs at least \(\delta\) under the alternative. Under the reference each pull of \(i\) costs \(g\). Thus
\[
t\mathbb E_0 P_t
\le\mathbb E_0[P_t(t-N_i(t))]+\mathbb E_0 N_i(t)
\le B(\delta^{-1}+g^{-1}).
\tag{2}
\]
Use the alternative specific to each \(t\). All the \(P_t\)'s in (2) are evaluated on the same reference paths. For \(a=h+3\log h\), call \(x\in[0,X]\) successful if at \(t=\lfloor e^x\rfloor\) the corresponding \(S_t=-\log P_t\) satisfies \(S_t\ge\log t-a\). By (2)
\[
\sup_x\mathbb P_0(x\text{ unsuccessful})
\le e^{-a}B(\delta^{-1}+g^{-1})=O_K(h^{-2}).
\tag{3}
\]
This pointwise estimate suffices. We will integrate it over a deterministic change of time.

## One pull extends the covered range by at most one unit

Fix a full reference action path. Let \(u_j\) be its \(j\)-th pull of \(i\), \(x_j=\log u_j\), \(x_0=0\). Fix \(x\) and its associated \(t\), and let \(n=N_i(t)\). Until the next display group ends, \(S^{(j)}\) denotes minus log likelihood just after pull \(j\) under the alternative for this \(t\), with \(S^{(0)}=0\) and \(S^{(n)}=S_t\). Set
\[
\alpha=1-1/r,\quad d=\log(1/c),\quad
\epsilon=1/(rh),\quad \xi=r\epsilon=1/h,\quad C=d+2\log(2/\epsilon).
\]
For \(1\le j\le n\), using \(2\log(1+y)\le\epsilon y+2\log(2/\epsilon)\) for \(y\ge0\),
\[
\begin{aligned}
S^{(j)}
&=\max\{S^{(j-1)}+\log(1/\delta),\
\alpha S^{(j-1)}+x_j+d+2\log(1+\log(t/u_j))\}\\
&\le\max\{S^{(j-1)}+d,\
\alpha S^{(j-1)}+(1-\epsilon)x_j+\epsilon x+C\}.
\end{aligned}
\tag{4}
\]
Subtracting \(\xi x\) removes the explicit checkpoint term because \(\alpha\xi+\epsilon=\xi\). Define
\[
L_0=\frac{a+\log 2}{1-\xi},\quad
q=\frac{1-\epsilon}{1-\xi},\quad
k=\frac C{1-\xi}+(1-\alpha)L_0,\quad
\beta=\alpha+q=1+\frac{\alpha}{1-\xi},
\]
and recursively, **independently of the checkpoint**, set
\[
L_j=\max\left\{L_{j-1}+\frac d{1-\xi},\
\alpha L_{j-1}+q x_j+k\right\}.
\tag{5}
\]
Induction in (4) gives \(S^{(j)}\le \xi x+(1-\xi)(L_j-L_0)\) for \(j\le n\). Since \(\log t\ge x-\log2\), success requires \(x\le L_n\). Hence the successful set is contained in the union of \([x_j,L_j]\) for \(0\le j\le N_i(T)\).

The endpoints increase, \(q\ge1\), \(L_j\ge x_j\), and
\[
L_j\le\beta\max\{L_{j-1},x_j\}+k.
\tag{6}
\]
Use the increasing coordinate
\[
W(y)=
\begin{cases}
y/k,&\beta=1,\\
\log(1+(\beta-1)y/k)/\log\beta,&\beta>1.
\end{cases}
\]
In both cases \(W(\beta y+k)=W(y)+1\). The part of \([x_j,L_j]\) below \(L_{j-1}\), if present, is already covered by \([x_{j-1},L_{j-1}]\). By (6) each pull therefore adds at most one unit of \(W\)-length, including when many pulls are clustered. The successful set on this path has \(W\)-length at most \(W(L_0)+N_i(T)\). Integrating (3) against \(dW(x)\) and taking expectations proves
\[
\mathbb E_0 N_i(T)\ge (1-O_K(h^{-2}))W(X)-W(L_0).
\tag{7}
\]

## Constants and crossover

Uniformly on \(1\le r\le R\), \(L_0=h+O(\log h)\), \(k=h/r+O_{R,Q}(\log h)\), and \(\beta-1=\alpha/(1-1/h)\). Therefore \(W(L_0)=O_{R,Q}(1)\) and \(W(X)=(1+O_{R,Q}(\log h/h))M_r(T)\). The latter follows by replacing \(k\) by \(h/r\) and \(\beta-1\) by \(\alpha\). A relative perturbation of size \(\eta\) in a positive argument \(v\) changes \(\log(1+v)\) by at most relative size \(\eta\), by concavity. For \(\alpha=0\) use \(W(X)=X/k\) directly. Also \(M_r(T)\ge\log(1+X/h)\) by concavity and \(\log(1+\alpha)\le\alpha\), so the additive constant vanishes in relative terms. Sum (7) over \(i>1\) and multiply by \(g=1-o(1)\). This completes the lower bound.

### Uniform extension through the pathwise endpoint

A form valid uniformly over \(1\le r\le\infty\) replaces \(M_r(T)\) by
\[
\overline M_r(T)=\frac{\log(1+(1-1/r)X/h)}{\log(2-1/r)},
\]
with \(X/h\) at \(r=1\) and \(1/r=0\) at \(r=\infty\). For \(1<r\le2\) the difference from \(M_r(T)\) is at most \(\log r/\log(2-1/r)=O(1)\). For \(2\le r\le\infty\) use the same construction. At infinity take \(P_{u-1}^{-1/r}=1\), so \(V_u\le c w_u\) pathwise. In (4) bound the lag penalty directly by \(2\log(1+X)\), taking \(\epsilon=\xi=0\) and \(C=d+2\log(1+X)\). Then \(\beta=2-1/r\ge3/2\) and \(k=\Theta(h)\). Thus \(W(L_0)=O(1)\), \(W(X)=(h-\log h+O(1))/\log\beta=\overline M_r(T)+O(1)\) uniformly in this range. The same replacement applies to the structured bound below.

## Structured mean sets

The same argument gives a weighted fractional covering bound. Fix a deterministic reference vector \(\mu\) in an allowed mean set. Write \(H=\arg\max_i\mu_i\), \(\Delta_i=\max_j\mu_j-\mu_i\). Consider alternatives \(\lambda\) in the set that fix all of \(H\), raise the best mean strictly, and have \(\lambda_j\in(0,1)\) on every changed coordinate \(j\in D_\lambda=\{j:\lambda_j\ne\mu_j\}\). Retain one such alternative per distinct support \(D\), a finite family \(\mathcal D\). Assume the laws at each allowed mean are otherwise unrestricted subject to the same model and moment bound. Then the minimax lower bound is
\[
(1-o(1))M_r(T)
\min_{z\ge0}
\left\{\sum_{i\notin H}\Delta_i z_i:
\sum_{i\in D}z_i\ge1\quad(D\in\mathcal D)\right\}.
\]
For each chosen alternative, set the cap on \(p_u\) to a fixed positive value at most \(\min_{j\in D}\{\lambda_j,1-\lambda_j\}\), and choose \(c\) no larger than this cap or \(Q/4\). A changed coordinate returns \(\mu_j\) with probability \(p_u\) and \((\lambda_j-p_u\mu_j)/(1-p_u)\) otherwise. This is bounded and has variance at most \(p_u\). Only the selected coordinate is observed, so (1) holds with \(P\) updated on every pull from \(D\). For (2) use the pulls in \(H\) to charge the alternative at its fixed positive gap there, and the pulls outside \(H\) to charge the reference at its smallest positive gap. Thus (7) holds for \(N_D=\sum_{j\in D}N_j\) for every retained support, with common leading term \(M_r(T)\). Dividing the reference counts by the common lower bound gives a feasible fractional cover. If there are no eligible alternatives the bound is zero.
