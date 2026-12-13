# The critical Matérn case \(m=\nu\)

Use the [spatial policy](SPATIAL.md) with \(p=1\). The proof of its spatial pass used the strict inequality \(p>1\) twice to sum geometric costs. Here the number of occupied cells determines the number of readings at each label. In the first pass, unused slots are filled from the current estimation list. This avoids paying for a previous reference once per slot across all levels.

The resulting order is the same expression as in [the lower bound](LOWER.md) evaluated at \(p=1\). In particular, at zero variance the upper is \(O(B)\), independent of the number of sites.

## Replacement for the spatial pass

Keep the notation of §2 of the spatial proof. A pass stops at spatial tolerance \(g\in(0,B]\), with \(M=B/g\), \(n_0\ge1\), \(W\ge M n_0\), \(Q/(Wn_0)\le g^2\). Take deterministic
\[
 (r,d)=
 \begin{cases}
 (W/M,1) & \text{initial or only pass},\\
 (n_0,W/(M n_0)) & \text{subsequent pass}.
 \end{cases}
\]
Here r is a sample-size multiplier, unrelated to a variance moment. Thus \(dr=W/M,\ r\ge n_0,\ d\ge1\). For each dyadic level j of side \(2^{-j}\), let \(M_j=2^{jm}\), \(\alpha_j=B/M_j\). Use all levels with \(\alpha_j\ge g\), so the last \(M_j\) is comparable to M.

At the start of j let \(A_j\) be the number of occupied active ambient cells. Use
\[
 f_j=A_j/M_j,\qquad n_j=\lceil r/\sqrt{f_j}\rceil,\qquad
 W_j=C d A_j n_j .
\]
The fraction \(f_j\) is bounded by a geometry constant, so \(n_j\asymp r/\sqrt{f_j}\). Enlarge C only by fixed factors to accommodate the constant number of pivots per cell. These are predictable parameters. They satisfy
\[
 W_j n_j\alpha_j\gtrsim dr^2 B=W r g\ge W n_0 g,\qquad
 W_j\lesssim dr M_j.
\]
At each level fit exactly as in the spatial proof, using all needed pivots with bounded multiplicity. Use one candidate per occupied cell. Pad the candidate list to the **next** power of two by duplicating distinct present positions at most once each. Do not pad to the ambient capacity. Use \(W_j2^{-h/4},\lceil n_j2^{h/2}\rceil,\ \alpha_j2^{-h/8}\), up to fixed factors, for the time, quota and threshold at halving stage h, including its final singleton. Keep the same threshold rule and the same reference. The former reference need not be copied into the new lists.

Use the [randomized probe procedure](SPATIAL.md) §1. In the first or only pass fill by a uniform draw from the entire current stage list, including positions whose estimates are already finished. Ignore its value. Each position then costs \(O(n_j2^{3h/4})\) expected plays conditional on stage entry since \(d=1\) and the list length is comparable to \(A_j2^{-h}\). For pivots the analogous bound is \(O(n_j)\), choosing at least one pivot per occupied cell. In subsequent passes use the finite policy on filler slots. Only \(O(n_j2^{h/2})\) expected probe plays per position need to be paid inside the pass.

## Survival and duration

The conditional expected duration on entry is \(O(\sum_j dr M_j)=O(W)\). The error accounting of §2 is unchanged: the scale inequalities hold pathwise, and each best entrant and its pivot cell are fixed before the corresponding group draws. In particular for each fixed site i the mask satisfies equation (3) of that proof,
\[
 \mathbb E(G+Z_i)\lesssim Q_{\rm pass}/(Wn_0g).
\]
This also holds with the strengthened denominator \(Wrg\). A fixed optimal site that disappears for the first time is the designated best entrant at that level, so the charge covers its exclusion. The square errors used below are for individual pivot estimates before any selection of a candidate. With \(Q_j\) the unconditional expected variance spend at level j, let \(Z_{j,U}\) be the pivot excess in cell U, zero for an absent cell. The bounded number of pivots per cell and conditional estimate (2) give
\[
 \mathbb E\sum_U Z_{j,U}^2\lesssim Q_j/(d r^2).
\]
Indeed \(W_j n_j\gtrsim d r^2 M_j\), and summing over \(O(M_j)\) possible cells cancels only the last factor. Conditional inequalities use the conditional spend at the given stage. Their sum is integrated before using the global expected budget.

## A localized deterministic bound

