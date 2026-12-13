# Combining local interpolation and finite-arm precision indices

This note covers the low-noise subsequence \(\delta_t<b\) of the finite-cloud branch. Proxies are announced before each choice. They may depend on the entire past. Write
\[
 u=\sqrt{V/N},\quad R=T/N\ge1,\quad e=u/R,\quad
 b=B N^{-1/p},\quad D=B N^{(1-1/p)_+},\quad
 \delta_t=\max(e,v_t^2/u).
\]
Assume \(0<e<b\). Then \(Nb\le D\) and \(\sum_t\delta_t\le 2Nu\). With the iterated logarithm \(L\) of ARMS, put
\[
 M=1+[L(R)-L(b/u)]_+.
\]
The expected cumulative gap of the subsequence is at most \(C(MD+Nu)\). This version allows a fresh geometric queue per band, including when \(p<1\). It does not require the finite-arm routine to handle random changing candidate sets as a black box. It uses the two index estimates proved in ARMS directly.

## Time bands and policy

Let \(z_0=1,\ z_1=\exp(C_0\sqrt{\max(1,b/u)})\) with \(C_0\ge8\) fixed, then \(z_{r+1}=\exp(\sqrt{z_r})\) for \(r\ge1\). Band r consists of rounds with
\[
 \epsilon_r=b/z_{r+1}\le\delta_t<b/z_r,\qquad
 v_t^2\le w_r^2=ub/z_r.
\]
In all sums of unit costs or snapshot counts below, use only bands with \(z_r<(b/u)R\). There are at most \(2Nu/\epsilon_r\) rounds in this band. Only \(z_r<(b/u)R\) can occur, hence at most \(CM\) bands occur. Indeed \(z_1\ge b/u\), and for \(r\ge1\) we have \(z_{r+2}\ge\exp(z_r)\). Use \(L(xy)\le C+\max(L(x),L(y))\) for positive arguments. Also
\[
 \sum_r u\,\frac{1+\log z_{r+1}}{z_r}\le C(u+b),\qquad
 \sum_r z_{r+1}^{-s}\le C_s\quad(s>0).
 \tag{1}
\]
The first term of the first sum costs \(O(u+\sqrt{ub})\), and the rest decays at least geometrically.

Use \(a_j=B2^{-\nu j}\), with final geometric depth \(J=\max\{j:a_j\ge b\}\). Thus \(b\le a_J<2^\nu b\). The count \(L_j\) of occupied cells satisfies \(L_j\le C N (b/a_j)^p\) for \(j\le J\). Each band maintains an independent queue state, meaning separate data and priorities. No stochastic independence across states is required.

* Use the local designs, interpolation, within-group cut and child priorities of noisy_upper through **and including** the fit at depth J. The margin is \(h_j=K a_j\), with K sufficiently large and at least 8. At depth J each surviving site i becomes a separate terminal with fixed cap \(C_{ir}=S_G(i)+h_J\).
* Each pivot receives
\[
 n_{rj}=1+\lfloor c w_r^2 a_j^{-2}(1+\log(a_j/\epsilon_r))\rfloor
\]
fresh geometric observations. Pending groups retain their entry priorities while a fit is incomplete. On each round in band r, compare all open groups and active terminals afresh. A winning open group gets one call at its next planned pivot. Resume unfinished fits when selected again. A fit cannot be changed by intervening observations. A winning terminal gets one direct call at that site.
* Share **one** precision index \(U_i(t)\) of ARMS across all bands for each label. Only direct terminal calls update it. In addition, each activated terminal has a separate fresh sample stream in its own band, starting empty at activation. Every direct call updates both streams. Let
\[
 m_r=1+\lfloor c w_r^2 b^{-2}(1+\log(b/\epsilon_r))\rfloor.
\]
Before \(m_r\) local direct calls, set \(Q_{ir}=+\infty\). Afterwards let \(Q_{ir}\) be the unweighted average of the first \(2^\ell m_r\) such responses minus b, using the largest available \(\ell\ge0\). The terminal competes at
\[
                 \min\{C_{ir},\max(U_i(t),Q_{ir})\}.                 \tag{2}
\]

The fresh score protects the marked terminal against stale shared errors when a mistaken filter changes the identity of the original best label. Its subtraction of b prevents repeated extra calls on nearly tied sites. Only the shared index is needed for fine discrimination.

## Predictable tail bounds

