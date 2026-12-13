# Optimal deterministic coefficients on a convex mean class

Write \(a\) for the deterministic instance, \(b=\max_i a_i\), \(J=\{i:a_i=b\}\), \(S=J^c\), \(g_i=b-a_i\). All logarithms without subscripts are natural. Define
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
Empty constraints give zero. Choose \(\eta>0\) with \(\mathcal M\subset[\eta,1-\eta]^K\) and put \(D=1/\eta\). On this box \(d\) is \(D\)-Lipschitz in its second argument, with \(|u-v|\le d(u,v)\le D\). Thus \(x_i=1/g_i\) is feasible since any challenger crossing \(b\) moves by more than its gap. Hence \(V\le |S|\le K-1\), and compact objective sublevels ensure attainment.

The same conclusion holds at any \(a\in\mathcal M\) for which \(a_J\) is interior to the projection \(P_J\mathcal M=\{v_J:v\in\mathcal M\}\) in \(\mathbb R^J\). The projection condition suffices because only the leaders need to be restored exactly in a nearby alternative. No coefficient claim outside these cases is needed for the uniform guarantee.

## Testing the constraints

Write \(F=\{v\in\mathcal M:v_J=a_J\}\). Keep only challengers \(k\in S\) with \(\max_F v_k>b\). For each retained \(k\), require
\[
 \min_{v\in F,\ v_k=b}\sum_{i\in S}x_i d(a_i,v_i)\ \ge 1 .
\]
Indeed a strict crossing can be moved toward \(a\) up to equality, reducing or preserving each term. Conversely every point with equality can be approximated by strict crossings by mixing with one such crossing. Each minimum is a convex optimization since \(d\) is the maximum of two convex logarithmic expressions. Screening for strict crossings matters even for an interior instance. For example, on \([.1,.9]\times[.1,.5]\) at \((.5,.3)\), the coefficient vanishes although the second arm can tie the first.

## Necessity

For any \(v\in F\) with \(\max_i v_i>b\), use independent coordinates and times with marginal mass \(\exp[-d(a_i,v_i)]\) at \(a_i\), putting remaining mass at 1 for increases or 0 for decreases. These laws have mean \(v\). Let \(N_i\) denote pulls of arm \(i\) through \(T\) and \(N_J=\sum_{j\in J}N_j\). Under the deterministic law the event \(A=\{N_J\ge T/2\}\) has probability tending to one by the required regret guarantee and fixed positive gaps on \(S\). Under the alternative it has probability \(O_v(T^{-1/2})\), since all leaders lose a fixed positive amount and \(Q\le T\). The relative entropy from the deterministic law of actions and observations to their alternative law equals \(\sum_{i\in S}\mathbb E_a N_i\, d(a_i,v_i)\) by conditioning on past actions and rewards. Binary data processing bounds this below by \(\Pr_a(A)\log(1/\Pr_v(A))-\log 2\ge (1/2-o(1))\log T\). Along a subsequence realizing the liminf regret coefficient, pass to a converging subsequence of the bounded vector \((2\mathbb E_a N_i/\log T)_{i\in S}\). Its limit satisfies every constraint, proving necessity.

## One policy

Set \(L=\log(eT)\), \(r=L^{-1/10}\), \(m=\lceil\sqrt L\rceil\), \(B=Km\), \(c=(\log 2)/2\). Use the given black box from the start whenever \(K+B>T\), \(2DKr>1/2\), \(B<6K\), or \(2cK/r+K>B/2\). These exceptions cover only bounded horizons for fixed \(K,\mathcal M\).

Play each arm once and freeze the observations as \(a\). Continue to the structured schedule only if \(a\in\mathcal M\), every positive gap is at least \(r\), and the closed sup-norm ball of radius \(r\) around \(a_J\) lies in \(P_J\mathcal M\). These tests form the gate. If the gate fails, immediately run the black box afresh for the remaining horizon.

Otherwise choose the first feasible nonnegative rational \(x\) in a fixed enumeration with objective at most \(V+r\le K\), giving \(\sum x_i\le K/r\). Upward rational approximation preserves feasibility, so the rational infimum equals \(V\). Within each leader pattern, violations for fixed rational vectors are countable unions of compact projections onto \(a\) by imposing closed positive margins on strict inequalities in the original formulation. Thus the countable infimum and selection are measurable.

Stop the following schedule on the first pull returning a value different from that arm's frozen observation. Include the triggering pull in the prefix and restart the black box on the remaining horizon.

Warm up with \(m\) further pulls per arm. Then use epochs \(e=0,1,\ldots\) of lengths \(t=B2^e\), truncating at the horizon. Set
\[
 \rho=(1-2DKr)^{-1},\qquad
 n_{ei}=\lfloor(e+1)c\rho x_i\rfloor-\lfloor ec\rho x_i\rfloor
 \quad(i\in S).
\]
Assign these counts, dividing all remaining slots evenly among \(J\) up to rounding. Independently permute each epoch uniformly. Since \(\sum_{i\in S} n_{ei}\le c\rho K/r+K\le B/2\), each leader gets at least \(t/(3K)\) slots in the full schedule.

At every fixed deterministic \(a\) satisfying the projection condition (in particular, every interior \(a\)), eventually the gate always passes, and there are no discrepancies. Regret is at most
\[
 K+B+c\rho(1+\log_2 T)(V+r),
\]
by telescoping counts. As \(B=o(\log T)\), \(\rho\to1\) and \(r\to0\), this gives the asserted limsup, including ties. The identical count estimate bounds apparent gap cost on every path passing the gate, uniformly by \(O_K(L)\).

