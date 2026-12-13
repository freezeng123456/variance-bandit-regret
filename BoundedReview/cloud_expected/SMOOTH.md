# Synchronized spatial sweeps for smooth clouds

**Working brief.** For \(0<p=m/\nu<1\), can hidden randomized probes under an expected cumulative maximum-variance cap attain the whole lower envelope? Assume stationary conditional means, pre-action public-history kernels and the finite mask interface of [cloud_interface](INTERFACE.md). A single full spatial sweep per fine refresh overcharges the coarse sites. Instead, refresh each level on its own schedule and synchronize the schedules so a changed parent always gets fresh children. Two separate time allocations pay for the lifetime of an error and the number of masks that reuse it. They sum to a bounded fraction up to fixed constants. The construction below obtains the envelope conditional on the finite interface. The main external proof obligation is that the finite policy's first-bucket and bias estimates have exactly the interface's stated hypotheses. No independence across refreshes or higher moment estimate is used.

## Claim and reduction

Use the notation and geometry of [LOWER](LOWER.md) and minimize losses. Write \(H(x)=1+\log_+x\), \(K=N\), \(b=B K^{-1/p}\), \(e_\infty=B^{p/(p+2)}(Q/T^2)^{1/(p+2)}\), and
\[
 E_1=B H(T)/\log(e+H(T)B^2/Q).
\]
Here \(e\) without a subscript is Euler's number. We require only the expected cap along the played policy. A zero cap gives exact measurements almost surely. In this case use a noiseless spatial pass to \(b\), then measure each survivor once and commit to the best. Its cost is \(O(B+Kb)=O(B)\) by the geometric level costs below. All procedures truncate at the horizon.

Assume \(Q>0\). If \(e_\infty\ge B\), oscillation suffices. If \(b\le e_\infty<B\), take terminal spatial tolerance \(g=e_\infty\), terminal complexity \(M=(B/g)^p\), and target \(R=B+Tg\). Here \(\sqrt{MQ}=Tg\). For \(e_\infty<b\) take \(g=b, M=K\) and
\[
 L=H(T/K),\quad q=Q/(K b^2),\quad D=H(Tb/\sqrt{KQ}),\qquad
 R=B+E_1+\sqrt{KQD}.
\]
In this finite case \(\sqrt{KQ}<Tb\). If \(K H(Tb/K)\le\sqrt{KQD}\) use [CLOUD_ADAPT](../CLOUD_ADAPT.md) directly. Indeed \(\sqrt{KQD}\le Tb\), so \(Tb\ge K\). Otherwise the displayed R is within constants of the lower envelope. When \(q\ge L\) and \(a=\sqrt{Q/(KD)}>1\), also use CLOUD_ADAPT since \(Tb>\sqrt{KQ}>K\) and
\[
 H(Tb/K)=D+\tfrac12\log(Q/K)\lesssim\sqrt{(Q/K)D}.
\]
On the remaining finite branches the mask interface uses \(a=b\) for \(q<L\) and \(a=\sqrt{Q/(KD)}\) otherwise. In particular \(Ka<Tb\) except for \(q<L,T=K\), where the spatial pass and commitment rule below suffice since \(Tb=Kb\le B\).

## Level scales

