# Independent check of the structured moment theorem

## Working brief

**Question.** Does [MOMENT_STRUCTURE.md](MOMENT_STRUCTURE.md) give the minimax coefficient for every supplied order, including orders approaching one?

**Assumptions.** Fixed finite K, fixed positive Q, the stated compact convex class with a relative-interior constant, and a public-history observation kernel with fresh independent policy randomness. I used the prior ordinary-play inequality (A) and checked its hypotheses.

**Evidence.** I found no counterexample or missing rate term in revision fbdb16b0106f. The endpoint argument charges excess coverage after clusters to a telescoping residual. The positive-order survival argument works on a finite partition even when the pilot net grows.

**Obstacle.** Conditioning on a rare pilot can destroy the moment bound. The calculations below use the original probability measure throughout.

**Decisive test.** The triangle example extends to every order, including ties at the true maximum. A comparison under stretching shows that the normalized price is nonincreasing in the order for every family, and strictly decreasing for the equal-price triangle.

## Lower bound

The asserted transfer from [MOMENT_LOWER.md](MOMENT_LOWER.md) is valid. For a fixed target with nonempty family, common shrinkage into the relative interior preserves the support of each chosen difference and scales all prices by the same factor. The constant is strictly inside the cube unless the class is a singleton. Small extrapolation along each such difference makes an outsider strictly better and preserves every top coordinate. Since there are finitely many edges, choose a common positive lower bound \(g\) on the alternatives' gap at the null top labels and a common positive lower bound \(d_0\) on the null off-top gaps. All changed witness means are interior in the cube, so a common small copy cap \(c\) works.

On a matching public history each changed label has the two required values and variance at most \(p_u\), since its two possible outcomes are in the unit interval. Match likelihood only multiplies on an observed changed label. Conditioning first on the learner's random tape gives the transcript identity under the public kernel. For \(p_u\le c w_u P_{u-1}^{-1/r}\), the alternative satisfies \(\|v_u\|_r\le c w_u\) by the identity, with the deterministic bound for \(r=\infty\). Both the fixed and checkpoint-specific weight sequences have uniformly bounded sums. Splitting all pulls between top and off-top gives, for worst risk \(B\),
\[
 t\mathbb E_0P_t\le B(g^{-1}+d_0^{-1}).
\]
This also applies to an alternative built for a single checkpoint, since the risk bound holds for each alternative.

**Positive limit.** For fixed small mesh spacing \(\delta\), the bad probability at a checkpoint is \(O(h t^{-\delta})\). Summing over \(O(h/\delta)\) checkpoints and finitely many edges gives \(o(1)\). The null probability of more than \(h^2\) off-top pulls is \(O(1/h)\). For the remaining paths the ideal recursion chooses the second branch, since its pre-hit sum is at most \(\log u/(1-\theta)\) for \(\theta<1\). At one the branch comparison is immediate. The accumulated \(O(h^3)\) error divided by \(\exp(\sqrt h)\) vanishes. Floor rounding has smaller effect. At a checkpoint use the preceding mesh point to justify the left limit, away from the first checkpoint. Intervening hits never decrease a load. Transfer to a positive limiting parameter below one uses \(\sum_{j\ge1}j b^{j-1}<\infty\) for some fixed \(b<1\) bounding both parameters. At one use monotonicity.

On the shortened interval every edge's last hit occurred after the initial checkpoint, as earlier hits alone supply at most \(h^{-2}\). With deficit \(e\), a load at most one has last-hit age at least \(\log(1+\theta_0(1-e))\). Compression by a fraction \(-\log(1-e)/\log(1+\theta_0(1-e))=O_{\theta_0}(e)\) suffices, including left limits. Moving all earlier events to the left boundary preserves their order and increases their contributions after that boundary. Dropping the right endpoint leaves coverage at its left limit. In the periodic repetition this same limit covers the left boundary before its events. Additional earlier periods have nonnegative contribution. This validates the periodic lower bound even at \(\theta_0=1\).

**Vanishing parameter.** Take the checkpoint-dependent alternatives with the first branch cost \(\log(1/c)\) fixed. The previous risk inequality gives pointwise failure at most \(O(M e^{-h}h^{-3})=O(h^{-4})\), using \(M=O(X/h)\). After changing variables to \(x=W(y)\), the times \(z_j\) of edge hits and upper endpoints \(l_j\) are common to all checkpoints on a fixed path. The floor is exact for membership, since a pull at integer time \(u\) is through \(\lfloor e^y\rfloor\) precisely when \(\log u\le y\).