## Uniform validity

Condition on the first observations passing the gate, fixing their values. Write \(\nu\) for the true mean and \(\delta=\max_i\nu_i-b\). For an epoch pull of arm \(i\) up to and including the triggering pull, regret is \(\delta+g_i+a_i-\nu_i\). Given the past and the chosen arm, \(|a_i-\nu_i|\le\Pr(Y_{si}\ne a_i)\) at time \(s\) by boundedness and independence. Thus these errors sum to at most one in expectation since the prefix contains at most one discrepancy. Initialization and warmup together cost at most \(K+B\). It remains to charge \(t\delta\) times the probability of reaching each epoch for \(\delta>0\). Expose the full hypothetical schedule ignoring termination, independently of all future rewards. Given the schedule, matches across times are independent. Reaching an epoch requires all earlier scheduled pulls including warmup to match. A pull of \(i\) matches with probability at most \(e^{-d_i}\), \(d_i=d(a_i,\nu_i)\), since match probability \(p\) must satisfy \(p a_i\le\nu_i\le p a_i+1-p\).

Let \(w=\max_{j\in J}|\nu_j-a_j|\). If \(w\ge r^3\delta\), the preceding epoch alone bounds survival for \(e\ge1\) by \(\exp[-tw/(6K)]\). The first epoch costs at most \(B\). For the others, \(\sum_t tw\exp[-tw/(6K)]=O_K(1)\) over doubling lengths by splitting at \(tw=1\). Thus their cost is \(O_K(\delta/w)=O_K(r^{-3})\).

Otherwise a true best arm lies in \(S\), with displacement at least \(r\). Put \(\lambda=2r^2\delta\) and prescribe
\[
 z_J=a_J-(1-\lambda)(\nu_J-a_J)/\lambda .
\]
Then \(\|z_J-a_J\|_\infty\le r/2\), so the gate ensures some completion \(z\in\mathcal M\). Thus \(v=(1-\lambda)\nu+\lambda z\) belongs to the class by convexity. We have \(v_J=a_J\), and for a true best arm \(k\), \(v_k\ge\nu_k-\lambda>b\) since \(\delta>\lambda\). Thus \(v\) qualifies in the program. By \(\|v-\nu\|_\infty\le\lambda\) and Lipschitz continuity,
\[
 \sum_{i\in S}x_i d_i\ge1-D\lambda K/r\ge 1/\rho\ge1/2 .
\]
Some \(i\) has \(x_i d_i\ge1/(2K)\), giving \(x_i\ge1/(2KD)\) and \(h=|\nu_i-a_i|\ge r/(2DK^2)\).

Take fixed \(H=\lceil 2KD/c\rceil+1\). Warmup survival is at most \(e^{-mr}\) using the true best arm. The first \(H\) epochs therefore cost at most \(2^H B e^{-mr}\). For \(e\ge H\), the first \(e-H\) epochs have combined match probability at most
\[
 \exp(KD-c(e-H))
\]
since \(\sum_{i\in S}\lfloor(e-H)c\rho x_i\rfloor d_i\ge c(e-H)-KD\). The last \(H\) completed epochs together contain at least one pull of the indicated \(i\), by differencing floors and using \(Hc\rho x_i\ge1\). Designate one before permutation. Its uniform slot in an epoch of length at least \(t/2^H\) gives match probability at most
\[
 (1+t h^2/(2^H Q))^{-1}
\]
interpreted as zero if \(Q=0\). Indeed, for slot \(s\) with variance \(q_s\) on that arm, Cauchy–Schwarz on mismatches yields \(h^2\le(q_s+h^2)\Pr(Y_{si}\ne a_i)\). Average the resulting concave bound \(q_s/(q_s+h^2)\) on match probability over the epoch and use \(\sum q_s\le Q\). These three blocks are independent conditional on initialization. Using \(\exp(-ce)=\sqrt{B/t}\) and \(\delta\le1\), the remaining cost is bounded by
\[
 C_{K,\mathcal M} e^{-mr}\sqrt B
 \sum_{t=B2^e}\frac{\sqrt t}{1+C'_{K,\mathcal M}tr^2/Q}
 \le C''_{K,\mathcal M}e^{-mr}\sqrt B\,\sqrt Q/r
 =O_{K,\mathcal M}(\sqrt Q).
\]
The dyadic sum splits into two geometric tails at \(Q/(C'r^2)\). Since \(mr\ge L^{2/5}\), the warmup absorbs all polynomial losses in \(L\). At either type of restart, conditioning on the stopping history leaves the suffix laws independent with the same mean and variance budget at most \(Q\). Adding the fresh guarantee therefore costs \(O_{K,\mathcal M}(L+\sqrt Q)\). This proves the uniform bound without a variance input.

## Coupled arms

Take \([.1,.9]^3\) cut by \(v_2+v_3\le .75\), and \(a=(.45,.35,.35)\). Raising arm 2 above .45 forces arm 3 below .30, and swapping arms gives the symmetric implication. The constraints reduce by monotonicity and limits to \(A x_2+B' x_3\ge1\) and its swap, where \(A=\log(.65/.55)\), \(B'=\log(.35/.30)\). Adding both inequalities gives \(x_2+x_3\ge 2/(A+B')\), attained by equal allocation, giving coefficient \(.10/(A+B')\), strictly below the box coefficient \(.10/A\).

Here the same result also covers the boundary instance \((.45,.375,.375)\). Its first coordinate lies inside the projected interval \([.1,.9]\). Substituting \(A=\log(.625/.55)\), \(B'=\log(.375/.30)\) gives coefficient \(.075/(A+B')\).
