# One policy for all local profiles

## Working brief

Can a single policy attain every pointwise price while keeping the sharp global coefficient? Use the fixed-\(K,Q\) independent calendar model and the target profiles of [PROFILE](PROFILE.md). A pilot only prices schedules and identifies the candidate top set. Each schedule then faces an observable test of every mean under which its active labels are costly. The product in this test has small expectation at the actual truth. On a schedule with strict profile margin at that truth, measurements force the product to be large at every dangerous alternative, so false rejections vanish. Failed schedules can be replaced in increasing price order. The obstacle is charging the first epoch after a switch. Keeping one top set lets the preceding survival estimate pay for that epoch. The final [conditional restart](RESUME.md) pays only for the unused clock. This gives simultaneous pointwise adaptation, subject to the stated model and the lower bound hypotheses for sharpness.

## Claim and dependencies

Use a nonempty known compact class \(\mathcal M\subset[0,1]^K\). Rewards have common mean \(\nu\in\mathcal M\), are exogenous and independent over calendar time, and the supplied cap on summed maximum variances is fixed \(0<Q<\infty\). K is fixed. Define \(C_*\) by the weak-witness supremum in [STRUCTURED](STRUCTURED.md), and \(R_\mu\) by the profile schedule in PROFILE. Set \(d=\log\log T\). There is one sequence of policies, independent of any designated target, satisfying
\[
 \sup_{\nu,\text{laws}}\mathbb E G_T\le C_*d+o(d),\qquad
 \forall\mu\in\mathcal M,\quad
 \sup_{\text{laws at }\mu}\mathbb E G_T\le R_\mu d+o_\mu(d).
\]
Here \(G_T\) is cumulative gap. The first conclusion is sharp under the lower hypotheses of STRUCTURED, and the second under those of PROFILE. In particular the two apply together for compact convex semialgebraic classes inside the open cube with a relative-interior constant. The upper argument needs only compactness, \(R_\mu\le C_*\), the fixed-list margin from PROFILE, and the restart lemma. The construction is asymptotic with potentially expensive feasibility tests. If \(C_*=0\) the global policy suffices.

### Fixed schedules

For a nonempty proper subset \(Z\) of labels enumerate all finite periodic schedules on its complement J with rational periods and rational phases in the period, including repeated or absent events. Pair each with every rational \(\rho\in(0,1)\). The price at any vector v is
\[
 c_v(S)=P^{-1}\sum_{p\ \mathrm{in\ one\ period}}(\max_j v_j-v_{i_p}),
\]
with P the period and \(i_p\) the event label. Denote the event frequency by \(f(S)\).

For any fixed target \(\mu\) with top set Z, \(b=\mu_*\) and \(R_\mu<C_*\), given any \(\epsilon>0\) with \(R_\mu+\epsilon<C_*\), the enumeration contains a pair \(S,\rho\) of price \(<R_\mu+\epsilon\) with the following property. Write
\[
 H=\max_{i\in Z}|\nu_i-b|,\quad
 g=(\max_{j\in J}\nu_j-b)_+,\qquad h_i=|\nu_i-\mu_i|.
\]
For every sufficiently large dyadic n, for all \(\nu\in\mathcal M\) with \(H\le 10(\log n)^2/n,\ g>0\), the full periodic list obeys
\[
 \sum_{s_p<\log\log n}[\exp(s_p)+2\log h_{i_p}]_+
       \ \ge\ [\log(ng)]_++ 2\rho\log n .                         \tag{1}
\]
Use zero for a term with \(h_i=0\).

Indeed take a near-optimal list and add a low-rate periodic grid on each label, with a common period. Some label has zero profile exponent in every profile. The additional grid gives a strictly positive margin. Compress all times by a common factor just below one to make the period rational. An old normalized contribution \(r=e^{s-x}\) changes to \(r^a\ge r\) under compression by a. Move each phase earlier by less than \(\delta\) to make it rational. At the same evaluation time the load loss is at most \(\delta\sup_x\sum_{s_p\le x}e^{s_p-x}\), finite for this list. Preserve margin and price by taking the changes small. The uniformity argument of PROFILE §3 then gives (1), choosing \(\rho\) sufficiently small. Explicitly, a violating sequence with \(g\ge1/n\) gives subsequential exponents in the defining profile, and the list's modulus in the clipped exponents is \(O_S(r(1+\log(1/r)))\). If \(0<g<1/n\), an outsider j satisfies \(h_j\ge b-\mu_j>0\), so the extra grid gives (1) on its own. The latter argument includes the case of an empty profile family.

