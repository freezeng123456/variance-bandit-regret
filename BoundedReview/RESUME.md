# Restarting the sharp policy at a stopping time

## Working brief

Can an alarm at time \(n\) leave just \(C_*(\log\log T-\log\log n)\) of leading exploration cost? In the fixed-\(K,Q\) independent calendar model, the answer is yes if the previous decision covers ordinary play in a short window after the alarm. A fresh first cycle can draw all of its diagnostics inside that window. Older observations need never enter a conditional probability estimate. The sole separate expense is the ordinary play in the window. The decisive check for a target-specific monitor is its cost under *other* truths, including on paths triggering late. The dyadic survival estimates pay for this window, and the pass condition controls the difference between actual and nominal probe prices. This gives the sharp global coefficient together with the local coefficients on any prescribed countable set of targets. A [direct product test](PRODUCT.md) extends the result to all targets.

## Conditional restart lemma

Take the independent exogenous time vectors, common mean \(\nu\), fixed \(K,Q>0\), known cap and horizon of [STRUCTURED](STRUCTURED.md). The upper bound uses only compactness of the known class in the cube. Put
\[
 d=\log\log T,\quad x(n)=\log\log(n\vee 3),\quad
 C(\nu)=R(\Delta(\nu),\mathcal E(\nu)),\qquad C_*=\sup_\nu C(\nu).
\]
Take T sufficiently large. Let \(\sigma\) be a stopping time for the actual past, including the private randomness used by the incumbent, with \(0\le\sigma\le T\). Use \(\sigma=T\) if there is no alarm. Reserve new independent private randomness for the restart. Fix any \(B>0\). At an alarm after slot \(n=\sigma<T\), supply an incumbent decision for ordinary slots among the next \(\lfloor Bn\rfloor\) slots. It suffices to supply one label, or a rule taking values in a given set of labels.

There is a restart policy and a deterministic \(\epsilon_T\to0\) such that, for every admissible law, almost surely,
\[
 \mathbb E_\nu[G_{\rm new}\mid\mathcal F_\sigma]
 \ \le\ C_*[d-x(\sigma)] + \epsilon_T d\,{\bf1}_{\sigma<T}.       \tag{1}
\]
Here \(G_{\rm new}\) counts all realized mean gaps in the suffix **except** the ordinary slots assigned to the incumbent in the first diagnostic window. It includes the diagnostics in that window. Denote the excluded cost by \(G_{\rm bridge}\). For a supplied set with maximal true gap \(a_\sigma\),
\[
 0\le G_{\rm bridge}\le
 {\bf1}_{\sigma<T}\min\{\lfloor B\sigma\rfloor,T-\sigma\}\,a_\sigma . \tag{2}
\]
The bound on the new cost is uniform in n and the history. Along any \(\nu_T\to\nu_0\), \(C_*\) can be replaced by \(C(\nu_0)\), with a remainder uniform in the laws and histories along that sequence. This local version uses the same policy.

A bridge of length proportional to n has no automatic small regret guarantee. Formula (2) is a separate charge. In particular an arbitrary, badly suboptimal action selected on a rare alarm may have large conditional cost.

### Construction

Set \(m_0=\lceil\exp(\exp\sqrt d)\rceil\), \(m=\max\{n,m_0\}\), \(z=\log\log m\), and \(b=\min\{1,B/3\}\). Use the length-L cycles, finite plans, tolerances \(\alpha=d^{-2},\tau=\alpha/8\), slack \(\rho_L>0\), event cap \(M_L\) and mesh step \(\omega_L\) of STRUCTURED. Start the first cycle at z, so every subsequent mesh point has the form \(x=z+j\omega_L\). Write \(t_x=\lfloor\exp(\exp x)\rfloor\), taking \(t_z=m\) exactly. In place of the original three blocks use the next three equal blocks of length \(\lfloor b t_x\rfloor\) starting in slot \(t_x+1\). For fixed \(L,B\) the windows are disjoint for all large T, uniformly in n, since \(t_{x+\omega_L}/t_x\to\infty\) uniformly for \(x\ge\sqrt d\). Truncate at T.

At a cycle start the first block supplies the pilot. The second block supplies scheduled probes at each mesh point up to the first disagreement. On that first disagreement the third block supplies fresh confirmations for every label, and checks cease until the next cycle. Apply a new record only at the end of the third block. Use independent uniform single slots in disjoint subintervals of each used block. All diagnostic decisions ignore ordinary observations.

