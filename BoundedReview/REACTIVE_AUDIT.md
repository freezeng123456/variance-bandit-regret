# Audit of fixed and vanishing excess moment orders

## Working brief

**Question.** Do the ordered load for fixed \(r>1\) and the age condition for \(r_T\to1\) survive an adaptive law concentrating variance on exceptional histories? How large can the difference between their normalized prices be?

**Assumptions.** A public-history kernel, fresh independent learner randomness, bounded rewards with fixed conditional means, fixed \(K,Q>0\), compact semialgebraic mean class inside the cube and a prescribed target. I take the ordinary and minimax moment policy results in MOMENTS as inputs.

**Verdict.** Both proofs survive. The restart proof should explicitly factor the hidden starting history out of the new policy’s private randomization conditional on the virtual transcript. The estimates below also specify precisely which events to charge when alarms are delayed to epoch ends.

**Obstacle.** Fixed-order load repair retains a factor \(\alpha^{2M}\), with \(\alpha=1-1/r\). It cannot justify a uniform lower bound at the transition. The separate argument stopping at the first likelihood crossing works there.

**Decisive test.** For an expensive winner gaining \(g\) and a cheap proxy moving by \(\sqrt g\), the normalized fixed-order price exceeds the endpoint price by \(w\sqrt{6\alpha}+O(w\alpha)\). Thus the square-root comparison is sharp. In the other direction \(R_{\mu,1}\le(\log r)R_{\mu,r}\) for every finite \(r>1\), with the best possible universal factor. A finite class with alternatives changing pairs of labels gives a linear shortfall.

## Scope

I checked [react_profile](REACTIVE_PROFILE.md), [transition_profile](TRANSITION_PROFILE.md) and the supporting lemmas in [expected_profile](EXPECTED_PROFILE.md). The common model is that the conditional law given the public past is a kernel sampled independently of the learner's private randomization. One must retain this interpretation when conditioning on a fixed tape in the converse or adjoining past private coins in the policy proof. The moment cap applies under the interaction. No bound at a particular rare history is assumed. References to the restart policy use [MOMENTS](MOMENTS.md), in particular its fixed-order (4) and its cap-independent minimax policy at supplied orders.

### The common likelihood calculation

For a changed coordinate with mean \(\nu_i\), write \(h=|\nu_i-\mu_i|\), use \(p=(1+h/m_0+h^2/v)^{-1}\) and put the noncopy value at \(\nu_i+p(\nu_i-\mu_i)/(1-p)\). It remains inside the cube and the variance is \(ph^2/(1-p)\le v\). An unchanged coordinate is constant. Private learner memory poses no difficulty since for each fixed tape the deterministic transcript has exactly the specified product probability. If \(E\) is a match through the preceding slot and \(P\) its product on a reference prefix, then
\[
 \mathbb E_{\rm alt}\,[{\bf1}_E P^{-1}]=1 .
\]
The unbounded function on the left is legitimate by nonnegative truncation. This proves the needed moment inequality for each allowance \(c w_uP^{-1/r}\), including \(r=1\). The maximum over coordinates introduces no multiplicity loss, since a common outsider allowance bounds that maximum among outsiders. For fixed order add the deterministic top allowance \(c/t\). For a real checkpoint \(t\), each unit bin of \(\log(t/u)\) has sum of \(1/u\) at most two by integral comparison, so \(\sum_{u\le t}[u(1+\log(t/u))^2]^{-1}<4\). Minkowski gives the cap uniformly in the policy.

### Fixed-order load and repair

