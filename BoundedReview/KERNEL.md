# Realizing support families on a finite kernel domain

## Working brief

**Question.** Can kernel ellipsoids realize complete uniform support families, and can the three-pair clock determine a global supremum?
**Assumptions.** Fixed sites, a closed ellipsoid strictly inside the unit cube, fixed best mean under a challenger, and per-event costs equal to the gaps. A tie qualifies.
**Evidence.** A Euclidean simplex gives all complete uniform families with either a Gaussian or a Matérn kernel. A separate full-rank linear kernel has an exact global supremum given by the triangle clock.
**Obstacle.** The global construction uses negative correlations. Its conclusion does not transfer automatically to radial kernels.
**Next test.** Determine whether a radial Gram can force a strict separation at the global supremum. The conditional-variance calculation below also tests a proposed design directly.

## Definitions

For a positive-definite Gram matrix $G$ on labels $0,\ldots,K$, let
$$
 M=\{\tfrac12\mathbf1+x:x^\top G^{-1}x\le r^2\},
 \qquad r\max_i\sqrt{G_{ii}}<1/2.
$$
The coordinate bound follows by Cauchy–Schwarz. Relabel a unique maximizer as $0$.
A challenger has $y_0=x_0$ and $y_j\ge x_0$ for some $j>0$. Take the
inclusion-minimal members among the supports of $y-x$ for all challengers
in the ellipsoid. Denote the resulting family by $E(x)$ and use costs
$w_i=x_0-x_i$. Write $R(x)$ for the periodic discounted scheduling infimum of
[cover_clock.md](SCHEDULE.md), zero for an empty family. The claims
below are geometric and use the clock theorem there. A statistical rate
interpretation requires a separate reduction to that clock.

## Every complete uniform family from radial kernels

Take $K+1$ vertices of a regular simplex of side $d$ in $\mathbb R^K$,
for example $d(e_i-\mathbf1/(K+1))/\sqrt2$ in the sum-zero hyperplane.
Choose either $k(h)=\exp(-h^2/(2\ell^2))$ or the Matérn-$1/2$ kernel
$k(h)=\exp(-h/\ell)$, with $h$ Euclidean distance. Let $c=k(d)\in(0,1)$.
Then $G=(1-c)I+c\mathbf1\mathbf1^\top$. Fix $0<r<1/2$ and set
$$
 x_0=t>0,\qquad x_i=ct\quad(i>0).
$$
Its squared norm is $t^2$ since $x=tGe_0$. For any nonempty $S\subseteq[K]$ of
size $s$, the minimum squared norm of a challenger with changes confined
to $S$ is $t^2 A_s$, where
$$
 A_s=1+(1-c)\left(1-\frac{c}{1+c(K+1-s)}\right).
$$
Indeed, writing $y=x+u$ with $u$ supported on $S$ gives zero cross term.
The restricted precision matrix is
$$
 (G^{-1})_{SS}=\frac1{1-c}\left(I-\frac{c}{1+cK}\mathbf1\mathbf1^\top\right).
$$
Fix $u_j=z\ge (1-c)t$ on one chosen $j\in S$. Minimizing the positive
quadratic gives $u_i=cz/(1+c(K+1-s))$ for the other labels in $S$.
Substitution gives the displayed minimum at $z=(1-c)t$. The changes
are strictly positive on all of $S$.

Set $A_0=+\infty$. For $1\le m\le K$ choose
$$
 \frac r{\sqrt{A_{m-1}}}<t<\frac r{\sqrt{A_m}} .
$$
The interval is nonempty since $A_s$ decreases strictly, with $A_K>1$.
The true point is interior. No size below $m$ can qualify, while on
each $m$-set a slight increase of $z$ gives an interior challenger with
a strict new winner. Thus $E(x)=\binom{[K]}m$, even with strict alternatives.
The strict margins make this pattern stable under small changes of
the true point and of the positive-definite Gram. For excluded sets,
this follows by compactness of bounded ellipsoids and closed tie inequalities.
For included sets, retain the strict witness increments and use continuity.

The local value and the two hitting costs are therefore
$$
 R(x)=\frac{(1-c)t}{\log\lambda},\qquad
 \lambda^K=1+\sum_{j=0}^{m-1}\lambda^j,\qquad
 F=(1-c)tK/m,\qquad H=(1-c)t(K-m+1).
$$
For $K=3,m=2$ take $c=1/2$, $r=1/4$ and $t=r\sqrt{80/111}$.
Then $A_1=7/5>111/80>11/8=A_2$. The side lengths are
$\ell\sqrt{2\log2}$ and $\ell\log2$ respectively. The exact local
cost is $(t/2)/\log\lambda$ with $\lambda^3=\lambda+2$.

The simplex alone need not explain the global supremum. For these same
four sites, replacing $t$ by $r\sqrt{2/3}$ yields all singleton supports.
Its cost $3r\sqrt{2/3}/(2\log2)$ exceeds the displayed triangle value.

## An exact global separation for a full-rank linear kernel

Here $K=3$. Choose $r=1/4$, $\alpha=10^4$ and
$$
 G=(I+\alpha\mathbf1\mathbf1^\top)^{-1}
   =I-\frac{\alpha}{1+4\alpha}\mathbf1\mathbf1^\top .
$$
This is the ordinary linear kernel on the four rows of $G^{1/2}$,
with equal diagonal entries below one and negative off-diagonal entries.
In the remainder of this section use **normalized** centered values $x$
so that actual means are $\mathbf1/2+rx$. Thus
$$
 N(x)=\|x\|_2^2+\alpha(\textstyle\sum_i x_i)^2\le1.