* If \(n\ge m_0\), supply incumbent ordinary play through the first window. Its length is at most \(Bn\).
* If \(n<m_0\), use a fresh unscaled [fixed-K policy](STRUCTURED_AUDIT.md) on ordinary slots from \(n+1\) through the first window. This charges \(O_{K,Q}(1+\sqrt d)\) to \(G_{\rm new}\) since the window ends by \(4m_0\). No bridge is needed.

After the first window use the normalized ordinary policy on each successive active set, including ordinary slots during subsequent windows, exactly as in STRUCTURED. Incomplete windows never install a record. For upper bounds on event costs one may complete a truncated cycle with deterministic vectors of mean \(\nu\) for times beyond T.

### Independence and cost

On each event \(\{\sigma=n\}\), conditional on \(\mathcal F_\sigma\), future vectors retain the original product law starting at calendar index \(n+1\). Indeed each restriction of an event of \(\mathcal F_\sigma\) to \(\{\sigma=n\}\) belongs to \(\mathcal F_n\), independent of these vectors and the new tape. Their variance sum is at most Q. No conditioning is required on a hypothetical continuation of the old monitor.

For the restart diagnostics, conditional on the pilot, the checks on the no-conflict branch use independent observations in disjoint subintervals. A subinterval at mesh x has length at least \(c_{L,B}t_x\). Averaging Chebyshev bounds an error above \(\tau/64\) by \(C_{L,B}Q/(\tau^2 t_x)\). If a pilot is unsafe, some required set consists entirely of labels with errors in their stored values above \(\tau\). Preserving it through x requires all scheduled checks on that set to pass. For \(y=x+\omega_L\), the left-limit load gives \(\sum e^{u_\ell}\ge(1+\rho_L)e^y\) over those checks. Thus the conditional probability of preserving an unsafe pilot through x times its ensuing usage of at most \(4t_y\) slots is bounded by
\[
 C_{L,B}(1+Q/\tau^2)^{M_L}\exp(-\rho_L e^y).
\]
A triggered confirmation uses \(2r-1\) fresh measurements per label, \(r>3e^L\). Its conditional failure probability times all its possible usage is at most
\[
 C_{L,B}(1+Q/\tau^2)^r\exp(-(r-e^L)e^x).
\]
Summing over \(O_L(1+d)\) mesh points yields \(o_{L,B}(1)\), uniformly in n. An inaccurate pilot beyond \(\tau/4\) or a disagreement on an accurate pilot has probability \(O_{L,B}(Q/(\tau^2 m_0))\) per cycle. Thus confirmation prices, inaccurate-pilot contributions to planned prices and accumulated weight errors \(O_L((1+d)\tau)\) all vanish for fixed L and B.

For ordinary play condition on actual diagnostic choices and used diagnostic observations only. The adaptive diagnostic transcript depends only on those observations and its private randomness. Hence the other slots keep their original independent laws. Hypothetical future checks used to bound survival may occupy ordinary slots on a different branch, so their **values** must be omitted from this conditioning. The normalized fixed-K bound on a safe run is \(C_K\{\alpha(1+d)+\sqrt Q\}\). There are at most two runs per cycle, with each continuing through the next relevant window, and the initial ordinary play is charged separately.

Let \(P_T(\nu)\) be the supremum of the planned rate \(R(\widehat\Delta,\mathcal D(v))\) over the finite pilot net with \(\|v-\nu\|_\infty\le\tau/4\). The compactness argument in STRUCTURED (5) gives \(\sup_\nu P_T(\nu)\le C_*+o(1)\) and \(\limsup P_T(\nu_T)\le C(\nu_0)\) when \(\nu_T\to\nu_0\). The number of cycles started is at most \(1+(d-z)/L\). Including K pilot prices and the rounded initial loads gives, for \(n<T\),
\[
 \mathbb E[G_{\rm new}\mid\mathcal F_\sigma]\le
 \left(1+\frac{d-z}{L}\right)
 \left[(L+1)P_T(\nu)+3K+2C_K\{\alpha(1+d)+\sqrt Q\}\right]
 +O_{K,Q}(1+\sqrt d)+o_{L,B}(1).                              \tag{3}
\]
In particular \(z\ge x(n)\). The all-label grid bounds \(P_T\) uniformly. Choose integer L tending to infinity slowly enough that calendar separation and all fixed-L vanishing bounds hold and \(L=o(d)\). Equation (3) is then at most \(P_T(\nu)[d-x(n)]+o(d)\), proving (1) and its local version. The remainder covers a final partial cycle even when the remaining clock length is tiny.

### Charging a random prefix