Write \(A(y)=\beta y+k\) and \(d(y)=(\beta-1)y+k\). Then \(A^2(y)-y=(1+\beta)d(y)\), where \(A^2\) denotes composition. Here \(k\sim h\), \(\sup W'=O(1/h)\), and \(W'(y)d(y)=(\beta-1)/\log\beta=O(1)\), with value one at \(\beta=1\). If \(l_{j-1}-z_j\le2\), the second branch exceeds \(A(u_j)\) by at most \(\theta(1+\beta)d(u_j)\). Concavity bounds the excess in W-time by \(O(\theta)\). Otherwise \(L_{j-1}-u_j>(1+\beta)d(u_j)\) and the second branch is below \(L_{j-1}\) because \((1-\theta)(1+\beta)>1\) eventually. The first branch adds \(O(1/h)\). Thus (2) holds even at zero.

With \(b=1+C\theta\), \(\varepsilon=C/h\) and \(R_j=(l_j-z_j-b)_+\), the recursion gives
\[
 R_{j+1}\le(R_j+\varepsilon-(z_{j+1}-z_j))_+.
\]
On each interval after a hit, successful W-time missing a hit within the last \(b\) is bounded by \(\min(R_j,z_{j+1}-z_j)\le R_j+\varepsilon-R_{j+1}\). Use terminal residual zero and \(R_1=O(1)\) from the recursion with \(l_0=O(1)\). Before the first hit, or with none, successful time is at most \(l_0\). Therefore the expected missing length per edge is \(O(1+M/h)+o(M)\), integrating the pointwise failure estimate. On the complement of the union, labels in a single preceding window hit all edges. Integrating their prices counts each pull for at most \(b\) units. Finally \(W(X)\sim M\) uniformly on these sequences by the relative perturbation bound for \(\log(1+v)\) and \(k/h\to1\). This proves the integral coefficient even in the transition region.

## Upper bound

An accurate pilot projects to within \(2\tau/32+\tau/64=5\tau/64\) of truth. A safe active set contains a maximizer and has diameter at most \(10\tau\). An unsafe record supplies a discrepant singleton or the entire set of coordinates discrepant by more than \(\tau\), with truth as witness in the latter case. An empty change set is impossible by the pilot gap \(>8\tau\). In the compactness argument, an edge avoiding the limiting top must contain the witness maximizer by the same gap comparison. Its limiting witness changes at least that coordinate and gives an eligible subset. A schedule covering a subset also covers its supersets because every additional hit weakly increases load. Free top refreshes can use an integer subdivision of the same period. This justifies (3) for all limits.

For ordinary play, designate slots with fresh diagnostic marks before the separate ordinary action coin. The uninterrupted fine run may stop adaptively, and the switch starts a fresh full run. The safe event is measurable at the fine start for fixed truth. In [inequality (A)](MOMENT_AUDIT.md), \(\kappa=\min(1/2,\theta)\) gives \(1+\kappa\le s=1/(1-\kappa)\le r\). For either start event \(A\), conditional Jensen and the tower property imply
\[
 \mathbb E[\mathbf1_A Q_{\mathcal H}^{1+\kappa}]
 \le(\mathbb E V^s)^{(1+\kappa)/s}\le Q^{1+\kappa}.
\]
The run counts only its real variance. At zero both exponents equal one. With a positive limiting parameter the scale-one fine charge is \(O(1+\tau h)\) and the full charge \(O(1+\Pr(\mathrm{switch})h)\). With a vanishing parameter use scale \(10\tau\) in the fine run. The two variance charges are \(O_Q(1+L^4)\). The remaining cost is \(O((\tau+\Pr(\mathrm{switch}))F_\kappa)=o(M)\) by \(F_\kappa/M=O(L)\).

**Geometric schedule.** On unsafe entry choose a discrepant probe from the planned hitting set as a function of pilot and truth. The variance spends \(V_j\) up to conflict or truncation are disjoint, so \(\sum\|V_j\|_r^r\le Q^r\). Predictable marking gives \(p_{j+1}\le4p_j^\theta\|V_j\|_r/(n_j\tau^2)\), with the factor \(p_j^\theta\) replaced by one at zero. Hölder on the epoch sequence therefore yields the stated \(2L^6+M(8Q/L^2)^r\) bound, including the terminal unchecked interval. Equality of the pilot and check tolerances is unnecessary. The expected squared error sum is bounded by \(Q/n_0\), yielding switch probability \(O_Q(L^{-2})\). The count estimate of the prior audit applies since \(r\to1\).

**Dyadic schedule.** At a positive limit use a finite menu fixed before sending \(T\) to infinity. Compression, continuity in prices and compactness give the requested common margin and an additive cost tolerance. A dyadic epoch spans clock length \(\log(1+\log 2/\log n)\), so every epoch has a uniformly bounded count. At startup take whole preceding periods relative to \(\log\log N\), with exact-boundary events assigned to the later period. The unweighted omitted tail is bounded by a geometric series with ratio \(e^{-P}\) for each period \(P>0\). Move the retained earlier events to N first, preserving order. Assign probes in **nominal order** to consecutive disjoint subintervals of lengths comparable to n. This order should be explicit since weights depend on it. At a boundary n use the nominal left limit, so every contributing probe belongs to a completed epoch, even when a nominal event occurs exactly at n.

