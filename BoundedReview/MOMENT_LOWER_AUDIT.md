# Independent check of the moment lower bound

**Verdict.** I found no mathematical defect in the stated lower bound, its uniform extension, or the fractional covering corollary. The fixed-\(K\), fixed-\(Q>0\) assumptions matter. The proof allows reward laws to react to past *observed* actions and rewards. No repair to the leading term is needed.

**Scope.** At \(r=\infty\) the construction can use independent roundwise laws fixed in advance. Keep the prescribed \(p_u=cw_u\) until \(t\) on *all* histories, including after mismatch. The pathwise variance bound is unchanged, and the calculation uses only the matching prefix. This gives the endpoint lower bound under every weaker moment constraint too. The stronger finite-\(r\) interpolation relies on history dependence in this proof.

## Attempts to break the construction

**Private randomness and unobserved outcomes.** Fix the checkpoint and a policy seed independent of the environment. Conditional on keeping all observed rewards equal to the deterministic reference, this seed determines the entire action prefix. Only a pull of a changed arm risks breaking agreement. Integrating out the unobserved coordinates contributes a factor of one, even if their rewards differ from the reference. The probability of matching along this seed's path is exactly \(P_s\). Averaging over seeds proves (1) without assuming the policy's conditional seed distribution stays unchanged. Each \(p_u\) uses only the matching public prefix. The kernel can sample the entire vector before the action. Every changed coordinate has its alternative conditional mean both before and after a mismatch.

**Variance under every policy.** For structured alternatives, let \(z_j=(\lambda_j-p_u\mu_j)/(1-p_u)\). The cap gives \(0\le z_j\le1\), and \(\lambda_j\ne\mu_j\) gives \(z_j\ne\mu_j\). Thus the probability of matching on a changed arm is exactly \(p_u\), and its variance is \(p_u(1-p_u)(z_j-\mu_j)^2\le p_u\). This also handles a downward change. On any matching prefix, \(P_{u-1}p_u^r\le(cw_u)^r\) pointwise. Equation (1) at \(u-1\) therefore controls the norm of the maximum conditional variance, including rounds when an unchanged arm is pulled. The harmonic sum within each nonempty bin is at most \(1+\log(u_{\max}/u_{\min})\le2\). Minkowski gives \(2c\sum_{m\ge1}m^{-2}<4c\le Q\), uniformly in the policy. At infinity \(p_u\le cw_u\) suffices pathwise.

**Different alternatives for different times.** Worst-case regret \(B\) bounds every checkpoint separately. All corresponding \(P_t\) are functions of a single reference path. At a fixed \(x\), failure implies \(tP_t>e^a\), so its probability is at most \(B(\delta^{-1}+g^{-1})e^{-a}\). With \(B\le KX\) this is \(O_K(h^{-2})\). Integrating against deterministic \(dW\) needs no event of simultaneous success. The restriction on \(B\) is harmless because \(M_r\le 2R X/h\) for \(r\le R\), and \(\overline M_r\le2X/h\) for all \(r\).

**Clustered pulls and skipped intervals.** For a fixed checkpoint define \(D_j=(S^{(j)}-\xi x)/(1-\xi)+L_0\). Then \(D_0\le L_0\), and (4) gives \(D_j\le L_j\) by monotonicity of the two branches in (5), since \(\alpha\xi+\epsilon=\xi\). Success implies \(D_n\ge x\) by rounding down \(e^x\). Although \(D_j\) depends on the checkpoint, the upper endpoints \(L_j\) do not. The preceding interval contains any overlap below \(L_{j-1}\) because \(x_{j-1}\le x_j\). The new length is bounded by
\[
W(L_j)-W(\max\{x_j,L_{j-1}\})\le1.
\]
This also covers a pull at time one and a pull beyond a gap in the union. The initial interval handles zero pulls.

## Uniform crossover and structured consequence

For \(1<r\le R\), write \(v=(r-1)X/h\) and \(\alpha=1-1/r\). The two arguments in \(W(X)\) have the exact ratios
\[
\frac{(\beta-1)X/k}{v}
=\frac{h}{a+\log 2+rC},
\qquad
\frac{\beta-1}{\alpha}=\frac1{1-1/h}.
\]
The first is \(1+O_{R,Q}(\log h/h)\) and the second \(1+O(1/h)\). Concavity of \(\log(1+s)\) preserves these relative error bounds even for arbitrarily small positive \(v,\alpha\). At \(r=1\), \(W(X)=X/k\) directly. When \(v\to z<\infty\), the extra factor \((r-1)/\log(1+\alpha)\) tends to one. For \(r\ge2\) the separate direct lag bound gives \(k=\Theta_Q(h)\), including the endpoint at infinity. Since \(\beta-1\in[1/2,1]\), replacing \(k\) by \(h\) then changes \(W(X)\) by only \(O_Q(1)\). The extension uses \(\overline M_r\), as needed when \(r\) grows without bound.

One useful clarification for the structured proof is to write \(\gamma_\lambda=\max_j\lambda_j-\max_j\mu_j>0\), \(\Delta_{\min}=\min_{j\notin H}\Delta_j>0\) for a nonempty family. The exact charge is
\[
t\mathbb E_0 P_t
=\mathbb E_0[P_tN_H(t)]+\mathbb E_0[P_tN_{H^c}(t)]
\le B/\gamma_\lambda+B/\Delta_{\min}.
\]
The count in the likelihood recursion is \(N_D\), which may be strictly smaller than \(N_{H^c}\). Every retained alternative is fixed and there are finitely many supports. Taking the smallest count lower bound over those supports therefore preserves the common leading term. The reference expected counts divided by that bound are feasible for the displayed linear program, even for overlapping supports or tied reference maximizers. No uniformity over shrinking structured gaps or caps follows from this step.