If the prefix cost through \(\sigma\), plus (2), has expectation at most \(A\,\mathbb E x(\sigma)+o(d)\), the full cost has expectation at most
\[
 A\,\mathbb E x(\sigma)+C_*\{d-\mathbb E x(\sigma)\}+o(d)
 \ \le\ \max\{A,C_*\}d+o(d).                                    \tag{4}
\]
This uses (1) on the actual stopping history and then total expectation. On paths with no alarm \(x(\sigma)=d\). A separate \(o(1)\) probability of any alarm at a designated truth makes the suffix contribution there \(o(d)\).

## Application to a designated target and to countably many targets

Use [PROFILE](PROFILE.md) and its hypotheses, with target \(\mu\), top set Z, other labels J, target price \(R_\mu\) and fixed lists of rate \(A\le R_\mu+2\epsilon\). The semialgebraic assumption belongs to the local converse. The following upper argument only needs the stated fixed-list estimates. At a completed conflicting epoch \([k,2k)\) set \(\sigma=2k-1\), restart as above, and supply any label of Z on bridge slots. As in PROFILE take dyadic \(N\in[\sqrt d,2\sqrt d)\) and \(D=d^{1/4}\). Write \(H,g,h_i,w_i\) as there. All constants below may depend on the fixed lists.

1. **Ordinary play and bridge.** Each top-label gap is at most \(g+2H\), and each probe gap is at most \(g+2H+w_i+h_i\). Charge \(g+2H\) for every reached slot, including probes. On an alarm the additional bridge contains at most \(2Bk\) slots. Writing \(E_k\) for reaching epoch k, the total expectation of these charges is bounded by
\[
 O(N)+(1+2B)\sum_{k=N,2N,\ldots,\ k\le T} k(g+2H)\Pr(E_k)=o(d).
\]
   Indeed PROFILE's first top check bounds the H sum after the initial epoch by \(O_K(D+Q/D)\). For \(H>C'(\log k)^2/k\) the preceding median test gives \(\Pr(E_k)=O_K(k^{-4})\). Otherwise its fixed-list margin gives \(kg\Pr(E_k)\le k^{-\rho/4}\) for sufficiently large k with \(g>0\). The first epoch costs \(O(N)\). These estimates are uniform over laws and truths. An alarm need not be independent of entering its epoch.

2. **Probe price errors.** The single conflicting or incomplete final epoch contributes at most \(O_{\rm list}(1)\) from the \(h_i\) terms. Every probe of label i in a completed passing epoch k satisfies
\[
 h_i\le(\log k)/\sqrt k+|Y_{ui}-\nu_i|.
\]
   Dominate the sum of the nonnegative right sides by all potential probes of the never-stopping calendar. Each uniform probe in a subinterval of length \(\ge c_{\rm list}k\) has expected absolute error at most \(\sqrt{Q/(c_{\rm list}k)}\). Thus the expected sum over passing epochs is \(O_{\rm list,Q}((1+\log N)/\sqrt N)=o(1)\) by dyadic summation. This domination avoids selection bias from conditioning on a pass.

3. **Nominal prices.** Every executed probe has nominal time at most \(2(\sigma+1)\), including in a truncated epoch. Periodicity and the finite startup loads give the pathwise target price at most \(A x(\sigma)+O_{\rm list}(1)\).

Equation (4) gives uniform risk at most \((C_*+2\epsilon)d+o(d)\) since \(R_\mu\le C(\mu)\le C_*\). At \(\mu\) the existing false-alarm probability is \(o(1)\), so the upper coefficient there is at most \(R_\mu+2\epsilon\). Taking a slow diagonal in \(\epsilon\) proves both upper statements simultaneously. For all-top targets use the same top checks and no probes, setting \(g=0\). If the class satisfies the global lower hypotheses of STRUCTURED and the local lower hypotheses of PROFILE, both leading coefficients are sharp.

For a fixed finite set of distinct targets choose their fixed lists. In slots before N, take one random pilot per label in disjoint nearly equal subintervals and choose the nearest target to the pilot in sup norm. Charge the whole startup at most N. At each included truth selection is correct with probability \(1-o(1)\) uniformly over its laws by the positive minimum separation and averaged Chebyshev. After conditioning on the selected target the future calendar retains its product law, so the uniform bound applies even on the mistaken branch. Taking a diagonal over larger finite truncations of any prescribed countable target set and decreasing list error proves the stated countable extension. The stage thresholds can absorb all finite list constants and separation losses, with a single limiting global upper coefficient.
