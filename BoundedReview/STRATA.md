# Exact profiles on sign strata and finite scheduling

Companion to [PROFILE.md](PROFILE.md). This is a deterministic result about the mean class and the covering problem.

## Result

Fix a compact semialgebraic \(\mathcal M\subset(0,1)^K\), a target \(\mu\in\mathcal M\), its top set \(Z\), common top value \(b\), and remaining labels \(J\). Use
\[
 H=\max_{i\in Z}|\nu_i-b|,\qquad
 g=(\max_{j\in J}\nu_j-b)_+,\qquad h_i=|\nu_i-\mu_i|.
\]
If \(J=\varnothing\), use empty profiles and price zero throughout. Otherwise put \(p=1+|J|\). Write \(P_\mu\subset[0,1]^p\) for the limits \(y=(a,\beta)\) of
\[
 y_t=-\log_t\big(g,\ (\max(h_i,t^{-1}))_{i\in J}\big)
\]
along sequences \(t\to\infty,\ \nu\in\mathcal M,\ g>0,\ H\le t^{-1+o(1)}\). Only the limit of the first coordinate must lie in the cube.

* A finite list of polynomials in \(\mu\) partitions \(\mathcal M\) by signs, including zero. Within every part, \(Z\) and \(P_\mu\) are constant. Each profile set is a finite union of closed rational polytopes, possibly empty.
* Let \(\kappa\ge1\) bound both magnitudes and reciprocal magnitudes of all **nonzero** sign polynomials at the target. For \(y_t\) in the cube with \(H\le t^{-1+\delta}\), \(\delta\ge0\), the distance to \(P_\mu\) in the maximum norm is at most
\[
 C\big(\delta+\log(2\kappa)/\log t\big)
\]
whenever the parenthesis is smaller than a positive class constant. Empty \(P_\mu\) then forbids such \(y_t\). Conversely every \(y\in P_\mu\) has witnesses at every \(t\ge(2\kappa)^C\) with \(H\le 1/t\) and \(\|y_t-y\|_\infty\le C\log(2\kappa)/\log t\). Here and below \(C\) may increase and depends only on the fixed description of the class. Compact subsets of a sign part have bounded \(\kappa\).
* For each part and each integer \(m\ge1\), a finite computable menu of period \(L=m\log 2\) lists approximates the optimum to additive \(O(K/m)\), uniformly for all prices in \([0,1]^J\). Each list can give margin \(2^{-m}\). Thus arbitrarily small positive gaps pose no obstruction to the finiteness of a common menu at fixed accuracy.

