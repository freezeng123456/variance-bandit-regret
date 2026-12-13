# Optimal deterministic coefficients on a convex mean class

Write \(a\) for the deterministic instance, \(b=\max_i a_i\), \(J=\{i:a_i=b\}\), \(S=J^c\), \(g_i=b-a_i\). Define
\[
 d(u,v)=
 \begin{cases}\log((1-u)/(1-v))&v\ge u,\\
 \log(u/v)&v<u.\end{cases}
\]
The answer at every interior \(a\) is **\(V(a)/2\)**, where
\[
 V(a)=\min_{x\in\mathbb R_+^S}\Big\{\sum_{i\in S}g_i x_i:
 \ \sum_{i\in S}x_i d(a_i,v_i)\ge1\quad
 \forall v\in\mathcal M,\ v_J=a_J,\ \max_i v_i>b\Big\}.
\]
Empty constraints give zero. Choose \(\eta>0\) with \(\mathcal M\subset[\eta,1-\eta]^K\) and put \(D=1/\eta\). On this box \(d\) is \(D\)-Lipschitz in its second argument, with \(|u-v|\le d(u,v)\le D\). Thus \(x_i=1/g_i\) is feasible, \(V\le K\), and compact objective sublevels ensure attainment.

## Necessity

For any displayed alternative \(v\), use independent coordinates and times with marginal mass \(\exp[-d(a_i,v_i)]\) at \(a_i\), putting remaining mass at 1 for increases or 0 for decreases. These laws have mean \(v\). Under the deterministic law the event \(A=\{N_J\ge T/2\}\) has probability tending to one by the required regret guarantee and fixed positive gaps on \(S\). Under the alternative it has probability \(O_v(T^{-1/2})\), since all leaders lose a fixed positive amount and \(Q\le T\). The relative entropy from the deterministic observation history to the alternative equals \(\sum_{i\in S}\mathbb E_a N_i\, d(a_i,v_i)\) by conditioning on past actions and rewards. Binary data processing gives at least \((1/2-o(1))\log T\). Along a subsequence realizing the liminf regret coefficient, pass to a converging subsequence of the bounded vector \(2\mathbb E_a N_S/\log T\). Its limit satisfies every constraint, proving necessity.

## One policy

Set \(L=\log(eT)\), \(r=L^{-1/10}\), \(m=\lceil\sqrt L\rceil\), \(B=Km\), \(c=(\log 2)/2\). Use the given black box for bounded small horizons, taking the threshold depending only on \(K,\mathcal M\) sufficiently large for the inequalities below.

Play each arm once and freeze the observations as \(a\). On any subsequent discrepancy, include that pull and restart the black box on the remaining horizon. If the closed sup-norm ball of radius \(r\) around \(a\) is not contained in \(\mathcal M\), or any positive gap is below \(r\), use the supplied unstructured exogenous epoch policy from these initial observations. Its conditional prefix bound is uniform.

Otherwise choose an optimizer \(x\), so \(\sum x_i\le K/r\). Measurability can also be obtained by taking a feasible nonnegative rational vector of objective at most \(V+r\) and at most \(K\) (if needed allow \(K+1\) and replace \(K\) in the allocation estimates by \(K+1\)). Indeed upward rational approximation preserves feasibility. Within each leader pattern, violations for fixed rational vectors are countable unions of compact projections by imposing closed positive margins on strict inequalities. Thus countable near-minimization is measurable.

Warm up with \(m\) further pulls per arm. Then use epochs \(e=0,1,\ldots\) of lengths \(t=B2^e\), truncating at the horizon. Set
\[
 \rho=(1-2DKr)^{-1},\qquad
 n_{ei}=\lfloor(e+1)c\rho x_i\rfloor-\lfloor ec\rho x_i\rfloor
 \quad(i\in S).
\]
Assign these counts, dividing all remaining slots evenly among \(J\) up to rounding. Independently permute each epoch uniformly. Since \(c\rho K/r+K=o(B)\), each leader gets at least \(t/(3K)\) slots. Here and below one may use \(K+1\) in place of \(K\) throughout the estimates and inflation formula for rational near-minimization.

