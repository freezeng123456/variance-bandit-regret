# The second term on a fixed convex mean class

Use the independent exogenous model and the uniform unknown-budget guarantee
\(R_T\le C_{K,\mathcal M}(\log(eT)+\sqrt Q)\) of [the challenge](transfer/challenge.md).
All logarithms are natural. For a deterministic point \(a\in\mathcal M\), put
\(b=\max_i a_i\), \(J=\{i:a_i=b\}\), \(S=J^c\), \(g_i=b-a_i\).
Use the unit normalization
\[
 d(x,y)=\max\left\{\log\frac{1-x}{1-y},\log\frac{x}{y}\right\},
 \quad
 W(a)=\min_{u\ge0}\left\{\sum_{i\in S}g_i u_i:
   \sum_{i\in S}u_i d(a_i,z_i)\ge1\quad
   \forall z\in F,\ \max_i z_i>b\right\},
 \qquad
 F=\{z\in\mathcal M:z_J=a_J\}.
\]
Thus \(W=2V\) in the leading-coefficient convention of Juniper.

**Result.** With \(B(t)=\tfrac12\log t-\log\log t\), every admissible policy sequence satisfies
\[
 R_T(a)\ge W(a) B(T)-O_{a,\pi,K,\mathcal M}(1).
\]
A single admissible sequence simultaneously attains
\[
 R_T(a)= W(a) B(T)+O_{a,K,\mathcal M}(1)
\]
at every fixed deterministic point for which \(a_J\) is interior to the projection of \(\mathcal M\) onto \(J\), in particular every ordinary interior point. Empty constraints give zero. For an interior point \((b,x)\) of a two-arm box with \(b>x\) and arm two able to cross \(b\), the answer is
\[
 \frac{b-x}{\log((1-x)/(1-b))}
 \left(\tfrac12\log T-\log\log T\right)+O(1).
\]
If it can only tie or cannot tie, the pointwise cost is bounded. No universal additive constant is claimed because admissibility allows policy-dependent constants.

Choose \(D=1/\eta\) with \(\mathcal M\subset[\eta,1-\eta]^K\). Then \(d(x,y)\) is convex and \(D\)-Lipschitz in \(y\) on this box, with \(|y-x|\le d(x,y)\le D\). The mass at \(x\) for a bounded observation of mean \(y\) is at most \(e^{-d(x,y)}\), realized by placing the remaining mass at 0 or 1. Feasibility of \(u_i=1/g_i\) and compact objective sublevels imply \(W\le |S|\) and attainment.

## Lower bound uniform over tie points

For every \(k\in S\) with \(\max_F z_k>b\), choose one \(z^k\in F\) with \(m_k=z^k_k-b>0\). The constraints are equivalently imposed at all \(z\in F\) with \(z_k=b\), for these \(k\) only. Mix a tie toward \(z^k\) for necessity, and a strict challenger toward \(a\) until it ties for sufficiency, using convexity. If no such \(k\) exists the lower bound is immediate.