When activating a list at dyadic a, assign each event to the dyadic epoch containing its nominal time \(u_p=\exp(\exp s_p)\). Replace all nominal times before a for each label by the ceiling of their total untruncated load at \(\log\log a\) in extra probes of that label at nominal time a. For every later epoch boundary n, these replacements preserve the lower bound (1) over the **finite** prefix with nominal times \(u_p<n\). Indeed for old mass fraction \(r=\log u_p/\log a\le1\) and \(c\ge0\), \([r\log a-c]_+\le r[\log a-c]_+\). For fixed S the number per epoch is \(O_S(1)\) and the number through n is \(O_S(1+\log\log n)\), uniformly in the activation time. The nominal price between activation a and termination after a completed epoch ending at \(n-1\) is at most \(c_\nu(S)(\log\log n-\log\log a)+O_S(1)\). Ending on a partial epoch changes this by at most \(O_S(1)\). These follow from periodicity and the bounded startup load.

## Policy

Fix a finite stage first, taking a finite prefix of each enumeration. Let N be dyadic in \([\sqrt d,2\sqrt d)\), \(D=d^{1/4}\), and \(\eta=N^{-1/4}\).

* Before N, estimate each label once at an independent random slot in its own nearly equal subinterval. Play arbitrarily elsewhere. With pilot v take \(Z=\{i:\max_j v_j-v_i\le3\eta\}\). If Z contains every label use the general restart at \(N-1\) (before its bridge threshold). At a fixed all-top truth all policies cost zero.
* For the selected Z, sort the finite pairs by increasing \(c_v(S)\), using deterministic ties, and discard pairs with \(c_v(S)>C_*\). If none remain restart at \(N-1\). Start the first retained pair at N. On a rejection begin the next pair at the next dyadic epoch, with initial loads as above and a new empty measurement record. After exhausting the retained pairs use [the restart lemma](RESUME.md) at the rejection time, with \(B=1\) and any label of Z for the bridge. All activated pairs share Z.
* In each epoch \([k,2k)\), assign the probes of the current list to independent uniform slots of disjoint nearly equal subintervals. Cycle through Z on ordinary slots. For each \(i\in Z\) compute the epoch mean \(A_i\) and the median \(B_i\) of an odd number in \([10\log k,10\log k+3]\) of nearly equally sized group means among its ordered observations. For fixed stage and large T these groups exist and each label of Z gets at least \(c_K k\) observations. Execute only the available prefix of a final incomplete epoch and skip its rejection test.
* At the end of a complete epoch put \(n=2k\) and \(\Gamma(\theta)=\max_{i\in Z}(\theta_*-\theta_i)\). Continue if **every** \(\theta\in\mathcal M\) satisfying
\[
 n\Gamma(\theta)>32D,\qquad
 \max_{i\in Z}|A_i-\theta_i|<\Gamma(\theta)/8,\qquad
 \max_{i\in Z}|B_i-\theta_i|< 4(\log n)^2/n                       \tag{2}
\]
  satisfies
\[
 \prod_{p:\,a\le u_p<n}
       \max\{1,u_p |Y_p-\theta_{i_p}|^2\}
       \ \ge\ n^\rho \max\{1,n\Gamma(\theta)\}.                    \tag{3}
\]
  The product uses only actual probes \(Y_p\) of this pair since activation a, including its startup probes. Otherwise reject the pair.

**Finite implementation.** It suffices throughout to check (2)–(3) only on a fixed finite sup-norm \(n^{-3}\)-net drawn from \(\mathcal M\) at each dyadic n. No elimination of quantifiers or profile computation is needed. The full test is also measurable since rejection is a union of open conditions on the data. No designated truth enters either version.

## Uniform cost of ordinary slots and switches