At depths \(j=0,\ldots,J\), let \(g_j=B2^{-\nu j}\) until first reaching or crossing g, where we use \(g_J=g\) at that same depth. Put
\[
 M_j=(B/g_j)^p,\quad L_j=H(T/M_j),\qquad
 q_j=Q/(M_jg_j^2),\quad D_j=H(Tg_j/\sqrt{M_j Q}).
\]
All terminal quantities equal those at \((M,g)\). A final shortened step changes no geometric summation by more than a constant. Each occupied cell count is bounded by \(C M_j\). At every depth use
\[
 \begin{split}
 n_j&=\begin{cases}1 &q_j<L_j,\\
           \lceil\sqrt{q_j/D_j}\rceil &q_j\ge L_j,
         \end{cases}\\
 r_j&=\max\{e,\sqrt{e+L_j/q_j}\},\\
 \tau_j&=M_j\big[1+\min\{q_j,\sqrt{q_jD_j}\}\big].
 \end{split}                                                     \tag{1}
\]
The scale \(n_j\) is a sample size and \(r_j\) bounds the time ratio to the next refresh. The \(r_j\) are nonincreasing since \(p<1\). In the finite case \(n_J b\asymp a\). Throughout,
\[
 \tau_j\asymp M_j n_j+Q/(n_jg_j^2).                               \tag{2}
\]
For \(q_j<L_j\), one has \(D_j\ge L_j-\frac12\log L_j\gtrsim L_j\). For \(q_j\ge L_j\), one has \(1\le D_j\le L_j\le q_j\). These prove (2). The sequence \(\tau_j\) grows geometrically with ratios bounded above, except for the possible shortened last step. In fact its three pieces are \(M_j,Q/g_j^2,\sqrt{M_j QD_j}/g_j\) combined by addition and minimum. With \(u=\log(B/g_j)\), the log derivative of the last piece is at least \((1+p/2)/2\), since \(D_j\ge1\) and its derivative where nonzero is \(-(1+p/2)\).

### Summations

The required estimates are
\[
 \begin{split}
 \sum_j\left[
   \tau_j g_j+M_j n_jg_j\left(1+\frac{\log_+(T/\tau_j)}{\log r_j}\right)
                 +\frac{r_j Q}{n_j g_j}\right]&\lesssim R,\\
 \sum_j (1+\log r_j/\log r_J)\frac{g}{n_j g_j}&\lesssim 1 .
 \end{split}                                                       \tag{3}
\]
At \(q_j<L_j\) the terms on the first line are together bounded by a constant times
\[
 C_j=M_jg_j\left(1+\frac{L_j}{\log(e+L_j/q_j)}\right).
\]
Indeed \(q_j\) and \(\sqrt{q_j L_j}\) are both \(O(L_j/\log(e+L_j/q_j))\) by setting \(x=L_j/q_j\ge1\). The sum of \(C_j\) over all depths is \(O_p(B+E_1)\). Write \(d_j=\log(e+L_j/q_j)\). Then \(d_0\le d_j+(2/p-1)\log M_j+\log(1+\log M_j)\) while \(M_jg_j=B M_j^{1-1/p}\) decays geometrically. In the dense case \(E_1\lesssim_p B+Tg\) by \(T^p=(B^2/Q)(Tg/B)^{p+2}\), upon taking positive log bounds.

At \(q_j\ge L_j\) the corresponding terms are \(O(\sqrt{M_j Q D_j})\) since \(\tau_j\gtrsim\sqrt{M_jQ}/g_j\) and \(r_j=e\). Their sum is \(O_p(\sqrt{M Q D_J})\) by geometric growth of \(M_j\) and \(D_j=D_J+(1/p+1/2)\log(M/M_j)\). In the dense case \(D_J=1\). Finally \(\log r_j\lesssim_p\log r_J+1+\log(M/M_j)\) by the formulas for \(L_j,q_j\). Geometric decay of \(g/g_j\) proves the second line.

Use time allocation weights
\[
 \lambda_j=\frac{r_j Q}{R n_jg_j}
       +\left(1+\frac{\log r_j}{\log r_J}\right)\frac{g}{n_jg_j}.
                                                                   \tag{4}
\]
They satisfy \(\sum_j\lambda_j\lesssim1\). The first term will pay the shared error until superseded. The second handles the unweighted sum of errors across masks.

## One level update