At fixed interior deterministic \(a\), eventually the gate always passes, and there are no discrepancies. Regret is at most
\[
 K+B+c\rho(1+\log_2 T)(V+r),
\]
giving the asserted limsup, including ties. This also bounds apparent gap cost uniformly by \(O_K(L)\).

## Uniform validity

Condition on the first observations. Write \(\nu\) for the true mean and \(\delta=\max_i\nu_i-b\). For a prefix pull of \(i\), regret is \(\delta+g_i+a_i-\nu_i\). The last term in absolute value is bounded by the conditional discrepancy probability, totaling at most one in expectation. Initialization and warmup together cost at most \(K+B\). It remains to charge \(t\delta\) times the probability of reaching each epoch for \(\delta>0\). Use hypothetical independent schedules ignoring termination. Given the schedule, matches across times are independent. A pull of \(i\) matches with probability at most \(e^{-d_i}\), \(d_i=d(a_i,\nu_i)\), by boundedness and the mean.

Let \(w=\max_{j\in J}|\nu_j-a_j|\). If \(w\ge r^3\delta\), the preceding epoch alone bounds survival for \(e\ge1\) by \(\exp[-tw/(6K)]\). Dyadic summation gives cost \(O_K(B+r^{-3})\), splitting at \(tw=1\).

Otherwise a true best arm lies in \(S\), with displacement at least \(r\). Put \(\lambda=2r^2\delta\) and choose \(z_S=a_S\),
\[
 z_J=a_J-(1-\lambda)(\nu_J-a_J)/\lambda .
\]
Then \(\|z-a\|_\infty\le r/2\), so \(v=(1-\lambda)\nu+\lambda z\) belongs to the class by convexity. Its leaders equal \(a_J\), and its true-best coordinate exceeds \(b\) since \(\delta>\lambda\). Consequently
\[
 \sum_{i\in S}x_i d_i\ge1-D\lambda K/r\ge 1/\rho\ge1/2 .
\]
Some \(i\) has \(x_i d_i\ge1/(2K)\), giving \(x_i\ge1/(2KD)\) and \(h=|\nu_i-a_i|\ge r/(2DK^2)\).

Take fixed \(H=\lceil 2KD/c\rceil+1\). Warmup survival is at most \(e^{-mr}\) using the true best arm. The first \(H\) epochs therefore cost at most \(2^H B e^{-mr}\). For \(e\ge H\), the first \(e-H\) epochs have combined match probability at most
\[
 \exp(KD-c(e-H))
\]
by cumulative rounding and the inflated information constraint. The last \(H\) completed epochs together contain at least one pull of the indicated \(i\). Designate one before permutation. Its uniform slot in an epoch of length at least \(t/2^H\) gives match probability at most
\[
 (1+t h^2/(2^H Q))^{-1}
\]
by the supplied variance match inequality and concavity, interpreted as zero if \(Q=0\). These three blocks are independent conditional on initialization. Thus remaining cost is bounded by
\[
 C_{K,\mathcal M} e^{-mr}\sqrt B
 \sum_{t=B2^e}\frac{\sqrt t}{1+C'_{K,\mathcal M}tr^2/Q}
 \le C''_{K,\mathcal M}e^{-mr}\sqrt B\,\sqrt Q/r
 =O_{K,\mathcal M}(\sqrt Q).
\]
The dyadic sum splits into two geometric tails at \(Q/(C'r^2)\). The warmup absorbs all polynomial losses in \(L\). Independence preserves the suffix guarantee at restart. This proves the uniform bound without a variance input.

## Example

Take \([.1,.9]^3\) cut by \(v_2+v_3\le .75\), and \(a=(.45,.35,.35)\). Raising arm 2 above .45 forces arm 3 below .30, and conversely. The constraints reduce by monotonicity and limits to \(A x_2+B' x_3\ge1\) and its swap, where \(A=\log(.65/.55)\), \(B'=\log(.35/.30)\). Equal allocation is optimal, giving coefficient \(.10/(A+B')\), strictly below the box coefficient \(.10/A\).