Computation uses [effective real quantifier elimination, Basu §§2.1 and 2.5](https://arxiv.org/pdf/1409.1534), with effective arithmetic and signs for the defining coefficients, for instance rational or real algebraic input. For arbitrary real coefficients the structural statement still holds. A bare real number without a representation supporting signs does not furnish that algorithmic input.

## Eliminate before taking limits

Include \(\mu_i-\mu_j\) in the sign list and work with each possible nonempty \(Z\), taking \(b\) from any one of its coordinates. For \(y=(a,\beta)\in[0,1]^p\) and \(z\in[0,1]\), let \(F_t(\mu,y,z)\) mean existence of \(\nu\in\mathcal M\) satisfying
\[
 H\le t^{-1+z},\qquad
 t^{-a-z}\le g\le t^{-a+z},\qquad
 t^{-\beta_i-z}\le \max(h_i,t^{-1})\le t^{-\beta_i+z}\quad(i\in J).
 \tag{1}
\]
The left bound on \(g\) excludes exact ties at the alternative. Clipping allows \(h_i=0\) at exponent one.

Treat every power of \(t\), including \(t^{-1}\), as a distinct positive scalar input before substitution. Eliminate \(\nu\) by [real quantifier elimination, see Theorem 4.8 and the following discussion](https://hankyang.seas.harvard.edu/Semidefinite/SOS.html). Maxima, absolute values and class membership use polynomial sign conditions. After substitution every tested polynomial is a sum
\[
 \sum_j c_j(\mu)t^{\ell_j(y,z)}
\]
with integer affine \(\ell_j\). Include all subset sums of coefficients within each polynomial in the sign list. On an exponent cell defined by the weak ordering, including all ties, of the \(\ell_j\), group equal exponents. The highest block with nonzero coefficient sum fixes the eventual sign. If none survives, the sum is identically zero. This handles cancellation, including on lower-dimensional faces.

On a fixed target sign part, let \(A\subset[0,1]^{p+1}\) consist of points where (1) is eventually true for fixed arguments. This is a union of finitely many relatively open rational polyhedral cells, taking cube faces separately. Write \(\overline A\) for its closure. Then
\[
 P_\mu=\{y:(y,0)\in\overline A\}.
 \tag{2}
\]
Indeed a realizing sequence gives (1) for the fixed \(y\) and any fixed \(z>0\) in the cube at unbounded scales, hence eventually. Conversely approach \((y,0)\) by points of \(A\), choosing one increasingly large scale and a witness for each. The first coordinate of an actual witness can exceed one by a vanishing amount, as the definition permits. Taking closures cell by cell proves the rational polytope claim.

The version with only \(H\le t^{-1+z},\ g\ge t^{-a-z},\ h_i\le t^{-\beta_i+z}\) gives precisely
\[
 D_\mu=\{(a,\beta)\in[0,1]^p:\exists(a',\beta')\in P_\mu,\quad
                         a'\le a,\ \beta'\ge\beta\}.
\]
For the forward inclusion extract a limit of actual exponents as \(z\downarrow0\) along increasingly large feasible scales. The lower bound on \(g\) keeps the first coordinate bounded. The reverse follows from (1) and (2). This closure imposes exactly the same scheduling inequalities since increasing \(a\) lowers demand and decreasing \(\beta\) raises supply. Every profile, exact or in this closure, has some \(\beta_i=0\). Along a subsequence one fixed outsider wins over \(b\) and must move by at least its positive gap.

## A uniform finite-scale bound

Here is an elementary way to quantify (2) without requiring a uniform leading monomial at nearby exponent ties. Let \(N\ge1\) bound the number of terms per polynomial, and \(D\ge1\) bound the total number of nonidentically-zero differences between exponent forms within polynomials. Set
\[
 u=\frac{\log(2N\kappa^2)}{\log t},\qquad r=4D u.
\]
Whenever every such difference has magnitude at least \(u\), all signs at that scale agree with the eventual signs. Within a polynomial the sum of the magnitudes of the lower blocks divided by the magnitude of the leading nonzero block is at most \(N\kappa^2 t^{-u}\le1/2\). Identical forms are always grouped.

If \(r\le1\), any axis-parallel box of side \(r\) in the exponent cube contains a point with those separations. A nonconstant difference has an integer slope of magnitude at least one along some coordinate, so its excluded strip occupies at most \(2u/r\) of the box by slicing. A nonzero constant difference has magnitude at least one. The union of the strips occupies at most half the box.

Let \(\lambda>0\) be the smallest strictly positive last coordinate of a vertex among **all** closed cells of the arrangement in the cube, taking 1 if necessary. If \((y',z')\in\overline A\) and \(z'<\lambda\), then
\[
 \operatorname{dist}_\infty(y',P_\mu)\le z'/\lambda .
\]
Choose a closed cell from \(\overline A\) containing that point. In a convex combination of its vertices the weight on positive-height vertices is at most \(z'/\lambda<1\). Renormalize the remaining weights. This produces a point on its zero face and moves \(y'\) by at most \(z'/\lambda\).

Given a finite-scale witness as in the result, choose a side-\(r\) box of \(y'\) within the cube and distance \(r\) of \(y_t\), with \(z'\in[\delta+r,\delta+2r]\). Take \(\delta+2r<\lambda\). The original witness satisfies (1) throughout this box. A separated point therefore belongs to \(A\). The distance bound is \(r+(\delta+2r)/\lambda\).

For the converse, at scale \(s\) use \(r_s=4D\log(2N\kappa^2)/\log s\). If \(y\in P_\mu\), all \(y'\) within \(r_s\) of \(y\) in the cube and \(2r_s\le z'\le3r_s\) belong to \(A\), by eventual feasibility at \((y,r_s)\). For \(3r_s\le1\) choose a separated point in this box. At scale \(s\) this gives an actual witness with \(H\le s^{-1+3r_s}\) and exponents within \(4r_s\) of \(y\). Set \(B=4D\log(2N\kappa^2)\) and \(s=t\exp(3B)\). Then \(H\le1/t\). For each component before changing the clipping floor, the log error relative to its predicted power of \(t\) is at most \(4B+3B\) since all entries of \(y\) lie in \([0,1]\). Changing the clipping floor from \(1/s\) to \(1/t\) cannot increase that error since the predicted change is at least \(1/t\). This proves the claim. Constants can be maximized over the finitely many choices of \(Z\).

Uniformity over a whole open sign part need not hold. Take \(\mathcal M=\{(1/2,v):1/4\le v\le3/4\}\) and targets \((1/2,1/2-q)\) with small \(q>0\). Their profiles have \(\beta_2=0\). Taking \(q=t^{-1/2}\) and alternative \(v=1/2+q\) gives finite-scale exponents tending to \((1/2,1/2)\) with \(H=0\). Any finite polynomial sign partition is constant along a sufficiently short punctured segment of these targets.

## A finite, price-independent menu

Use \(P=P_\mu\) and nonnegative prices \(w_i\le1\), \(W=\sum_i w_i\). In the periodic problem a list of events \((s_k,i_k)\) with past periods included must satisfy
\[
 \sum_{s_k<x}(e^{s_k-x}-2\beta_{i_k})_+\ \ge\ 1-a
 \qquad ((a,\beta)\in P,\ x\in\mathbb R).
 \tag{3}
\]
This is the left-limit form. Write \(R\) for the infimal rate. Cover instead \(0<x\le L\) with events in \([0,L)\) only. Call the minimum cost \(C_L\). The finite menu construction below proves attainment. For \(L=m\log 2\),
\[
 \frac{C_L-W}{L+1}\le R\le\frac{C_L}{L},\qquad
 R\le W/\log 2.
 \tag{4}
\]
The periodized finite list has the preceding period covering each seam. For the opposite direction choose a uniform starting phase of a list of rate \(q\). The expected interval cost is \(Lq\), and the expected weighted untruncated past load at the start is \(q\), since each unit event has integral one. Replace each label's past by the ceiling of its untruncated load in time-zero events. The inequality
\((dv-c)_+\le d(v-c)_+\) for \(d,v\in[0,1],c\ge0\)
guarantees dominance in the future. This costs at most \(W\) above the weighted initial load. Average and take the infimum. The last bound uses every label at spacing \(\log 2\) and the existence of a zero component in \(\beta\).

For a fixed finite word of labels set \(x_j=e^{s_j}\), \(1\le x_1\le\cdots\le x_n<2^m\), and \(x_{n+1}=2^m\). Test only \(x_j>1\), including the last endpoint, by
\[
 \forall(a,\beta)\in P,\qquad
 \sum_{k<j}(x_k-2x_j\beta_{i_k})_+ \ge x_j(1-a).
 \tag{5}
\]
The first event at a tied time enforces its left limit. Additional events there only increase the sum. Between events all terms decrease. For each polytope of \(P\), failure of (5) is an existential rational **linear** test in the \(x\)'s and auxiliary variables. Replace \(a,\beta\) by \(v=x_j a,\ u=x_j\beta\) and multiply the polytope inequalities by \(x_j>0\). Require \(r_k\ge0,\ r_k\ge x_k-2u_{i_k}\) and \(\sum_{k<j} r_k<x_j-v\). Projecting the failure sets and taking complements gives a finite rational linear feasibility algorithm. Rational \(x_j\) suffice, so the event times can be encoded as logarithms of rationals. For positive fixed prices one could stop after enumerating all words costing at most \((m+1)W\), using two copies at zero and one at each interior multiple of \(\log 2\) for every label.

To make the menu independent of a lower bound on prices, first decide if coverage is possible with prescribed finite upper bounds on counts for a subset \(I\subseteq J\) and no count bounds on \(F=J\setminus I\). Enumerate the finitely many words on \(I\) satisfying the caps. Use (5) for these words with profiles restricted to
\[
 P_c=\{(a,\beta)\in P:\beta_i\ge c\text{ for every }i\in F\}
\]
for **some common** \(0\le c<1/2\). This is decidable by real quantifier elimination, with \(c\) a variable. A successful \(c\) may be increased to a rational value still below \(1/2\), after which the linear algorithm applies.

Necessity follows from a finite covering list. At each strictly positive capped event time and at \(L\), all strictly earlier uncapped events have discount at most some common \(d<1\) by finiteness. Use zero if there are none. At \(c=d/2\) their contributions vanish on \(P_c\), so the capped word alone passes the required tests. Conversely, for \(\beta_i<c\) on an uncapped label, place repeated copies of this label on a grid starting at zero with consecutive ratios in exponential time at most a rational \(q>1\) satisfying \(q^{-1}>2c\), including the last ratio to \(2^m\). At every left limit in \((0,L]\), at least \(\lceil1/(q^{-1}-2c)\rceil\) copies at the latest strictly earlier grid point suffice to cover the entire demand. Do this for every uncapped label. Other profiles are already covered. The test therefore produces a finite witness whenever a box of count bounds is feasible.

Start with an empty menu. Search for a feasible count vector outside the coordinatewise upward closure of those already stored. This complement is a finite union of boxes of the preceding form. Indeed, for each stored vector one coordinate must be strictly smaller, and one can enumerate all choices of those coordinates. Discard boxes with negative bounds. If the search succeeds store one witness and repeat. This terminates by [Dickson's lemma, Theorem 4.3](https://hankyang.seas.harvard.edu/Semidefinite/SOS.html). Directly, every infinite sequence in the nonnegative integers has an infinite nondecreasing subsequence, by repetition of a value or extraction of successively larger values. Apply this one coordinate at a time. The resulting comparable pair would contradict the exclusion rule.

At termination every feasible count vector dominates a stored one. Thus \(C_L\) is the minimum of finitely many linear forms in the prices, including prices equal to zero. Add one extra event of every label at time zero of each period for margin \(2^{-m}\) on all profiles. By (4) the resulting minimum rate lies between \(R\) and
\[
 R+\frac{R+2W}{m\log 2}\ \le\
 R+\frac{K(2+1/\log 2)}{m\log 2}.
\]
For empty \(P\) the unconstrained minimum is zero and the added events can be omitted. If only \(a=1\) occurs they give the stated margin at the displayed small cost. The finite minima also prove continuity of \(R\) in prices on the closed cube by uniform approximation. For a menu with maximum count \(n_*\), choosing by approximate prices with maximum error \(\xi\) adds at most \(2n_*\xi/L\) to its true minimum rate. No efficiency bound or uniform count bound as \(m\to\infty\) is asserted.