Use the bounded-size local interpolating pivots from [CLOUD_UPPER, §1](../CLOUD_UPPER.md) on the active subset in each occupied cell. The approximation error is at most \(A g_j\) plus a fixed multiple of the largest pivot measurement error in the cell. Root input is the full list. Other inputs are the retained sites of the latest parent. Every level update uses only this input and fresh measurements. All dummy positions and unused slots use the prescribed filler. Their observations do not enter the update. For analysis extend the kernel after T by deterministic means so that every scheduled update completes.

An update at time scale \(s\ge\tau_j\) uses hidden probes from the interface with
\[
 W=W_j(s)=C_0(\tau_j+s\lambda_j)
\]
and nominal sample size \(n_j\) for every pivot in a single padded list. Constants account for pivot counts, powers of two and rounding. Take a fitted minimizer in each nonempty cell. Compare these candidates in a fresh successive-halving tournament, padding to a power of two \(P_j\asymp M_j\) with empty labels of infinite loss. At stage \(h=0,\ldots,\log_2 P_j\), estimate genuine labels in the remaining list of size \(k_h=P_j2^{-h}\) using hidden probes with nominal group size \(\lceil n_j2^{h/4}\rceil\) and time scale \(C W 2^{-h/8}\). Keep the lowest half by estimate. At one candidate return its site y and fresh estimate F. Keep y and all active i whose fit is at most \(F+C_1g_j\), for sufficiently large fixed \(C_1\). Every probe schedule fits by (2). The conditional expected duration of the update is \(O(W)\) given any entering history. Empty labels can use the filler at their assigned probes.

Let \(Q_{js}\) be the unconditional expected variance spend of the entire update, including fillers. Every such spend uses a disjoint set of slots under the extension. For each fixed cell U let \(Z_U^0\) bound the stochastic part of the fit error, zero if empty. Let x be the best input site for analysis, breaking ties in favor of the fixed global star whenever present. Write \(U_x\) for its cell and let \(E\) be the value loss from the best candidate to y plus \(|F-\mu_y|\). Then
\[
 \mathbb E[(Z_U^0)^2+(Z_{U_x}^0)^2+E^2]\lesssim Q_{js}/(W n_j).
                                                                    \tag{5}
\]
For the first two estimates the labels are chosen before fitting. At tournament stage h, follow a best surviving candidate chosen before the stage's probes. If dropped, its true loss increase to the best survivor is bounded by its absolute error plus twice the mean absolute error over the list, counting empties as zero. This uses that all survivors are genuine if it is dropped. The same bound includes the final score error at the singleton stage. Conditional hidden-probe isometry and Jensen give a stage second moment at most \(C2^{-h/8}Q_{js}/(W n_j)\), after averaging over stage entry. Sum the square roots over h. The use of \(Q_{js}\) here is unconditional, with conditional spend used inside each corresponding conditional estimate.

Define the new common charge
\[
 A_{js}=C_2 (Z_{U_x}^0+E)\mathbf1\{Z_{U_x}^0+E\ge g_j\},
 \qquad Z_{U,js}=C_2 Z_U^0\mathbf1\{Z_U^0\ge g_j\}.
\]
For each update, let \(S\) denote the sum of the new common charge and all common charges along its current parent chain. Write \(\delta_{\rm in}\) and \(\delta_{\rm out}\) for the minimum true gaps of the input and retained sets. There are fixed constants depending on geometry such that
\[
 \begin{split}
 \delta_{\rm out}&\le S,\qquad g_j\mathbf1_{*\notin\rm out}\le S,\\
 |F-\mu_*|+\Delta_y&\le C g_j+C S,\\
 \Delta_i\mathbf1_{i\in\rm out}&\le C g_j+C S+ Z_{U(i),js}.
 \end{split}                                                       \tag{6}
\]
Indeed \(\Delta_y\le\delta_{\rm in}+2Ag_j+2Z_{U_x}^0+E\) and \(F\ge\mu_x-E\). If x fails the cut then \(Z_{U_x}^0+E\ge g_j\), so the incremental loss of the best survivor and the possible first exclusion of the star are both paid by \(A_{js}\). This gives the first line by induction with no multiplicative constant per depth. The reverse estimate on F and the fit cutoff yield the last lines. By (5),
\[
 \mathbb E[A_{js}+Z_{U,js}]\lesssim Q_{js}/(W n_j g_j),\qquad
 \|Z_{U,js}\|_2\lesssim g_j                                       \tag{7}
\]
for every fixed cell, since \(W n_j g_j^2\gtrsim Q\).