Condition on the actual history at activation a, before observing slot a. Hold the future hypothetical calendar of this pair fixed in distribution, without subsequent rejections. This is a fresh product experiment conditional on that history. Write \(\nu\) for the truth, \(\Gamma=\Gamma(\nu)\). Let \(E_n\) mean the pair is still running at dyadic \(n>a\) with \(n\le T\). If \(n\Gamma>64D\) then
\[
 \Pr(E_n\mid\mathcal F_{a-1})
 \le \frac{C_K Q}{(n\Gamma)^2}+C_K n^{-4}
      +\frac{\exp(O_{S,Q}(1+\log\log n))}{n^\rho n\Gamma}.          \tag{4}
\]
To see this, use the test at the preceding epoch \(k=n/2\) under the hypothetical calendar, whose independent randomness draws only slots within each epoch. Conditional on positions, each top mean has variance \(\le C_K Q/n^2\) and the median fails its requirement at \(\nu\) with probability at most \(O_K(n^{-4})\). For the latter, each group of at least \(c_K n/\log n\) observations has error above the indicated threshold with probability \(O_K(Q/\log^2 n)\), eventually less than \(1/16\). Use independence across groups and a binomial union bound. Thus the first two terms cover failure of (2) at \(\nu\). Each probe in epoch k' has marginal squared error at most \(C_S Q/k'\) by averaging variances over its subinterval, and \(u_p<2k'\). All potential probes are independent across disjoint subintervals. Consequently the product in (3) at \(\nu\) has expectation at most \((1+C_S Q)^{O_S(1+\log\log n)}\). Apply Markov. No conditioning on earlier passes or on the unchosen hypothetical continuation is used.

For the finite test use the fixed nearest net point \(\theta_n\) to \(\nu\). Its maximum gap differs by at most \(2n^{-3}\). Under \(n\Gamma>64D\) it satisfies (2) whenever the top errors at \(\nu\) are below \(\Gamma/16\) for means and \(2(\log n)^2/n\) for medians, with the same probability estimates. Each product factor at \(\theta_n\) has expectation at most \(1+2 C_S Q+2n^{-5}\) since \(u_p<n\). This proves (4) with changed constants. The acceptance proof below establishes (3) on the full class, hence also on its finite net.

Multiply (4) by \(n\Gamma\) and sum over dyadic n. The small case \(n\Gamma\le64D\) sums to \(O(D)\) geometrically. The first term sums to \(O_K(Q/D)\), and the last two to \(o_{S,\rho,Q}(1)\) as \(N\to\infty\). Thus excluding the initial epoch of each activation the expected ordinary cost per pair is \(o(d)\), uniformly over histories and truths, for fixed stage.

The initial epoch at N costs at most N. If a pair rejects at \(2k-1\), the initial epoch of the next pair has cost on ordinary slots at most \(2k\Gamma\). The same bound applies to the final bridge. It suffices to count \(k\Gamma\) for the rejecting epoch. If several consecutive pairs reject on their first epoch, their initial costs form a geometric chain. For a stage of at most F pairs, the total initial and bridge charges are bounded pathwise by
\[
  2^{F+2}\left(N+\sum_{\text{reached noninitial epochs }k}k\Gamma\right).
\]
Each chain starts at N or immediately after a noninitial epoch and has length at most \(F+1\). Hence all ordinary costs before the independent restart, including any bridge, are \(o(d)\) at fixed stage. Keeping Z unchanged is essential for this accounting.

## Probe costs and final restart

The pilot event \(\|v-\nu\|_\infty\le\eta\) fails with probability \(O_K(Q/(N\eta^2))=o(1)\) by averaged Chebyshev. On the good event each price differs from its actual rate by at most \(2f(S)\eta\). At fixed stage all rates and additive endpoint constants are bounded. On the bad event all scheduled probes still cost at most \(O_{\rm stage}(1+d)\) in total. Let \(\sigma\) be the restart trigger time, or T without a restart. Periodicity and telescoping of adjacent intervals imply
\[
 \mathbb E[\text{probe cost}]\le C_*\,\mathbb E x(\sigma)+o(d),
 \qquad x(t)=\log\log(t\vee3).
\]
Indeed every activated pair has rate at most \(C_*+o(1)\) on the good event. The final covered endpoint can be taken to be \(\sigma+1\), with \(x(\sigma+1)-x(\sigma)=O(1)\). The startup before N is \(o(d)\). Apply the conditional restart bound to the cost apart from bridge slots. The uniform upper bound follows. This proof permits arbitrarily many fixed pairs in a stage.

Choose increasing stages by a deterministic slow diagonal, taking every fixed enumerated pair eventually. At stage j make the normalized total endpoint errors, pilot error charges, rate perturbations and ordinary cost bounds just proved at most \(1/j\) for all sufficiently large T. This is possible uniformly over laws and all histories at each activation. The restart policy is fixed separately. This diagonal is independent of a target.

## Acceptance of a valid fixed schedule

Now fix \(\mu\) with \(R_\mu<C_*\) and a proper top set Z. Choose one pair satisfying (1) of price \(<R_\mu+\epsilon<C_*\). On good pilots the top set is identified exactly for all large T by the fixed separation. The chosen pair is included and retained eventually. All earlier pairs and this pair have true rate at most \(R_\mu+\epsilon+o(1)\) by sorting and the diagonal.

At any actual activation a of this pair, conditional on the past, false rejection has probability \(o_\mu(1)\) uniformly for \(a\ge N\). To prove this, use its potential calendar. With probability \(1-o_\mu(1)\), in every complete epoch \(k\ge a\) of that calendar,
\[
 |A_i-b|\le D/k,\quad |B_i-b|\le(\log k)^2/k\quad(i\in Z),\qquad
 |Y_p-\mu_{i_p}|\le (\log k)/\sqrt k\quad(p\text{ in epoch }k).     \tag{5}
\]
For the means sum the conditional Chebyshev bounds \(C_K Q_k/D^2\) with disjoint epoch budgets \(Q_k\). For the medians sum \(O_K(k^{-4})\). For each potential probe use \(C_S Q_I/(\log k)^2\) with \(Q_I\) its own subinterval budget. These sum to \(o(1)\), also uniformly over laws at \(\mu\).

On (5), for any \(\theta\) satisfying (2) at \(n=2k\), the triangle inequality gives
\[
 H=\max_{i\in Z}|\theta_i-b|<\Gamma(\theta)/4,\qquad
 H\le 6(\log n)^2/n.
\]
Indeed \(D/k=2D/n<\Gamma(\theta)/16\). Since \(\Gamma(\theta)\le g+2H\), one has \(g>\Gamma(\theta)/2\). Apply (1) to \(\theta\) at n using the startup dominance. For each potential probe from epoch k' the triangle inequality gives
\[
 \max\{1,u_p|\mu_{i_p}-\theta_{i_p}|^2\}
 \le C(\log n)^2\max\{1,u_p|Y_p-\theta_{i_p}|^2\},
\]
since \(u_p<2k'\). Taking products costs at most \(O_S((1+\log\log n)^2)\) in the logarithm, uniformly over \(\theta\) and a. Thus the left side of (3) has logarithm at least
\[
 [\log(n\Gamma(\theta))]_+-\log 2
       +2\rho\log n-O_S((1+\log\log n)^2).
\]
This implies (3) for all sufficiently large n at once. The pair survives whenever (5) holds.

Consequently with probability \(1-o_\mu(1)\) no pair later than this fixed one is reached and there is no final restart. The exceptional good-pilot paths have total probe price \(O(d)\) by the common cap, and the bad-pilot probe expense is already \(o(d)\) in expectation. The independent restart has expected cost \(o(d)\) by its conditional bound, and all ordinary expenses have the uniform \(o(d)\) estimate above. Telescoping the prices of pairs through this one now yields
\[
 \limsup_{T\to\infty}\sup_{\rm laws\ at\ \mu}\mathbb E G_T/d
     \le R_\mu+\epsilon .
\]
Send \(\epsilon\) to zero at the fixed target. For \(R_\mu=C_*\) the uniform result suffices. If all labels are optimal the cost is identically zero. This proves simultaneity, with no uniform convergence rate asserted over individual target coefficients.