* Iteration of \(F(z,q)=\max(z,\alpha z+q)\) takes a maximum over subsequences, with successive reverse weights \(1,\alpha,\ldots\). The total weight is at most \(r\), independently of multiplicity. This proves the uniform perturbation bound, the \(re^{-L}\) tail bound and the infinite-past limit. For \(b\ge a\), \(F(b,q)-F(a,q)\ge\alpha(b-a)\) even across a branch switch. It is this last inequality that permits repair through an ordered cluster.
* The profile witness can be required at all large integer checkpoints. Rescaling a realizing \(u\) to \(u^{1-\epsilon}\) enforces \(H\le1/t\) and leaves strict slack in the relaxed growth and movement exponents. Choose interior rational exponents for all nontrivial constraints. Semialgebraic projection onto \(t>1\) then contains a final interval. The net is fixed before taking the horizon limit. The top cost in negative log likelihood is at most \(t(H/m_0+tH^2/c)=O(1)\). Each outsider costs at most the stated ordered update plus \(O(1+\log\log(et))\).
* At a mesh point the failure event on a low-cost tape forces conditional matched gap at least a constant times \(t^\eta\) in the prefix inequality. Thus the fixed net and \(O_h(d)\) starts give simultaneous success except on probability \(O_h(d^2\exp(-\eta e^{\sqrt d}+O(1)))\). The \(O(d)\) outsider terms yield uniform normalized error \(O(d(1+d)e^{-\sqrt d})\). Using \(u\vee2\) only increases the upper load for \(u=1\). At any point after a mesh start and through the next start's left limit, use the earlier **inclusive** load, losing at most \(rh\) from changing the checkpoint. This convention also covers \(d-\) even when an event occurs at \(d\). Moving earlier events to the left endpoint in order and repeating gives the seam from the previous copy.
* In a bin that is neither dense nor the cyclic successor of a dense bin the recent interval \([x-\delta,x)\) contains at most \(2M\) events, also when \(x\) is the right endpoint. For \(\gamma=1-a\ge\gamma_0\), use the load strictly before \(x-\delta\), priced at \(x\). It is at least \(\gamma-\zeta-r\delta\). For each such old event the compressed \(q'\ge e^{\epsilon\delta}q\) since \(\beta_i\ge0\). Homogeneity and monotonicity give the same multiplicative improvement to the old partial load. The subsequent maps retain an absolute improvement at least \(\alpha^{2M}(e^{\epsilon\delta}-1)\gamma_0/2\). Choose the mesh deficit smaller **after** fixing \(M,\gamma_0,\epsilon,r\). Compressed marked bins have length at most two, so two unit constructions suffice, starting at their left endpoints. A sparse grid protects the remaining profiles because each has a zero-exponent label. The added cost divided by \(d\) is \(O_{K,r,C}(1/M+1/\log(1/\gamma_0)+1/d)\). No estimate here is uniform as \(r\downarrow1\).
* A fixed periodic list has a positive cyclic separation between distinct clusters, counting a whole period for a single cluster. Compression strengthens the inequality at every pre-cluster limit and decay between clusters extends the gain to all phases. A grid supplies a fixed floor even as the required load tends to zero. Convergence of exponent tuples then transfers the margin at the same phases, since changing all exponents by \(\eta\) costs at most \(2r\eta\). For \(a_n>1\) the winner moves by at least \(w_{\min}\), so its grid event suffices for the positive floor. Zero movement is always interpreted with the clipped exponent one.

### Delayed alarms, top tests and adaptive probing

In the fixed-order recursion define \(A_j\) as entry into the scheduled interval while monitoring, with every earlier probe performed and passed, including those already observed in the same epoch. It is known at interval start. Conflicts can still be acted on only at epoch end. For the transition bound one may instead use the larger event of monitoring at the start of epoch \(k\). In either case let \(p=\Pr(A_j)\). Write \(b_j\) for the slot marking hazard and \(V_j\) for the actual maximum variance sum in that deterministic interval, including slots on histories no longer under monitoring. Whenever the true shift exceeds twice the reading tolerance,
\[
 \begin{aligned}
 \Pr(A_j,\ \text{probe performed and passed})
 &\le 4h_i^{-2}\sum_{u\in j}
     \mathbb E[{\bf1}_{A_j}{\bf1}_{\{\text{probe at }u\}}(Y_{ui}-\nu_i)^2]\\
 &\le 4b_j h_i^{-2}\mathbb E[{\bf1}_{A_j}V_j]
 \le 4 b_j h_i^{-2}p^\alpha\|V_j\|_r .
 \end{aligned}
\]
Here the current mark is fresh conditional on the slot past and its probability is at most \(b_j\), including the event that no earlier mark occurred. For \(r=1\) use the factor one. No conditioning on eventual survival is permissible. In the fixed-order recursion the next entry event is a subset of this successful event, including for the terminal checkpoint. If \(h_i\le2\log k/\sqrt k\) the positive part of the claimed input is at most \(O(1+\log\log k)\) because \(e^s\le\log(2k)\) in the assigned epoch. Use the *moved* \(s\) for startup events. Each map is nonexpansive in its state, so the total unnormalized error is \(O_{\rm list,Q}((1+\log\log n)^2)\) uniformly in the truth. It is absorbed by any fixed positive margin times \(\log n\).

For any top label attaining \(H>0\) and sign \(\sigma\), on selected slots the factor \((1-\sigma(Y-b)/2)/(1-H/2)\) has conditional expectation one even after action selection. Its product, with unit factors elsewhere, is a nonnegative martingale from epoch entry. For \(z\in[-1/2,1/2]\), \(\log(1-z)+z+z^2\ge0\), by its derivative \(z(1-2z)/(1-z)\). The log on passing therefore exceeds \(n_jH/2-3D/4\), where \(n_j\) is that top label's observed count, at least a fixed fraction of the previous complete epoch length. This yields the stated exponential reach estimate without conditioning on any variance spend. The geometric sum up to \(nH=O(D)\) is \(O(D)\), and the remaining exponential tail costs \(O(1)\). At the target, stopped signed sums have total second moments at most \(Q\) by orthogonality and selected quadratic sums have total expectation at most \(Q\). Only complete epochs can alarm. The first epoch and final partial epoch need no unproved testing guarantee, since the former is paid directly and the latter uses the preceding complete epoch.

### Forgetting the hidden history at a restart

For fixed \(r>1\), (4) in MOMENTS gives \(O_{K,r,Q}(P(1+d)+1)\) directly. For \(r_T\to1\), the dilution argument in transition_profile is valid. One useful explicit justification follows. Before the fresh run sample the hidden branch and, on the real branch, a starting history from its law conditional on the first alarm. Pad the remaining length with deterministic own-mean vectors. The new policy uses the same nominal \(T,r_T\) in all branches and independent coins. Given a virtual transcript, its joint likelihood factors into the new policy's action mechanism given its coins and a product of the hidden branch's observation kernels given the recorded public actions. Thus the hidden posterior depends on the new policy's coins only through the public transcript. Equivalently this conditional independence follows by induction, adjoining an action with a fresh coin and then an observation whose kernel depends only on the hidden branch and public record. The posterior mixture defines an admissible public-history kernel, even for policies retaining private memory.

Agreement of component means eliminates the between-component variance. The virtual maximum variance is bounded by \(\mathbb E[v_j^*\mid\mathcal G_{j-1}]\). For \(s=r/(r-1)\), testing the sum against nonnegative \(Z\) of unit \(s\)-norm and conditioning gives the bound
\[
 \mathbb E\!\left[\left(\max_{0\le j\le T}\mathbb E[Z\mid\mathcal G_j]\right)
                 \sum_j v_j^*\right]\le r\left\|\sum_j v_j^*\right\|_r .
\]
The first crossing and integration in the draft give exactly \(s/(s-1)=r\). The tower property suffices at one. With \(b'=\max(P,\epsilon)\) the hidden norm is at most \(Q/(b')^{1/r}\), so a fixed cap \(2Q/\epsilon\) works for all sufficiently large horizons. The new run has nonnegative padding regret and dominates the actual unconditional suffix cost divided by \(b'\). Apply the cap-independent policy guarantee first at fixed \(\epsilon\), then let \(\epsilon\downarrow0\). This proves the stated uniform additive \(o(M)\), including when \(P\to0\).

### The transition clock and the endpoint lemmas

* The profile cone follows by changing the real scale \(L\) to \(L^{1/c}\). The witness projection remains valid for every fixed finite clip, including coordinates with infinite limiting exponent. For the power bound on distance to the exact-top slice, compactness gives a maximum \(f(z)\to0\) over \(H\le z\). Its semialgebraic graph has empty interior. In a finite sign description at least one nonzero polynomial vanishes at each graph point, since otherwise a whole neighborhood would have the same membership. Multiplying and removing powers of \(z\) yields a relation \(P(z,f(z))=0\) for \(z>0\) with \(P(0,y)\not\equiv0\). Its finite order of vanishing at zero gives the claimed power. These steps also apply to isolated targets and lower-dimensional slices.
* With \(z=\alpha L/d\), \(M\ge\log(1+L/d)\) by concavity and \(\log(1+\alpha)\le\alpha\), while \(M\le(1+o(1))L/d\). If \(\log(1+z)\le\sqrt d\), the factor \(\log(1+z)/z\) is between \(e^{-\sqrt d}\) and one, so \(m=d+O(\sqrt d+\log d)\). Otherwise replacing \(d\) by \(m\) changes the log numerator by at most \(O(\log d)\). In both cases \(x(T)\sim M\), and at \(\alpha=0\) this is just \(d/m\to1\). In particular \(m\to\infty,\ m^2=o(L)\). For all \(n\ge n_0\), \(D_n/\ell_n\le1/m+\alpha\), which is enough for the power bound to preserve all limiting exponents when \(\gamma_n\le P\).
* In the converse one needs an expected \(o(M)\) count of bad starts, not simultaneous success. The real checkpoint has at least \(t/3\) top observations on low-cost tapes for all large horizons. Thus failure probability is \(O(e^{-\eta D_t})\) per net point. The rightmost offending interval argument discards \(O_\eta(M/m)\) starts because selected closed intervals are disjoint and cost more than \(\eta m(1+x-y)/C_0\) events each. Up to and including the first crossing of \(\ell_t\), the incoming state satisfies \(\alpha S\le D_t-m\). At a successful start the truncated output still reaches the threshold. The all-additive branch is too small since \(\ell_t/D_t\ge\phi_\alpha(4(A+3))\to4(A+3)\) at the lower boundary. For the other branch the count error and the logarithmic weight loss are each at most \(\eta(D_t+\Delta)\). Substitution gives \((1-2\eta)\Delta/D_t+2\bar\beta_i\le1+\gamma+6\eta\) with the correct signs. Inverting the clock adds \(O_A(\alpha)\) at bounded \(\Delta/D_t\). The net transfer and mesh width add at most \(4\eta\), and division by \(1-2\eta\) costs at most \(8(A+1)\eta\) using \(\Delta/D_t\le4(A+1)\). The stated strict choice of \(\eta\) suffices. A binding clip at \(B=2A+3\) is impossible. Compression requires scaling **both** exponents by \(1+\delta\) before dividing the age inequality. The grid for larger \(\gamma\) needs only a zero-exponent label.
* In the direct bound each \(n>n_0\) has a witnessing previous event at the same phase as in the exponent-limit argument, with \(x(n)-s,\beta_{i,n}\le P+2\). Infinite limiting exponents cannot witness this bounded constraint. Shifting the latest earlier event to \(x(n_0)\) only decreases its age. Consequently \(\ell_k=\ell_n-O_P(D_n)\) and \(h_i>2m/\sqrt k\) uniformly. For \(g>0\), \(p_k\le W/(kg)\) holds for every scheduled epoch. Substitution into the probe estimate gives the exponent
\[
 \Delta-\alpha\ell_k-(1-\alpha)\gamma_nD_n+2\beta_{i,n}D_n
 \le m-\epsilon D_n/4+\alpha\Delta+\log2
 \le m-\epsilon D_n/8+O(1).
\]
For a fixed assigned probe, its single probability bound is common to all assigned \(n\). Summing their dyadic sizes costs at most twice the largest. Apply this exponent inequality only at that largest \(n\). Disjointness gives \(\sum q_j^r\le Q^r\) and \(\sum q_j\le O_{\rm list}(M^\alpha)Q\). On the large-\(W\) branch,
\[
 (W/M)^{1-\alpha}\le C_{\rm list,Q}m M^{-\epsilon/8+2\alpha}=o(1).
\]
The other branch costs \(O_{\rm list,Q}(m^6+m^3+1)=o(M)\). At \(\alpha=0\) the same inequality uses the constant one instead of \(p_k^\alpha\). For a sequence of lists fix a stage before sending the horizon to infinity. Its overhead terms can be made arbitrarily small, while the only leading count is bounded by the list price divided by \(w_{\min}\). No simultaneous bound on a sequence of shrinking margins is needed.

### Deterministic comparison in the draft

In the fixed-to-endpoint direction the previous state is at most \(r\), so a positive threshold \(1-a-\alpha r\) forces some input at least that large. A bounded recent interval contains all possible witnesses, justifying passage from finite truncations. The clipping cannot bind there. Scaling by \([1-\alpha r(P+1)]/(\alpha r)\) gives the claimed age inequality. The reverse scaling \(L=t^{\alpha c}\) is correct. At \(a<\alpha P\) projection changes coordinates by at most \(t^{-\lambda+o(1)}\), and the witnessing projected exponent is below \(\lambda\), so it agrees with the original one. A zero-exponent grid occurrence strictly before the selected event supplies the prior state \(c\), even if several labels coincide in the cluster. This verifies both sides with \(P=\alpha^{-1/2}\). The next two sections sharpen the result.

## A sharp square-root gap from a cheap proxy

Let \(b=1/2,\ w=1/16\), and take the compact connected semialgebraic class
\[
 \begin{split}
 &\{(b,b-u,b-w):0\le u\le4w\}\\
 &\hspace{1cm}\cup\{(b,b+v^2,b-w+v):0\le v\le w/2\},
 \qquad \mu=(b,b-4w,b-w).
 \end{split}
\]
Write A for the outsider of price \(4w\) and B for the outsider of price \(w\). Every strict improvement has \(g=v^2,\ h_A=4w+g,\ h_B=\sqrt g\). The endpoint profiles are exactly \((\gamma,0,\gamma/2)\) for \(\gamma\ge0\). At \(\gamma=0\) each unit interval must contain an event, and B alone every unit meets every constraint. Hence \(R_{\mu,1}=w\). The fixed-order profiles are exactly \((a,0,a/2)\) for \(0\le a\le1\). I obtain
\[
 \boxed{\displaystyle
    \frac{\alpha R_{\mu,r}}{w}=1+\sqrt{6\alpha}+O(\alpha)
    \qquad (\alpha=1-1/r\downarrow0).}
 \tag{A}
\]
The same expansion holds with \(\log(1+\alpha)\) in place of the normalizing \(\alpha\). This is a statement about the deterministic prices, with the horizon limit taken at each fixed order.

### Lower bound on event density

At a pre-event checkpoint \(x\) let \(y=y(x)\) be the age of the latest A, infinite if absent. Let \(z\) be the age of the latest event of either type. For small \(\alpha>0\) set
\[
 u=\alpha r<1,\qquad
 v(y)=\min\{1,e^{-y}/(1-u)\},\qquad
 D(y)=-\log(1-u v(y)).
\]
I claim \(z\le D(y)\). At \(a=0\) all inputs are at most \(e^{-z}\). The load cannot exceed \(u+e^{-z}\), giving the claim for \(v(y)=1\). Otherwise choose any \(t\in(v(y),1]\) and use the profile with \(a=1-t\). Every A input is at most \(e^{-y}<(1-u)t\) and every B input is at most \(t\). All intermediate states for this checkpoint are at most \(rt\), so no A update's second branch reaches \(t\). A B input of at least \((1-u)t\) is necessary. In fact the output is bounded by the supremum of all second branches and zero, and a positive input threshold can be met only in a finite recent interval. Thus \(e^{-z}-a\ge(1-u)t\), or \(e^{-z}\ge1-ut\). Letting \(t\downarrow v(y)\) proves the claim. With no A this would force \(z=0\), impossible for a locally finite periodic list.

Write \(L\) for the period, \(N\) for all events with multiplicities and \(N_A\ge1\) for the A count. Along any gap ending at the next distinct event time, \(y\) increases up to that endpoint's left limit. Since \(D\) is nonincreasing, the gap length is at most \(D(y)\) at **every** interior point, by applying the claim at its end. Therefore
\[
 N\ge\int_0^L\frac{dx}{D(y(x))},\qquad
 \frac{\alpha}{D(y)}
 \ge \frac{\alpha}{uv(y)}-\alpha
 \ge (1-2\alpha)e^y-\alpha .
\]
Here \(-\log(1-s)\le s/(1-s)\) and \((1-u)/r=1-2\alpha\). If the successive A gaps have lengths \(l_j\), including any zeros, then
\[
 \frac1L\int_0^L e^{y(x)}\,dx
 =\frac1L\sum_j(e^{l_j}-1)
 \ge 1+\frac{L}{2N_A}.
\]
With \(f=N_A/L\), every list consequently pays
\[
 \frac{\alpha(N+3N_A)}L
 \ge 1-3\alpha+\frac{1-2\alpha}{2f}+3\alpha f
 \ge 1-3\alpha+\sqrt{6\alpha(1-2\alpha)} .
\]

### Matching periodic construction

Take \(h=\alpha(1-6\alpha)\), \(n=\lceil\sqrt{6/\alpha}\rceil\), and \(y_j=\log(1+jh)\) for \(0\le j\le n\). Use period \(L=y_n\), place A at zero and B at every \(y_j\) with \(1\le j<n\). For sufficiently small \(\alpha\), \(L<\log 2\). In the gap ending at \(y_j\),
\[
 z\le y_j-y_{j-1}=-\log(1-h e^{-y_j})
 \le \alpha(1-5\alpha)e^{-y_j}
 \le \alpha(e^{-y}-2\alpha)
\]
for every checkpoint through that endpoint's left limit. The middle bound follows from \(h/(1-h)\le\alpha(1-5\alpha)\). In particular every gap is at most \(\alpha\). For any profile, if \(1-a\le e^{-y}\), A alone supplies the required load. Otherwise the event immediately preceding the latest one has age at most \(2\alpha\) and contributes at least \(e^{-2\alpha}-a>e^{-y}-2\alpha\). Applying the second branch at the latest event gives at least
\[
       e^{-z}-a+\alpha(e^{-y}-2\alpha)\ \ge\ 1-a .
\]
This covers the first gap after A and the seam as well. The normalized price is
\[
 \frac{\alpha(n+3)}{\log(1+n h)}
 =1+\frac3n+\frac{n\alpha}{2}+O(\alpha)
 =1+\sqrt{6\alpha}+O(\alpha).
\]
This proves (A). More generally with price \((1+c)w\) for A, \(c>0\) fixed and both means interior, replacing \(3\) by \(c\) and \(6\) in the choice of \(n\) by \(2c\) gives coefficient \(\sqrt{2c}\). The hazard and the stochastic policy do not enter this calculation.

## A universal comparison in the reverse direction

For the scheduling prices, every finite \(r>1\) satisfies
\[
 \boxed{\qquad R_{\mu,1}\le (\log r)R_{\mu,r}.\qquad}             \tag{B}
\]
This is independent of the semialgebraic assumption. In particular
\(\alpha R_{\mu,r}\ge (1-\alpha/2+O(\alpha^2))R_{\mu,1}\).

Fix any endpoint profile \((\gamma,\beta)\), and put
\[
 \sigma=\frac{\alpha}{1+\alpha\gamma},\qquad
 a=\sigma\gamma,\qquad
 \beta'_i=\min\{1,\sigma\beta_i\}.
\]
Using the realizing exact-top alternatives on scale \(t=L^{1/\sigma}\) shows that \((a,\beta')\) is a fixed-order profile. Its required load is \(1-a=1/(1+\alpha\gamma)\). At every checkpoint of a feasible fixed-order list some event with age \(y>0\) satisfies
\[
                 e^{-y}-2\beta_i'\ge\frac{1-\alpha}{1+\alpha\gamma}.
\]
Indeed each load is bounded above by \(r\) times the supremum of the positive input parts. A positive supremum is attained since inputs at very large ages are bounded above by \(e^{-y}\) and the list is locally finite. In particular clipping cannot bind. Write \(t_i=1+\gamma-2\beta_i\). The inequality gives \(e^{-y}\ge 1-\sigma t_i\), forcing \(0<t_i\le1+\gamma\).

On this entire interval convexity gives \(e^{-(\log r)t_i}\le1-\sigma t_i\). The two sides agree at zero, and at \(1+\gamma\) the claim is
\[
 (1-\alpha)^{1+\gamma}\le \frac{1-\alpha}{1+\alpha\gamma},
\]
which follows from \((1-\alpha)^\gamma\le e^{-\alpha\gamma}\le(1+\alpha\gamma)^{-1}\). Therefore \(y\le(\log r)t_i\). Dividing all times and the period of the list by \(\log r\) gives endpoint coverage everywhere at cost rate multiplied by \(\log r\). Taking infima proves (B), without a truncation in \(\gamma\) or an extra grid.

### Sharpness of the factor for each fixed order

For every fixed \(1<r<\infty\),
\[
      \sup_{\mathcal M,\mu,K:\ R_{\mu,r}>0}
           \frac{R_{\mu,1}}{R_{\mu,r}}=\log r .                    \tag{D}
\]
Here each class can be finite, with finite \(K\) allowed to vary across examples. To prove the lower bound choose \(0<y<\log r\), then choose an integer \(k\ge2\) such that \(\sum_{i=0}^{k-1}\alpha^i>e^y\). Use one top label of mean \(b=1/2\) and \(m+k-1\) outsiders of common target mean \(b-w\), say \(w=1/8\). For each \(k\)-subset of outsiders include a single alternative raising exactly that subset to \(b+w\). These alternatives and the target are the entire class.

Endpoint coverage requires a hit of every subset in each interval \([x-1,x)\), so at least \(m\) distinct labels must occur there. Integrating over a period gives \(R_{\mu,1}\ge mw\), attained by any \(m\) labels repeated at unit intervals. At fixed order each constraint has \(a=0\), exponent zero on the subset and one elsewhere. Cycle through all outsiders at spacing \(\delta=y/m\). At every checkpoint, the \((i+1)\)-st most recent hit of a particular subset has age at most \((m+i)\delta\), for \(0\le i<k\). Indeed the last \(m+i\) events have distinct labels, of which at most \(m-1\) miss the subset. Hence its ordered load is at least
\[
       e^{-y}\sum_{i=0}^{k-1}\alpha^i e^{-i\delta}>1
\]
for all sufficiently large \(m\). The constructed rate is \(w/\delta=mw/y\), giving \(R_{\mu,1}/R_{\mu,r}\ge y\). Let \(y\uparrow\log r\) and apply (B). This establishes (D) by a family of finite deterministic examples. It requires no statistical limit uniform in \(K\).

### A fixed class with a linear shortfall

Take \(k=2\) and fix \(m\ge3\) in the preceding construction. Then
\[
   \frac{\alpha R_{\mu,r}}{mw}
     =1-\left(\frac12-\frac1m\right)\alpha+O_m(\alpha^2).
 \tag{E}
\]
For necessity number all outsider events periodically in order as \(t_j\), with \(N\) events per period \(L\) and ties allowed. At \(t_j-\) some pair misses the preceding \(m-1\) indexed events, since there are \(m+1\) outsiders. Its latest two strictly preceding hits have ages at least \(u_j=t_j-t_{j-m}\) and \(u_j+g_j=t_j-t_{j-m-1}\), respectively. Tied events at the checkpoint are excluded, which can only increase these ages. The earlier tail has load at most \(r\), and the positive hit inputs are always retained by the recursion because they increase with event time and the old load is at most \(r\) times the current input. Therefore
\[
     1\le e^{-u_j}(1+\alpha e^{-g_j})+\alpha^2 r .
\]
This first gives \(u_j=O(\alpha)\) and \(g_j\le u_{j-m}=O(\alpha)\) uniformly. Then
\[
 u_j\le\log(1+\alpha e^{-g_j})-\log(1-\alpha^2r)
     =\alpha+\alpha^2/2-\alpha g_j+O(\alpha^3).
\]
Summing over \(j\) gives \(\sum u_j=mL,\ \sum g_j=L\). Thus \((m+\alpha)L\le N(\alpha+\alpha^2/2+O(\alpha^3))\), proving the required lower estimate after division.

For sufficiency cycle all \(m+1\) outsiders at spacing \(B/m\), where \(B>0\) is the unique root
\[
 e^{-B}\left[1+\alpha e^{-B/m}+\alpha^2 e^{-(m+1)B/m}\right]=1 .
\]
Existence and uniqueness follow by strict decrease from a value above one to zero. The first two hit ages of every pair are at most \(B,(m+1)B/m\), respectively. The third age equals the first plus the period, hence is at most \(B+(m+1)B/m\). The three hits alone meet the constraint. The root satisfies \(B\le\log(1+\alpha+\alpha^2)=O(\alpha)\), so taking logs and expanding gives
\[
 B=\alpha+\alpha^2/2-\alpha B/m+O_m(\alpha^3)
   =\alpha+(1/2-1/m)\alpha^2+O_m(\alpha^3).
\]
The normalized cost \(\alpha/B\) matches the lower estimate. Equations (A) and (E) show that either sign of the difference is possible even in fixed finite dimension, with genuinely different powers of \(\alpha\).

## Additional simplification of the semialgebraic endpoint constraints

For every class under review there is a finite \(\Gamma=\Gamma_{\mathcal M,\mu}\) such that the endpoint age condition for profiles with \(\gamma\le\Gamma\) implies it for **all** profiles. The proof uses only the semialgebraic projection property already invoked by the endpoint theorem.

### A bounded family of dominating constraints

For an endpoint profile put \(z_i=\gamma-2\beta_i\), possibly \(-\infty\). Coverage means that some label has age at most \(1+z_i\). It suffices to find another profile with \(\gamma'\le\Gamma\) and
\[
              z_i'=\gamma'-2\beta_i'\le y_i:=\max(z_i,-2)
              \qquad(i\in J).
 \tag{C}
\]
In fact a label with \(y_i=-2\) cannot certify the new profile, and for the other labels its age requirement implies the original one.

For each subset \(I\subseteq J\), including the empty subset, and \(s_i>0\) define
\[
 F_I(s)=\max\big\{g:\nu\in\mathcal M,\ H=0,\
                         h_i^2\le s_i g\ \ (i\in I)\big\}.
\]
The target makes the feasible compact set nonempty. The graph is semialgebraic, so the graph argument used in the distance lemma gives a nonzero polynomial relation \(P_I(s,F_I(s))=0\). Divide out any common power of the last variable, preserving the relation wherever \(F_I>0\), to obtain a nonzero constant coefficient polynomial \(P_{I,0}(s)\). Choose one integer \(D\ge1\) bounding all degrees for the finitely many subsets.

Suppose \(y_i\in[-2,C]\) on \(I\), with \(C\ge1\), and \(0<\epsilon<1\). Choose \(b_i\in(y_i,y_i+\epsilon)\) avoiding the finite hyperplanes where distinct monomials of \(P_{I,0}\) have identical exponents upon substituting \(s_i=L^{b_i}\). For empty \(I\) no choice is needed. Along any realizing sequence of the original profile, the ratio \(h_i^2/g\) has log exponent \(z_i\le y_i\), so \(F_I(L^b)>0\) eventually along that sequence. For large \(L\) the unique leading monomial gives
\[
 |P_{I,0}(L^b)|\ge c L^{-2D},\qquad
 |P_{I,k}(L^b)|\le C' L^{(C+1)D}\quad(k\ge1),
\]
where \(P_{I,k}\) are the coefficients in the final variable. Since \(0<F_I\le1\), the relation forces \(F_I(L^b)\ge c' L^{-(C+3)D}\) there. This exponent bound is independent of the choice of \(b\) and of \(\epsilon\). Only the threshold for \(L\) can depend on these choices.

Now set \(C_0=1,\ C_{j+1}=(C_j+3)D+2\) for \(0\le j\le |J|\). Among the \(|J|+1\) disjoint intervals \((C_j,C_{j+1}]\) at least one contains none of the \(y_i\). Use that \(j\) and \(I=\{i:y_i\le C_j\}\). For sufficiently large realizing \(L\), a maximizer in \(F_I\) has \(g\ge L^{-C_{j+1}}\), and outside \(I\) the missing constraints hold automatically since \(h_i^2/g\le L^{C_{j+1}}<L^{y_i}\). Taking \(\epsilon\downarrow0\) and choosing a sufficiently large realizing \(L\) at each step, then extracting a convergent exponent subsequence, gives (C) with \(\Gamma=C_{|J|+1}\). The empty endpoint family is trivial.

Consequently one may cap all ages at \(\Gamma+2\) in the deterministic feasibility test and ignore profiles with \(\gamma>\Gamma\). No age greater than \(1+\Gamma\) can witness any of the retained constraints. This does not replace the rare-history control in the policy proof. The coefficient \(\Gamma\) from projection is existential and need not be numerically useful.