For probing regret first subtract \(C S_{\rm in}\) from each gap and take its positive part, where \(S_{\rm in}\) is the sum along the parent chain before this update. The unconditional second norm of the maximum adjusted entering gap in each fixed cell is \(O(g_j)\) by (6)–(7) in its fixed parent cell. At the root use oscillation. Initial pivot and candidate lists therefore have expected sum of squared adjusted gaps \(O(M_j g_j^2)\). For any selected subset of size at most \(k_h\) the expected sum of adjusted gaps is \(O(\sqrt{k_h M_j}g_j)\) by Cauchy–Schwarz, with no conditioning on its selection. Conditional on each entering list the expected number of actual probes per position is at most a constant times the nominal group size. The total expected adjusted probe cost of the update is thus
\[
 O\left(M_j n_j g_j\left[1+\sum_{h\ge0}2^{-h/4}\right]\right)
 =O(M_j n_j g_j).                                                \tag{8}
\]
The omitted common charges and all fillers are accounted for by the schedule below. In (7)–(8), the parent update used by each child is a deterministic schedule index, even though observations and durations are random.

## Synchronized clocks and lifetime accounting

First run a sequence of spatial rounds at scales \(s=2^u\) from \(u=\lceil\log_2\tau_0\rceil\) to \(u_*=\lceil\log_2\tau_J\rceil\) inclusive. In each round enable levels with \(\tau_j\le s\). Update each newly enabled level, and every enabled level j for which u is divisible by
\[
 h_j=2^{\lfloor\log_2(\log r_j/\log 2)\rfloor}.
\]
In the last round update **all** levels. Work from coarse to fine within a round. The periods are powers of two, nonincreasing with depth. Thus every parent update entails updates to all enabled descendants, including any newly enabled ones. From activation to the next update, or between successive updates, the time-scale ratio is at most \(2^{h_j}\le r_j\). A pending parent change within the round leaves the old complete reference available for fillers.

The conditional expected length of any spatial round is \(O(s)\), by geometric growth of \(\tau_j\) and (3)–(4). Fill all unused slots with the preceding round's terminal reference, arbitrary in the first round. Carry the reference forward unchanged when no levels update. The portion of its cost from the \(C g_j\) term of (6) sums to \(O(\sum_j\tau_j g_j)\). In detail, the first round costs \(O(\tau_0B)\) for this portion. When j is the previous deepest enabled depth, the current scale is at most \(2\tau_{j+1}\lesssim\tau_j\) and these scales sum geometrically for that j.