For a fixed group G let \(D_G=\sup_G|S_G-f|\) and \(Z_G=(D_G-h_j)_+\), taken as zero if its fit never completes. Conditional on the history when pivots are selected, the probability of completion with \(D_G>h_j/2\) is at most \(C(\epsilon_r/a_j)^q\), and
\[
 \mathbb E[Z_G^s\mid\text{entry}]\le C_s a_j^s(\epsilon_r/a_j)^q,
 \qquad s=1,2,4.                                                   \tag{3}
\]
Take \(q\ge 6\) fixed by increasing K and c. This follows from the stable interpolation estimate and the exponential supermartingale for each fixed pivot stopped at its assigned count. Apply it to completion and deviation jointly. The conditional probability given future completion need not obey the same bound. Interleaved streams cause no change because the selection indicators are predictable at observation time.

The same stopped calculation after a terminal activates gives, for either sign and \(x\ge b\), a bound on reaching snapshot \(2^\ell m_r\) with signed empirical error at least x of
\[
               \exp[-c' 2^\ell (x/b)^2(1+\log(b/\epsilon_r))].
                                                                    \tag{4}
\]
Take \(c'\) sufficiently large. The bound also applies to the random label selected by a predictable mark at activation, using only its subsequent fresh calls.

## Low winning scores

Use the occupied true-gap bands \([d,2d)\) of ARMS, starting at a fixed oscillation bound for the ball. A choice with gap in that band is low if the maximum competing score falls below \(f_*-d/2\). Any gap at most a fixed multiple of \(\delta_t\) is affordable by \(\sum_t\delta_t\le2Nu\). The remaining low choices cost \(O(Nu)\) in expectation, including low choices of geometric pivots.

For \(d\le16b\), consider the fixed set of \(m_d\) sites with gap at most \(d/4\). Each such site has gap at most \(4b\). Follow the unique groups containing it until activation, filtering, or the horizon. While all its completed ancestor fits satisfy \(D_G\le h_j/2\), the site survives every cut since \(4b+h_j\le2h_j\). Its current open priority or terminal cap is at least its own true value. The probability of any failure on that site's path is at most \(C(\epsilon_r/b)^q\) by (3) and the geometric sum over j. The path indicator is known when the fit begins.

By Markov's inequality, the event of at least half the \(m_d\) paths failing has probability at most \(C(\epsilon_r/b)^q\). Its expected cost, summed over these d and all r, is at most
\[
 C\sum_r (Nu/\epsilon_r)(\epsilon_r/b)^q\sum_{d\le16b}d
 \le C Nu.                                                        \tag{5}
\]
Outside that event, a low choice requires at least \(\lceil m_d/2\rceil\) of the fixed arms to be active terminals with shared indices below their own means by at least \(d/4\). Any good arm still in an open group would prevent a low score. By the joint stopped-supermartingale argument of ARMS, for \(2^k\le d/\delta_t<2^{k+1}\), the probability of the requisite crossings **anywhere across all bands** is at most
\[
                 2^{m_d}p_k^{\lceil m_d/2\rceil},\qquad
                  p_k\le C 2^{-6k}.
\]
The subset union is over fixed labels. It requires no conditioning on activation. For large k, summing this bound over occupied d gives \(O(\sqrt{p_k})\) by the rank inequality \(m_d\ge\max(1,\operatorname{rank}(d)-2)\). The pathwise cost at fixed k is at most \(C 2^k Nu\). Summing proves the desired bound for this part.

For \(d>16b\), follow the single marked path from noisy_upper in each band, marking at the final fit a true best surviving terminal. Write \(Z_r\) for the sum of positive excesses over the completed marked fits. By (3), \(\mathbb E Z_r\le C b(\epsilon_r/b)^q\). While still open, the marked group has priority at least \(f_*-3Z_r\). After activation the marked terminal has cap at least \(f_*-3Z_r\) and true gap at most \(2Z_r\). These facts follow from the within-group cut exactly as in the marked-path proof.

If \(Z_r<d/16\), a low choice requires a downward snapshot error of at least \(d/4\) in the marked terminal's fresh stream by (2). The mark is fixed at activation before this stream begins. Sum (4) over snapshots, then over \(d>16b\) with weight d. The result is at most \(C b(\epsilon_r/b)^q\) after increasing c. Also \(\sum_{d>16b} d\,\mathbf1\{Z_r\ge d/16\}\le C Z_r\). Multiplying by the band round bound and summing as in (5) completes the proof for low choices.

## High winning scores in the geometric queue

If the selected site has gap g and the score is high, its score is at least \(f_*-g/2\). The parent filter and priority give
\[
                  g\le C a_j+2 Z_{\rm parent}                      \tag{6}
\]
for geometric queries, with the root covered by the oscillation bound. First pivot calls with \(g\le C' a_j\) cost \(O(D)\) per band by the deterministic first-visit argument of noisy_upper, including its Sobolev charging lemma at \(p=1\). Include depth J in this single spatial pass since direct calls begin only after that fit. All further such calls cost per band at most
\[
 C\sum_{j\le J}L_j(n_{rj}-1)a_j
 \le C N u\,(1+\log z_{r+1})/z_r.
\]
For the other high choices, (6) gives \(g\le C Z_{\rm parent}\). There are boundedly many immediate geometric children and \(n_{r,j+1}\le C n_{rj}\). By (3) the expected total cost of these choices in the band is at most
\[
 C\sum_{j\le J} L_j n_{rj}a_j(\epsilon_r/a_j)^q
 \le C N b(\epsilon_r/b)^q
      + C N u\,(1+\log z_{r+1})/z_r .
\]
Apply (1) and \(Nb\le D\). Direct terminal children, whose number need not be bounded, are treated next.

## High terminal calls, including unevenly populated cells

For each fixed site i let \(H_{ir}\) denote activation in band r with cap at least \(f_i+\Delta_i/2\), where \(\Delta_i=f_*-f_i\). This event is known at activation. All high terminal choices require it. The final fit on its unique path gives, on \(H_{ir}\),
\[
                    \Delta_i\le 4h_J+2Z_{G(i,r)}.
\]
Apply (3) to the unique final group containing i if reached. In particular \(\Delta_i\Pr(H_{ir})\le Cb\). For \(\Delta_i>C_*b\), where \(C_*\) is a sufficiently large fixed constant, the union \(H_i=\bigcup_r H_{ir}\) satisfies
\[
        \Pr(H_i)\le C (b/\Delta_i)^4\sum_r (\epsilon_r/b)^q
                  \le C (b/\Delta_i)^4.                             \tag{7}
\]
This step sums over paths of a fixed label, so a large number of terminal children does not multiply a worst parent error.

**Fresh-score contributions.** Whenever a high choice is supported by \(Q_{ir}\ge f_i+\Delta_i/2\), charge the first \(m_r\) calls in its local stream directly. At later snapshots the empirical error must be at least b. A snapshot can support at most \(2^\ell m_r\) more calls before it changes, including any calls supported by other scores. Conditional on activation, (4) bounds the expected total number of fresh-score high choices by \(C m_r\), counting only on \(H_{ir}\). Thus the cost over all sites and bands is at most
\[
           C\sum_{i,r}\Delta_i\Pr(H_{ir})m_r
       \le C N b\sum_r m_r\le C(N b M+Nu).                            \tag{8}
\]
This includes arbitrarily small positive gaps.

**Shared-index contributions.** A remaining high call has \(U_i\ge f_i+\Delta_i/2\) and we only need \(\delta_t\le\Delta_i\). Between these calls every intervening update can only increase precision. In the high-index proof of ARMS, small precision and radius-dominated visits therefore cost pathwise at most
\[
 C\{u+\Delta_i(1+[L(R)-L(\Delta_i/u)]_+)\}\,\mathbf1_{H_i}.
\]
For \(\Delta_i\le C_* b\), use the final comparison in ARMS with range \(C_* b\) to get \(O(u+bM)\). For larger gaps multiply the deterministic bound by (7) in expectation and use monotonicity of L to reach the same conclusion.

For empirical-deviation visits at \(n\le P_i\Delta_i^2<n+1\), \(n\ge1\), ARMS gives at most \(1+u/\Delta_i\) relevant calls pathwise and probability at most \(e^{-c n}\) of any requisite positive deviation. They also require \(H_i\). Hence their expected cost is at most
\[
 C(\Delta_i+u)\sum_{n\ge1}\min\{\Pr(H_i),e^{-cn}\}
 \le C(\Delta_i+u)\sqrt{\Pr(H_i)}\le C(b+u).
\]
No independence between the cap and the index was used. Summing over i gives \(O(Nu+NbM)\), as required.

Combining (5)–(8) and the shared-index estimate proves the claim. The subsequence \(\delta_t\ge b\) can be handled separately with target b. Its number of rounds is at most \(2Nu/b\), so the low-noise proof makes no demands on that policy.