Count a bounded number of sites per occupied cell, including all pivots and initial candidate positions, with duplicates. Call a position at level j good if its true gap is at most \(C_2\alpha_j\), for a sufficiently large fixed constant. Write \(U_j\) for the total of these good gaps, with **no** sample multipliers. The key pathwise bound for any starting level j is
\[
                  \sum_{k\ge j}U_k\lesssim B f_j .                 \tag{A}
\]
Survivors form nested subsets of sites. In the [chart proof of (9)–(10)](../../BanditLab/noisy_upper.md) every chart dyadic cube of side \(2^{-k}\) meets only a bounded number of relevant ambient cells. Use a fixed finite atlas of graph patches with Lipschitz inverses. The preimages of the active ambient cells at j can be covered in the charts by \(O(A_j)\) cubes of side comparable to \(2^{-j}\). Include a fixed enlargement. Thus every future chart cube containing a charged site, and every descendant on which its charge is spread, lies in a set of total chart volume \(O(f_j)\).

For clarity, in that proof the largest good gap in a chart cube of side h either is bounded by four times the local polynomial error \(E_Q\), or is charged to a descendant with \(|\max_X\mu-\mu|\) comparable to its supremum in the parent (reverse signs for losses). For the latter class the total pointwise density is \(O(B)\). At any point the first charging cube has a marked descendant at a fixed depth. After that depth all subsequent charging cubes lie inside this descendant. Their witnesses have gaps comparable to the nonzero absolute function gap at the point, and the inverse cell volumes sum geometrically up to \(O(B/|\text{gap}|)\). The first bounded number of densities is already \(O(B)\). The localized volume therefore costs \(O(B f_j)\).

For the small witnesses, the local error estimate at \(p=1\) gives \(\sum_Q E_Q^2\lesssim B^2/M_k^2\) at level k. Only \(O(f_j M_k)\) cubes matter. Their total is \(O(B\sqrt{f_j/M_k})\), summing to \(O(B\sqrt{f_j/M_j})=O(B f_j)\), since \(A_j\ge1\). This proves (A), including the terminal level.

Group j by dyadic ranges \(v/2<f_j\le v\), starting from a constant upper bound. Within a group apply (A) at its first j. No monotonicity of the fractions is required. The weighted cost in the group is \(O(r B\sqrt v)\). Summing over the groups proves
\[
                  \sum_j n_j U_j\lesssim r B.                      \tag{B}
\]

## Exceptional positions and halving

Every pivot and initial candidate is a survivor of the preceding level. The root is covered by oscillation. At later j, for a nongood position its large gap absorbs the deterministic multiple of \(\alpha_{j-1}\) in the preceding survival estimate. The remaining bound is a constant times the shared accumulated charge G plus that parent's \(Z_{j-1,U}\). Each parent has boundedly many children. The common charge costs at most
\[
 C r M\,\mathbb E G\lesssim r M g=rB ,
\]
using \(\sum_j A_j n_j\lesssim r M\) and the pass hypothesis. For the other term use Cauchy–Schwarz pathwise across the present positions. Its expected cost at j is at most
\[
 C r\sqrt{M_j}\left(\mathbb E\sum_U Z_{j-1,U}^2\right)^{1/2}
       \lesssim\sqrt{M_j Q_{j-1}/d}.
\]
This step avoids conditioning on a child surviving or on a future sample multiplier. The sum is \(O(\sqrt{M Q/d})=O(rB)\) by \(Q\le Wn_0g^2\le d M r^2g^2\).

It remains to pay repeated tournament probes. At any halving compare the retained and discarded positions by pairing them in score order. The true average gap increases by at most the current average absolute error. The probe and filler counts charged at stage h are \(O(A_j n_j2^{-h/4})\) in conditional expectation, with the same bound divided by the current list length for each position. Therefore, conditional averages followed by summation of a geometric tail charge the initial average at rate \(O(A_j n_j)\), already covered by (B) and the exceptional positions. For each earlier stage h, its average absolute error adds at most its value times \(C A_j n_j2^{-h/4}\). Its conditional second moment is at most
\[
 C\frac{\mathbb E[V_{jh}\mid\text{stage entry}]}
          {d A_j n_j^2\,2^{h/4}}
\]
by Jensen and (2), where \(V_{jh}\) is that stage's actual variance spend. Multiplication followed by Cauchy–Schwarz gives \(O(2^{-3h/8}\sqrt{M_j Q_j/d})\) in expectation. Summing gives \(O(rB)\).

Hence the initial pass costs \(O(rB)=O(Wg)\) including fillers. Later passes cost \(O(rB)=O(Mn_0g)\) excluding the interleaved finite policy. For the single-pass cap these are the needed total costs including the final commitment by (3). At zero variance use one pass with \(n_0=1,\ W=M=K\) and check all survivors once. For positive variance apply §§3–6 of [the spatial construction](SPATIAL.md), using the tight padding above in every pass. Their finite-policy bounds require only (3), the duration and the cost just proved. This establishes the critical extension without an additional factor from the spatial depth.