Let \(s_0=2^{u_*}\). In the dense case commit to the terminal reference until T. Its deterministic tolerance costs \(O(Tg)\), and \(T\lesssim s_0\) by (1) since \(q_J=(T/M)^2\ge L_J\). In the finite case with \(T=K\) and \(q<L\) commit likewise with \(T\lesssim s_0\). Otherwise the last spatial round supplies finite mask 0. Use finite rounds \(k=0,1,\ldots\) at scales \(s_k=s_0 r_J^k\), dedicating \(\lceil s_k\rceil\) finite-policy slots after each mask. For \(k>0\) build the mask at the start of its round by updating j whenever k is divisible by
\[
 h'_j=2^{\lfloor\log_2(\log r_j/\log r_J)\rfloor}.
\]
Use the preceding finite mask for every filler slot in this rebuild, retaining all finite raw bucket memories. Its slot is designated before the fresh finite-policy coin. Again updates are nested, and \(r_J^{h'_j}\le r_j\). In particular the last depth always updates. The deterministic list of rounds analyzed may end at the first k with \(\sum_{l=0}^k\lceil s_l\rceil\ge T\). Appending deterministic means after T makes the index set deterministic and only increases nonnegative costs used for upper bounds. For each completed mask k the conditional expected number of its finite-policy slots, including fillers in the next round, is at most \(d_k=C s_{k+1}\), by the conditional length bound.

The number of updates of any j across these two schedules is at most
\[
 C\left(1+\frac{\log_+(T/\tau_j)}{\log r_j}\right).
\]
Indeed \(\tau_J\lesssim T\) since \(\sqrt{MQ}\le Tg\) and \(\sqrt{D_J}\le Tg/\sqrt{MQ}\). Both periods are within a factor two of their unrounded values. The final finite round, possibly at scale larger than T, adds at most one update per level. Thus (3) pays (8) over all updates.

For each \(A_{js}\), charge its occurrences as a common parent contribution to later probes, to initial spatial fillers and to the terminal commitment, or to the finite masks' weighted errors. The sum of corresponding multipliers is at most \(C r_j s\). To verify this for actual slots, condition at the completion of that update. The rest of the same round costs at most \(O(s)\) in conditional expected length. All subsequent round lengths up to and including the next refresh have conditional expectations bounded by their scheduled scales times a constant by iterated expectation. These scales sum geometrically to at most \(C r_j s\). A charge is no longer used after that refresh round because all enabled descendants have also refreshed. In the commitment cases the last round refreshed all levels and \(T\lesssim s_0\). In the finite schedule the deterministic weights \(d_k\) over masks containing the same charge sum to at most \(C r_j s\) as well, even if the next planned update lies past the last round. Thus (4) and (7) yield
\[
 \sum_{j,s} r_j s\,\mathbb E A_{js}\lesssim
 \sum_{j,s} \frac{r_j Q_{js}}{\lambda_j n_j g_j}
 \le R\sum_{j,s}Q_{js}/Q\le R                                      \tag{9}
\]
up to fixed constants. Interleaved finite observations appearing in \(Q_{js}\) may also be charged once by the finite proof, which changes only a constant.

## Finite interface

Take \(G_k\) to be a sufficiently large fixed multiple of the sum S in the terminal chain of mask k. For each i take \(Z_{ik}\) from the terminal fit at i's fixed cell. Equation (6) gives all pointwise requirements, including \(b\mathbf1_{*\notin A}\le G_k\). Equation (9) proves \(\sum_k d_k\mathbb E G_k\lesssim R\). The same bound with \(Z_{ik}\) follows from (7) and (9) applied just to the terminal updates. This suffices since \(fK\le1\).

For the unweighted estimate a level j charge created at \(s\ge s_0\) is used by at most \(h'_j\le1+\log r_j/\log r_J\) masks. All older charges were erased by the forced full refresh. By the second summand of (4),
\[
 W_j(s)n_j g_j\gtrsim s_0 b (1+\log r_j/\log r_J)
 \gtrsim (Q/a)(1+\log r_j/\log r_J),
\]
using (2) and \(n_J b\asymp a\). Thus (7) gives
\[
 \max_i\sum_k\mathbb E(G_k+Z_{ik})\lesssim a\sum_{j,s}Q_{js}/Q\le a
\]
up to constants. No maximum of measured cell errors is taken across the cloud. These are precisely the remaining mask assumptions in the interface.

The finite policy's own width cost is bounded by R by (3) at j=J and the two cases of [WIDTH](WIDTH.md). This completes the conditional smooth-regime upper bound, separating the interface from its spatial implementation. The argument uses no conditional bound on the remaining noise budget. Its duration inequalities hold given any entering history, and the stochastic errors are charged only to the unconditionally averaged spend in disjoint updates.
