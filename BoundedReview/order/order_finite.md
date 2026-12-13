# Two fixed orders with a relaxed regret constraint

I found no counterexample. The two parts of the leading constant add. The key is to run the two survival calculations on the *same reference action sequence*. They concern distinct admissible alternatives. There is no need to put both alternatives in the stronger class.

I use the model of [THEOREM.md](../reconstruction/THEOREM.md), with fixed \(K\ge2,\ Q>0\). Let \(R_a(\pi)\) denote worst expected regret for the on-policy order \(r_a\), where \(1<r_0<r_1\le\infty\) are fixed. Set
\[
 \lambda_a=1-1/r_a,\quad d_a=1+\lambda_a,\quad H=\log T,\quad
 B=\log H,\quad L=H^\alpha,\quad 0<\alpha<1.
\]
The pair of orders and \(\alpha\) index the optimization. The same decision rule is used in both classes, without an input identifying the actual order. Then
\[
 \inf_{\pi:\ R_0(\pi)\le e^L} R_1(\pi)
  \sim (K-1)B\left(\frac{\alpha}{\log d_1}
                     +\frac{1-\alpha}{\log d_0}\right).
\]
The proof also works if either or both classes impose the moment condition under all policies. This is a pointwise statement in the pair of orders. It does not establish a single rule attaining every pair's frontier simultaneously.

## Lower bound

Fix a feasible rule. We may suppose \(R_1\le CB\) for a fixed \(C\) larger than the displayed leading coefficient. Take \(\delta=1/B,\ c=\min(1/2,Q/3)\) and the deterministic reference with means \((1-2\delta,0,\ldots,0)\). For each \(i>1\) and each \(a\), give arm \(i\) mean \(u=1-\delta\). Before the first *observed* positive reward on \(i\), it pays zero with probability
\[
 p_{a,t}=\min\{\delta,c/(Ht S_a^{1/r_a})\}
\]
and \(u/(1-p_{a,t})\) otherwise. Here \(S_a\) starts at one and is multiplied by \(p_{a,t}\) only for observed zeros on \(i\). After revelation the arm pays \(u\). Other arms are unchanged. The kernel uses the public past and fresh randomness independent of the current action. Its mean is fixed, and \(u^2p/(1-p)\le p\).

For any policy, conditional on its private tape the surviving path matches the reference, with probability \(S_a\) up to the current decision. Thus for finite \(r_a\), \(\mathbb E_{\rm alt} v_t^{r_a}\le\mathbb E_{\rm ref}S_a p_{a,t}^{r_a}\le(c/(Ht))^{r_a}\). At infinity \(v_t\le c/(Ht)\) pathwise. Minkowski and the harmonic sum give \(\|V\|_{r_a}\le Q\) for every policy for large \(T\).

For one arm, let \(t_1,\ldots,t_N\) be its reference visits, \(t_0=0,\ t_{N+1}=T+1\). On this one reference tape define \(S_{a,j}\) after visit \(j\), \(s_{a,j}=-\log S_{a,j}\), and \(S_{a,0}=1\). Skipping \(i\) costs at least \(\delta\) in either alternative, hence
\[
 W_a=\sum_{j=0}^N(t_{j+1}-t_j-1)S_{a,j},
 \qquad \mathbb E_{\rm ref} W_a\le R_a/\delta .
\]
For every \(j\), \(t_{j+1}S_{a,j}\le W_a+(1-\delta)^{-1}\), by decomposing \(t_{j+1}\) into gaps and unit steps and using \(S_{a,h}\le\delta^h\) and \(S_{a,j}\le S_{a,h}\) for \(h\le j\). Markov and a union bound over both orders and all arms imply that outside a reference event of probability \(O_K(1/B)\), simultaneously
\[
 \log t_{j+1}\le s_{a,j}+L_a+O(\log B),\qquad
 s_{a,N}\ge H-L_a-O(\log B),\qquad L_1=0,\quad L_0=L .
\]
For instance use thresholds \(CB^3\) and \(B^2e^L\) for \(W_1,W_0\).

On every tape, for \(1\le j\le N\) the exact recursion is
\[
 s_{a,j}=\max\{s_{a,j-1}+\log B,\
           \lambda_a s_{a,j-1}+\log(Ht_j/c)\}.
\]
Both branches are nondecreasing in the nonnegative input \(s\) and in \(\lambda\). The times are identical in these two recursions. Consequently \(s_{0,j}\le s_{1,j}\) at every visit. On the good event the waiting bounds also give
\[
 s_{a,j}\le d_a s_{a,j-1}+L_a+G,\qquad G=B+O(\log B)
\]
with a common deterministic upper error.