Write \(L=\log(eT)\), and take any of these ties. Under the alternative with mean
\(v=(1-1/L)z+z^k/L\), use independent two-point laws realizing maximal matching masses at \(a_i\).
Let \(N_i\) be the counts under the deterministic law and \(A=\{\sum_{j\in J}N_j\ge T/2\}\).
The uniform guarantee gives \(P_a(A)=1-O_a(L/T)\) and \(\sum_{i\in S}E_a N_i=O_a(L)\).
The alternative incurs regret at least \(T m_k/(2L)\) on \(A\) and has expected regret \(O(\sqrt T)\).
Thus \(P_v(A)\le C_a L/\sqrt T\) uniformly in the tie, since there are only finitely many \(k\). Matching the deterministic history for the same random tape and applying Jensen gives
\[
 P_v(A)\ge P_a(A)\exp\left[-\sum_{i\in S}E_a N_i\,d(a_i,v_i)/P_a(A)\right].
\]
Taking logarithms and replacing \(v\) by \(z\) costs at most \((D/L)\sum_{i\in S}E_aN_i=O_a(1)\).
Consequently \(\sum_{i\in S}E_aN_i\,d(a_i,z_i)\ge B(T)-C'_a\) simultaneously for all these ties. Dividing the expected counts by the positive right side for large \(T\) proves the claim.

## One schedule for all budgets

Set \(r=L^{-1/4}\), \(t_0=\lceil L\rceil\), \(t_e=2^e t_0\).
Use the given black box from the start for small horizons. Specifically require
\[
 K+t_0\le T,\quad \log t_0\ge 10,\quad
 2r^2+2DKr\le1/2,\quad
 (K/r)(\tfrac12\log t_0+\log(1/r))+K\le t_0/2 .
\]
These conditions eventually hold.

Pull every arm once and freeze the observed vector \(a\). Put \(s=\min_{i\in S}g_i\), or 1 when \(S\) is empty.
If \(a\notin\mathcal M\), \(s<r\), or the closed sup-norm ball of radius \(r\) around \(a_J\) is not contained in the projection of \(\mathcal M\) onto \(J\), restart the black box on the suffix.
Otherwise select a feasible \(u\) of cost at most \(W+1/L\le K\).
For measurability take the first such rational vector in a fixed enumeration. Rounding coordinates upward preserves feasibility. For fixed \(J,u\), violations are countable unions of compact projections after imposing closed positive margins on the two strict inequalities for a violating challenger and on the positive gaps. Hence the rational infimum and selection are measurable.

For \(t\ge t_0\) put
\[
 f(t)=B(t)+\log(1/s),\qquad n_{ei}=\lfloor u_i f(t_e)\rfloor\quad(i\in S),\quad n_{-1,i}=0.
\]
Epoch \(e\) lasts \(t_e\) rounds and gives arm \(i\in S\) exactly \(n_{ei}-n_{e-1,i}\) pulls. Divide remaining pulls as evenly as possible among \(J\). Independently permute each epoch uniformly, including the last one before truncation. Stop immediately after the first observation differing from its frozen value and restart the given policy on the remaining horizon.

Indeed \(\sum_i u_i\le K/s\), \(B(t)\ge\tfrac14\log t\) and \(1/4\le d B(t)/d\log t\le1/2\) for these epochs. The horizon conditions bound nonleader counts by \(t_e/2\) in epoch zero and all subsequent epochs. Every leader gets at least \(t_e/(3K)\) pulls in a full epoch. The last started epoch has \(t_e\le T+t_0\le2T\) by summing predecessors. Thus the apparent gap cost after freezing never exceeds
\[
 (W+1/L)\left[B(2T)+\log(1/s)\right]=O_K(L).
\]
Every fixed deterministic point under consideration eventually passes the gate. The same display plus initialization gives the desired pointwise upper bound, since \(s\) is then fixed and \(B(2T)-B(T)=O(1)\).

## Strict improvement pays for the subtraction

Condition on initialization and suppose the gate passed. Let \(\nu\) be the actual mean, \(\delta=\max_i\nu_i-b\) and \(w=\|\nu_J-a_J\|_\infty\).
On every reached prefix pull of arm \(i\) after freezing, regret equals
\(g_i+\delta+a_i-\nu_i\). The expected sum of the absolute errors is at most one because \(|a_i-\nu_i|\) is bounded by the conditional discrepancy probability, and the prefix includes at most one discrepancy. For \(\delta>0\) it remains to bound the sum of \(\delta t_e\) times epoch reach probabilities. Expose hypothetical complete schedules independently of the remaining observations.

If \(w\ge r^3\delta\), epoch zero costs at most \(t_0\). Every later epoch requires all pulls of a maximally displaced leader in the preceding epoch to match, of probability at most \(\exp[-t_e w/(6K)]\). Summing the dyadic series costs \(O_K(\delta/w)=O_K(r^{-3})=O_K(L)\).

Otherwise there is a nonleader \(k\) with \(\nu_k=b+\delta\). Put \(\lambda=2r^2\delta\) and choose \(z\in\mathcal M\) with
\[
 z_J=a_J-(1-\lambda)(\nu_J-a_J)/\lambda.
\]
Such a completion exists by the projection gate since the displacement is at most \(r/2\).
Then \(v=(1-\lambda)\nu+\lambda z\in F\), \(\|v-\nu\|_\infty\le\lambda\), and \(v_k-b\ge(1-2r^2)\delta>0\).
Write \(I(y)=\sum_{i\in S}u_i d(a_i,y_i)\).
On the segment from \(a\) to \(v\), the point at fraction \(\theta=g_k/(g_k+v_k-b)\) is a qualifying tie, so
\[
 1\le I((1-\theta)a+\theta v)\le\theta I(v).
\]
In particular,
\[
 I(\nu)\ge 1+(v_k-b)/g_k-D\lambda K/s
 \ge 1+(1-2r^2-2DKr)\delta\ge1+\delta/2 .
\]
This linear slack for strict improvement is essential. Merely ensuring \(I(\nu)\ge1\) would lose a factor of \(\log t\).

## Intermediate budgets

Some \(i\in S\) contributes \(u_i d(a_i,\nu_i)\ge1/K\), whence
\(u_i\ge 1/(KD)\) and \(h=|\nu_i-a_i|\ge s/(DK^2)\).
Fix an integer \(H>4KD/\log 2\). The first \(H+1\) epochs cost at most \(O_{K,\mathcal M}(t_0)\) in the remaining term.
For \(e\ge H+1\), abbreviate \(t=t_e\), \(t'=t_{e-H-1}=t/2^{H+1}\).
The probability of all matches through epoch \(e-H-1\) is bounded by
\[
 \exp[KD-f(t') I(\nu)]
 \le C_{K,\mathcal M}\,s\frac{\log t}{\sqrt t}\,
     \exp[-\delta\log t/8].
\]
Here floors cost at most \(KD\), \(f(t')\ge(\log t')/4\), and replacing \(t'\) by \(t\) in the final bound costs only a fixed factor.

In the following \(H\) completed epochs there is at least one pull of \(i\), since \(u_i(f(t_{e-1})-f(t'))>1\). Designate one before permutation. Its slot is uniform in an epoch of length at least \(t/2^H\).
At slot \(j\) with marginal variance \(q_j\) for this arm, Cauchy–Schwarz on the discrepancy event gives
\(h^2\le(q_j+h^2)P(Y_{ji}\ne a_i)\).
Averaging the concave match bound \(q_j/(q_j+h^2)\) over the uniform slot gives
\[
 P(\text{designated match})\le(1+c_{K,\mathcal M}ts^2/Q)^{-1}
\]
with value zero if \(Q=0\). The earlier matches and this single match are independent on the hypothetical schedule after initialization, as their time blocks and permutation randomness are disjoint. No conditioning on survival is used.

Multiplying both bounds, using \(\sup_{x\ge0} xe^{-x/8}<\infty\), the remaining epoch cost is at most
\[
 C_{K,\mathcal M}\sum_{t=t_e}\frac{s\sqrt t}{1+c_{K,\mathcal M}ts^2/Q}
 =O_{K,\mathcal M}(\sqrt Q).
\]
For positive \(Q\), split where \(ts^2/Q=1\) to obtain two geometric tails. The additive \(\log(1/s)\) in the counts supplies the factor \(s\) uniformly while remaining constant pointwise.

Finally the suffix restart, conditional on its stopping history, faces independent future vectors with the original common mean and budget at most \(Q\). Its cost is \(O_{K,\mathcal M}(L+\sqrt Q)\), completing the proof.