$$
All costs within the proof use normalized gaps. Multiply by $r$ to return
to the original scale. Set $\beta=\alpha/(1+\alpha)$ and define
$$
 U(q)=\tfrac34+(\alpha+\tfrac14)(4q-3)^2,\qquad
 V(q)=2q^2+(q-1)^2+\beta(3q-1)^2.
$$
There is a unique solution $q_*\in(1/3,3/4)$ of $U(q_*)=V(q_*)$.
Put $g_*=U(q_*)^{-1/2}$ and let $\lambda>1$ solve $\lambda^3=\lambda+2$.
Then, in the original units,
$$
 \boxed{\displaystyle \sup_{\mu\in M:\,\text{unique best}}R(\mu)
 =\frac{r g_*}{\log\lambda}.}
$$
The same supremum is approached by interior true points with strict
interior witnesses for all minimal supports. Even the **global** hitting
bounds are separated strictly:
$$
 \frac{\sup F}{\log2}<\sup R<\frac{\sup H}{\log2}.
$$

### Triangle optimum

Write $t=x_0$ and $a,b,c$ for the three normalized gaps. Suppose the
minimal family consists of the three pairs. Let $g=(a+b+c)/3$.
Averaging over permutations of the off-top sites makes the true vector
$(t,t-g,t-g,t-g)$ feasible by convexity. For each possible unchanged
off-top label, choose a pair witness and permute its off-top coordinates
so the unchanged label is second among them and a challenger at least
$t$ is first. Averaging the three witnesses yields a feasible vector
$(t,z,t-g,h)$ with $z\ge t$. By symmetry and concavity of the clock
cost in the weights (an infimum of linear functions), the normalized
rate for the original triangle is at most $g/\log\lambda$.

With $q=t/g$, the averaged true norm squared is $g^2 U(q)$.
For $q\ge1/3$, the minimum witness norm squared is $g^2 V(q)$:
minimizing over $h$ gives $h=-\beta(2t-g+z)$ and the resulting quadratic
in $z$ is minimized on $[t,\infty)$ at $t$. Its derivative there is
$2[t+\beta(3t-g)]\ge0$. On $[1/3,3/4]$, $U$ strictly decreases and
$V$ strictly increases, with opposite order at the two endpoints.
For $q<1/3$ the true norm alone costs more per $g^2$ than at $q_*$,
and for $q>3/4$ the witness norm does. Consequently $g\le g_*$.

Conversely the symmetric true vector at $t=q_*g_*$ and the minimizing
witnesses above are feasible. In particular
$$
 g_*\ge 1/\sqrt{V(3/4)}\ge 2/\sqrt{11}>3/5 .
$$
Every feasible vector has coordinate sum in $[-\delta,\delta]$,
$\delta=1/\sqrt\alpha=1/100$. Hence any singleton challenger requires
a gap at most $2\delta$, ruling these out. This realizes exactly the
triangle. Scaling all centered values by a common factor tending to one
from below makes both the true point and the witnesses interior. A small
further increase of the tied coordinate gives strict witnesses on the
same supports. The singleton exclusion persists.

### All competing families

Let $S=4t-a-b-c$, so $|S|\le\delta$. Whenever a pair can challenge
while the fixed off-top gap is $c$, the witness, up to permutation, has
the form $(t,t+u,t-c,S'-3t+c-u)$ for $u\ge0$, $|S'|\le\delta$.
Subtracting $S'$ from its last coordinate gives a vector of Euclidean
norm at most $1+\delta$. Its squared norm is
$$
 4t^2+2(c-2t)^2+2(4t-c)u+2u^2 .
$$
Since $4t-c\ge-\delta$, we have
$$
 4t^2+2(c-2t)^2\le B^2,\qquad B^2=(1+\delta)^2+\delta^2/2.
 \tag{1}
$$
All nontriangle families have normalized integral hitting cost $H<0.95$.
To check this, the empty family is immediate and the remaining possibilities
are exhaustive by inclusion minimality.

* If there are only singletons then $H\le6\delta$. If a singleton of
  gap $c$ coexists with another type, it must be the complementary pair.
  Here $c\le2\delta$, and (1), by completing the square, implies
  $2t\le B/\sqrt3+2c/3$. Thus
  $H=c+\min(a,b)\le2t+\delta/2+c/2\le B/\sqrt3+17\delta/6$.
* With a single pair and no singleton,
  $H\le(4t+\delta-c)/2\le\sqrt{3/8}\,B+\delta/2$ by (1) and
  Cauchy–Schwarz.
* With two pairs sharing the label of gap $a$,
  $H=\min(a,b+c)\le2t+\delta/2$.
  Apply (1) to both $b,c$ to get
  $a\le\delta+\sqrt{2(B^2-4t^2)}$.
  Taking the smaller bound gives $H\le\sqrt{2/3}\,B+\delta$,
  by splitting at $2t=\sqrt{2/3}\,B$.
* If the full triple is minimal it is the only set. Its witness has
  two coordinates at least $t$, so $t\le1/\sqrt2$ (also true if $t<0$).
  Hence $H\le(2\sqrt2+\delta)/3<0.95$.

By contrast $g_*\log2/\log\lambda>0.96$, since
$g_*>3/5$ and $\lambda<1.53$ with $1.53^8<2^5$.
The universal upper bound $R\le H/\log2$ now proves global optimality.
For the fractional separation, every triangle has
$F\le3g_*/2<0.95$ by the uniform half-cover,
$q_*>0.74$ and $V(0.74)>2.6$. Other families have $F\le H<0.95$.
For the integral separation, the maximizing triangle has $H=2g_*$
and $2/\log2>1/\log\lambda$ since $\lambda>\sqrt2$.
All comparisons persist after restoring the scale $r$.