Let \(k\) be the first visit at which \(s_{1,k}\ge L\). It exists by the terminal inequality. Since \(s_{1,k}\le G(d_1^k-1)/\lambda_1\),
\[
 k\ge\frac{\alpha B}{\log d_1}-O(\log B),\qquad
 s_{0,k}\le s_{1,k}\le d_1 L+G=O(L).
\]
Iterating the weaker-order recursion from this point yields
\[
 H-L-O(\log B)\le s_{0,N}
 \le d_0^{N-k}\big[s_{0,k}+(L+G)/\lambda_0\big].
\]
Thus \(N-k\ge(1-\alpha)B/\log d_0-O(1)\). These visits are disjoint from the first \(k\). Summing over all reference arms, multiplying by their gap \(1-2/B\), and taking expectations gives the proposed lower bound with additive loss \(O(\log B)\). The reference has zero variance and belongs to the stronger class.

## Matching upper bound

Use the public paired policy and warmup of THEOREM.md with tuning scale \(B\) in place of \(m\), \(A_0=\sqrt B,\ b=1/\log B,\ D=b^3\). First continue \(A_{j+1}=D A_j^{d_1}\) through the last index \(k\) with \(A_k\le\exp(L/2)\). Starting at \(j=k\) use \(A_{j+1}=D A_j^{d_0}\), stopping at the first \(n\) with \(A_n\ge T\). The decision rule is identical in the two classes.

For a fixed phase of length \(h\) starting at \(j\),
\[
 \log A_{j+h}=d_a^h(\log A_j+\log D/\lambda_a)-\log D/\lambda_a .
\]
The initial parenthesis is positive and asymptotic to \((\log B)/2\) in the first phase. The last pre-transition log lies between \((L/2-\log D)/d_1\) and \(L/2\), with strict lower inequality, by testing the next strong-order step. Consequently
\[
 k=\frac{\alpha B}{\log d_1}+O(\log\log B),\qquad
 n-k=\frac{(1-\alpha)B}{\log d_0}+O(1).
\]

For clarity, use the schedule-independent inequalities of THEOREM.md. For a fixed optimal label let \(N_j\) count challenger entries, \(X_j=A_j\mathbb E N_j,\ S=\sum_{j=0}^n X_j\). The switch argument gives \(\mathbb E N_j=O_K(1)\) for each \(j\), since each run visits each level at most once and \(\mathbb E M=O_K(1)\). These bounds use only \(\mathbb E V\le Q\) and \(A_j\ge A_0\). Incumbent loss is at most \(2(1+b)S\), apart from a possible last round. At order \(r_a\), let \(q_j\) be the norm of variance spent while the optimal label is a challenger at \(j\). Then
\[
 X_{j+1}\le \frac{A_{j+1}}{b^2 A_j^{d_a}}q_j X_j^{\lambda_a},
 \qquad \|q\|_{\ell^{r_a}}\le Q .
\]
The first inequality uses second moments at contest termination and Hölder on the event of entry. The norm bound follows by disjointness, including the maximum interpretation at infinity. Wherever the schedule ratio \(A_{j+1}/A_j^{d_a}\le D\), summing over those steps costs at most \(b Q S^{\lambda_a}\) by sequence Hölder.

For the stronger class the ratio bound holds throughout. Hence \(S\le O_K(\sqrt B)+b Q S^{\lambda_1}\). Using \(S^\lambda\le1+S\) and \(bQ=o(1)\) gives \(S=O_{K,Q}(\sqrt B)\). For the weaker class the ratio bound holds from \(k\) on. Bounding entries through \(k\) directly gives
\[
 S\le O_K((k+1)e^{L/2})+bQ S^{\lambda_0},
 \qquad S=O_{K,Q}(Be^{L/2})=o(e^L).
\]
No weak-order high-probability event is used in the strong-order bound.

The remaining warmup, crossings, switch and leftover costs from THEOREM.md are at most \(n(K-1)+O_{K,Q}(Bb+\sqrt B\,b^{-2})\) in either class. That proof uses \(n=O(B)\), \(A_j\ge\sqrt B\), and the same warmup and threshold, with no need for a constant recurrence exponent. The strong-order bound is therefore \(n(K-1)+o(B)\), while the weak-order bound is \(o(e^L)\), satisfying the exact constraint eventually.

The fixed positive \(\lambda_0\) is essential to this derivation. The factor \(1/\lambda_0\) in the continuation bound and the initial growth check cannot be treated as constants for orders approaching one.