Partition by chosen list and discrepant edge. For a required subinterval \(I\) of length m, let \(A\) be entry on this part with probability p. This fixes I without conditioning on an individual pilot. At slot u let \(C_u\subset A\) be the event that the check is still pending, measurable before the mark. Passage requires a marked squared error at least \(\tau^2/4\). Its probability is bounded by
\[
 \frac{4}{\tau^2}\frac{6\log n}{m}
       \sum_{u\in I}\mathbb E[\mathbf1_{C_u}v_u]
 \le \frac{24\log n}{m\tau^2}Qp^\theta .
\]
At infinity this uses \(V\le Q\) directly. A missed check always switches on a complete interval. Thus no additive miss term enters the survival recursion. For the switch probability itself use \(n^{-6}\) per reached check and the maximal marking probability \(O(\log N/N)\) across all slots. No union over net points is needed.

A completed check's log contribution differs from the nominal log time by at most \(O(1+\log\log n+|\log\tau|)\) in the required lower direction. There are \(O(1+\log\log n)\) such checks before n, with fixed menu constants. For \(n\ge2N\), \(|\log\tau|=O(1+\log\log n)\), so the cumulative error is uniformly \(o(\log n)\). Geometric summation on dyadic epochs bounds the post-startup unsafe cost by \(o(1)\). A partial final epoch only needs the bound at its entry.

At zero the price sandwich in the manuscript is uniform since \(H\le K\) for unit-bounded prices. At a positive limit, continuity for each fixed price and coordinatewise monotonicity of \(R_\theta\) in \(\theta\) squeeze the prices uniformly by compactness. There are finitely many families. A hypothetical sequence violating the uniform minimax statement would therefore have a converging parameter subsequence contradicting one of the two proofs. This argument permits menus chosen for a limiting parameter when bounding a minimax infimum.

## Additional comparison and triangle consequence

The normalized price \(B_\theta\) is nonincreasing for **every** family. Given \(0<\theta_1<\theta_2\le1\), stretch a feasible calendar by
\[
 a=\frac{\log(1+\theta_2)}{\log(1+\theta_1)}>1 .
\]
The comparison load \(z_1^a\) decays exactly at unit rate in stretched time. At each hit of an edge,
\[
 1+\theta_2 z^a\ge(1+\theta_1 z)^a\qquad(z\ge1).
\]
There is equality at one. The derivative of the difference is at least \(a z^{a-1}[\theta_2-\theta_1(1+\theta_1)^{a-1}]>0\), since the bracket equals \((\theta_2-\theta_1)/(1+\theta_1)\). Initialize the stretched dynamics with these comparison loads at one phase and iterate full periods. The period map is contractive by the exponential decay over a positive period. Its limiting periodic solution dominates the comparison everywhere. The cost per unit time divides by a, proving \(B_{\theta_2}\le B_{\theta_1}\). Continuity covers zero.

For the equal-price triangle the inequality is strict. The optimal cyclic schedule in [THETA.md](THETA.md) has unequal consecutive spacings for each pair. Thus each pair has a hit with pre-hit load strictly above one, since all pre-hit loads equal to one would force constant spacing. The strict comparison at this hit persists through every later hit and decay for \(\theta_2>0\). Finitely many phases imply a common margin, allowing a further small stretch. Strictness versus zero also follows from the cubic.

Use the linear kernel, radius \(r_0=1/4\), \(\delta=1/100\) and normalized \(g_*\) in [KERNEL.md](KERNEL.md). Its triangle averaging argument depends only on symmetry, homogeneity and concavity in prices, valid also at zero. The same equal-gap point attains the triangle maximum for every parameter. Unique-best nontriangles have normalized \(H<0.95\) by that file. For tied leaders, singleton costs are at most \(2\delta\) each by the coordinate sum bound. The only possible nonsingleton minimal edge is the complementary pair at two tied leaders. Its witness has three coordinates at least the common top t. Subtracting the witness sum on the fourth coordinate gives a zero-sum vector of norm at most \(1+\delta\), so \(t\le(1+\delta)/\sqrt{12}\) by squaring when positive. The cheaper of the two gaps is at most \(2t+\delta/2<0.60\). Therefore all tied cases are dominated as well. The triangle has normalized price at least its value \(>0.96\) at one by the stretching comparison. Consequently the global coefficient in (1) is
\[
 r_0 g_*
 \begin{cases}
 2,&\theta=0,\\
 \log(1+\theta)/\log\lambda_\theta,&0<\theta\le1,\quad
 \lambda_\theta>1,\quad\lambda_\theta^3=\lambda_\theta+\theta+\theta^2.
 \end{cases}
\]
This conclusion uses the prior triangle clock and geometric estimates. It concerns fixed K and Q and makes no finite-horizon performance claim.
