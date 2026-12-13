# A covering clock with partial retention

A periodic schedule pays $w_i>0$ for each event on label $i$.
Each set $D$ has load $z_D$, which decays at speed $-z_D$ and
jumps to $1+\theta z_D$ on hits $i\in D$, with $0<\theta<1$.
Use the solution from the infinite past. Require $z_D\ge1$ everywhere,
including left limits. Write $R$ for the infimum cost per unit time,
$H,F$ for integral and fractional hitting costs, and
$h_j=1+\theta+\cdots+\theta^{j-1}$. Each load is bounded above by
$1/(1-\theta)$, so every hit weakly increases the affected loads.
Coincident hits may be ordered arbitrarily.

## A sharp bound in terms of integral hitting cost

For any nonempty family of nonempty sets of maximum size $m$,
$$
 \max\{F/\log(1+\theta),H/\log h_{m+1}\}
 \le R\le H/\log(1+\theta).
$$
Both outer factors multiplying $H$ are best possible. The upper bound
comes from repeating a hitting set every $\log(1+\theta)$ and is
sharp for a single set. For the fractional lower bound, $\log z_D$
falls at unit speed between hits and gains at most $\log(1+\theta)$
per hit. The event counts times $\log(1+\theta)$ divided by the
period form a fractional cover.

For the other lower bound give each event $L=\log h_{m+1}$ units of
service on its label's private unit-speed queue. A label is busy at $t$
if, for some $k\ge1$, the $k$-th most recent event on that label was
less than $kL$ time units ago. This definition handles overload. Over a
period of length $P$ with $n_i$ events on label $i$, busy time is at most
$n_iL$. This is immediate if $n_iL\ge P$. With no events the label is idle. Otherwise the remaining work
is the positive part of the maximum of $kL$ minus the age of event $k$
over the last $n_i$ events, since extending by a whole period reduces
this difference. It jumps by $L$ per hit and falls at speed one when
positive, giving the claim by periodicity.

Off a countable set of times, if $D$ contains no busy label, the
$k$-th most recent event of each label in $D$ has age strictly
larger than $kL$, with missing events treated as infinitely old.
In the merged history, events numbered $(k-1)m+1$ through $km$
in order of recency therefore all have age larger than $kL$.
The load is strictly less than
$$
 \sum_{k\ge1} h_m\theta^{(k-1)m} e^{-kL}
 =\frac{h_m}{h_{m+1}-\theta^m}=1.
$$
Thus busy labels hit every set almost everywhere. Integrating their
cost gives $PH\le L\sum_i w_i n_i$.

## Complete families and the triangle

For all $m$-sets on $K$ labels with unit costs, let $\lambda>1$ solve
$$
 \lambda^K=\theta^m+\sum_{j=0}^{m-1}\theta^{m-1-j}\lambda^j.
$$
Dividing by $\lambda^K$ gives a strictly decreasing right side,
greater than one at 1 and tending to zero. Cycling through all labels
at spacing $\log\lambda$ is feasible. Just before any event, the least
load uses the $m$ labels with oldest last events. Indeed their merged
history has the largest ordered ages in each previous block of $K$
events. The load is
$$
 \frac{\sum_{j=0}^{m-1}\theta^{m-1-j}\lambda^j}
 {\lambda^K-\theta^m}=1.
$$
Since $\lambda^K\ge h_{m+1}$, we have
$$
 \frac{K-m+1}{\log h_{m+1}}
 \le R\le\frac1{\log\lambda}\le\frac K{\log h_{m+1}} .
$$
This proves the claimed sharpness for each fixed $m$ as $K\to\infty$,
and identifies the equivalent whenever $m=o(K)$, uniformly over
$0<\theta<1$. Since $F=K/m$, the ratio $R/F$ approaches
$m/\log h_{m+1}$ for fixed $m$.

**Exact case $m=K-1$.** The cyclic schedule is optimal. In particular
the triangle has
$$
 R=1/\log\lambda,\qquad \lambda^3=\lambda+\theta+\theta^2 .
$$
Writing $u=1+\theta$, the cubic at $u^{1/2}$ is
$\theta(\sqrt u-u)<0$ and at $u^{2/3}$ it is $u-u^{2/3}>0$.
Thus $1.5/\log u<R<2/\log u$.

For the proof, sort the $K$ cumulative set masses $b_D=e^t z_D(t)$
as $b_1\le\cdots\le b_K$. They are constant between events.
An event leaves one mass unchanged and maps all others to
$x+\theta b_j$, where $x=e^t\le b_1$. Consider the potential
$V=\sum_j q_j b_j$ with
$$
 q_1=\lambda,\qquad q_j=(\theta/\lambda)^{K-j}
 \quad(2\le j\le K).
$$
Raising $x$ to $b_1$ can only increase the sorted potential, since
the order statistics are coordinatewise nondecreasing.
If mass $b_i$ is unchanged, place it first and follow it by the
updated masses in increasing order. Denote the resulting sum by $B_i$.
Sorting this list can only decrease the sum. Indeed if the unchanged
mass moves to position $r$, the decrease equals
$\sum_{j=1}^{r-1}(q_1-q_{j+1})(c_{j+1}-c_j)\ge0$,
where $c_1,\ldots,c_r$ are the sorted first $r$ entries
and $c_r=b_i$. Next,
$$
 B_{i+1}-B_i=(q_1-\theta q_{i+1})(b_{i+1}-b_i)\ge0,
 \qquad
 B_K=q_1 b_K+\sum_{j=1}^{K-1} q_{j+1}(b_1+\theta b_j)=\lambda V .
$$
The last identity uses the root equation for the coefficient of
$b_1$ and the geometric weights elsewhere. Hence the potential grows
by at most $\lambda$ per event. Over a period with $n$ events it
scales by $e^P$, so $n/P\ge1/\log\lambda$.

The endpoint families $m=1$ and $m=K$ are also exact by $H=F$.

## A sharp bound in terms of fractional hitting cost

For all families above,
$$
 \boxed{\displaystyle
 \max\left\{\frac F{\log(1+\theta)},\frac H{\log h_{m+1}}\right\}
 \le R\le
 \min\left\{\frac H{\log(1+\theta)},\frac{mF}{\log h_{m+1}}\right\}.}
$$
The complete families above show that the new upper factor is sharp
for every $m$. The argument below allows arbitrary clock phases.

Given a fractional hitting vector $x$, run label $i$ on a uniform
clock of rate $r_i=m x_i/\log h_{m+1}$, omitting zeros.
Fix a set $D$ and a time at which to evaluate its left limit. For
$a>0$ let $N(a)$ count the hits strictly before this time in the
preceding interval of length $a$. Then $N(a)\ge\sum_{i\in D}
\lfloor r_i a\rfloor$ almost everywhere. By integrating the
contribution of each event over ages greater than its own,
$$
 z_D=\int_0^\infty e^{-a} h_{N(a)}\,da
 =\frac{1-\int_0^\infty e^{-a}\theta^{N(a)}\,da}{1-\theta}
 \qquad (h_0=0).
$$
Let $r=\sum_{i\in D}r_i$, $c=1-r\log\theta>1$, and restrict the
following sums and products to positive rates in $D$. Set
$p_i=r_i/r$, $s_i=1/r_i$. Hölder's inequality for the probability
measure $e^{-a}da$ yields
$$
 \int_0^\infty e^{-a}\theta^{N(a)}\,da
 \le\prod_i\left(\int_0^\infty
 e^{-a}\theta^{\lfloor r_i a\rfloor/p_i}\,da\right)^{p_i}
 =\prod_i f_c(s_i)^{p_i},
 \qquad f_c(s)=\frac{1-e^{-s}}{1-e^{-cs}} .
$$
The equality sums an ordinary geometric series over intervals of
length $s_i$. The following derivatives show that $\log f_c$ is increasing and concave.
$$
 (\log f_c)'(s)=\frac1{e^s-1}-\frac{c}{e^{cs}-1}>0,\qquad
 (\log f_c)''(s)=\frac{c^2}{4\sinh^2(cs/2)}
 -\frac1{4\sinh^2(s/2)}\le0 .
$$
Both signs follow from convexity on the positive half-line of
$e^x-1$ and $\sinh x$, respectively. Jensen and $\sum p_i s_i\le m/r$
give
$$
 \prod_i f_c(s_i)^{p_i}
 \le f_c(m/r)=\frac{1-e^{-m/r}}{1-\theta^m e^{-m/r}}\le\theta .
$$
Indeed $r\ge m/\log h_{m+1}$, so $e^{-m/r}\ge1/h_{m+1}$, exactly
the last inequality. This proves $z_D\ge1$. Rounding all rates up
to multiples of $1/P$ keeps the same proof valid, makes the clocks
periodic with common period $P$, and adds at most $\sum_i w_i/P$
to their total cost per unit time. Sending $P$ to infinity proves
the bound.

## Uniform asymptotic optimum over all set sizes and retention factors

Write $h=K-m+1$, $d=\log\lambda$, and let $b>0$ be the unique
solution of
$$
 e^{hb}=1/(1-\theta e^{-b}).
$$
Put $D=\min\{(\log h_{m+1})/h,b\}$. Then
$$
 \frac1D\le R\le\frac1d,\qquad
 R\sim\frac1D\sim\frac1d
 \quad\text{as }K\to\infty,
$$
uniformly in $1\le m\le K$ and $0<\theta<1$.

**Delay bound.** Number the events in both directions, breaking ties
arbitrarily. For event $n$ put $x_n=e^{t_n}$. There is an $m$-set
avoiding the last $h-1$ event labels. Its entire past history is
a subsequence of events $n-h,n-h-1,\ldots$ in order of recency.
Since the $j$-th most recent hit in this subsequence occurred no later
than the $j$-th event of the full list, feasibility gives
$$
 x_n\le\sum_{j\ge0}\theta^j x_{n-h-j}.
$$
For $N$ events per period of length $P$, let $a=P/N$. The sequence
$x_n e^{-an}$ is periodic and positive. At its maximum we get
$1\le e^{-ha}/(1-\theta e^{-a})$, giving $a\le b$. This proves
the lower bound together with the queue argument.

**Error when $h$ is large.** In fact
$$
 0\le h(D-d)\le
 \log\big(1+\theta(1-e^{-D})e^{hD}\big)
 \le\min\{\log 2,D e^{hD}\}.
$$
To see this, set $G(x)=\sum_{j=0}^{m} x^j$ and
$$
 f_\theta(s)=\sum_{j=0}^{m-1}(\theta e^{-s})^j+
 \theta^m e^{-(m-1)s}.
$$
The root equation is $e^{hd}=f_\theta(d)$. Since
$G'(x)\le G(x)^2$ coefficientwise, $1/G$ is 1-Lipschitz
on the nonnegative half-line. Therefore
$$
 e^{-hd}\le 1/f_\theta(D)\le 1/G(\theta e^{-D})
 \le 1/h_{m+1}+\theta(1-e^{-D})
 \le e^{-hD}+\theta(1-e^{-D}).
$$
The inequality $D\le b$ gives $e^{hD}\le1/(1-\theta e^{-D})$,
proving the estimate. If $hD\ge(\log h)/2$, the relative error
$(D-d)/D$ is at most $2\log 2/\log h$, and otherwise at most
$1/\sqrt h$.

**Error when $h$ is small.** Put $q=\theta e^{-b}=1-e^{-hb}$.
The finite and infinite geometric sums give
$$
 e^{hd}=f_\theta(d)\ge f_\theta(b)
 =e^{hb}\big[1-q^m(1-e^{-(h-1)b})\big].
$$
Using $-\log(1-x)\le x/(1-x)$ and $1-e^{-y}\le y$ yields
$$
 0\le (D-d)/D\le (b-d)/b \le q^m/(1-q^m).
$$
If $h\le\sqrt K$ and $\theta\le1/2$ then $q^m\le2^{-m}$.
If $h\le\sqrt K$ and $\theta>1/2$, use $b\le\log 2$ and
$e^{hb}=1/(1-q)\ge4/3$ to get
$q^m\le e^{-mb}\le(3/4)^{m/h}$. Both bounds vanish uniformly.
For $h>\sqrt K$ the preceding large-$h$ estimate applies, proving
the equivalent. The following finite calculation gives an additional exact case.
General exact cyclic optimality for $2\le m\le K-2$ remains open.

## A finite computation for arbitrary costs and families

Put $M=1/(1-\theta)$, $s=\log M$, and choose $L>s$.
Let $A(L)$ be the least cost on $[0,L)$ with all initial loads
equal to $M$ and coverage required through the left limit at $L$.
Then
$$
 \boxed{\displaystyle \frac{A(L)}L\le R\le\frac{A(L)}{L-s}.}
$$
For the first inequality take an interval of length $L$ from any
feasible periodic schedule with uniform starting phase. The expected
cost is its rate times $L$, and raising initial loads to $M$ preserves
coverage by monotonicity.

For the converse move each event at $t$ to $\max(0,t-s)$, preserving
order, and start all loads at one. If $k$ old hits on a set occurred
before $s$, the corresponding new hits at zero leave load
$h_k+\theta^k$. The old load at $s-$ was at most
$h_k+\theta^k M e^{-s}=h_k+\theta^k$. Thus the shortened list
covers the remaining interval and ends with all loads at least one.
Its period map on each load is increasing affine with slope at most
$e^{-(L-s)}<1$. Iteration from one converges to a fixed point at
least one. The periodic solution from the infinite past is therefore
feasible, proving the upper bound.

To compute $A(L)$ enumerate label words of cost at most
$C=H\lceil L/\log(1+\theta)\rceil$, achievable by repeating an
integral hitting set starting at zero. A word has length at most
$C/\min_i w_i$. For each word $i_1,\ldots,i_n$ use variables
$1\le x_1\le\cdots\le x_n\le x_{n+1}=e^L$, and let $N_D(j)$
count hits on $D$ strictly before index $j$. The linear feasibility
conditions are
$$
 M\theta^{N_D(j)}+
 \sum_{k<j:\,i_k\in D}
 \theta^{N_D(j)-N_D(k)-1}x_k\ge x_j
 \quad(D\in\mathcal D,\ 1\le j\le n+1).
$$
Indeed $x_j=e^{t_j}$ converts these exactly to left-limit coverage.
Events at the right endpoint can be discarded. With rational
$\theta,e^L,w_i$ the feasibility programs are rational. The two
bounds have ratio $L/(L-s)$, giving arbitrary relative accuracy.

## A finite proof for all pairs on four labels

For $K=4,m=2$ and **every** $1/4\le\theta\le3/4$, the cyclic rate
$1/\log\lambda$ is optimal, with $\lambda^4=\lambda+\theta+\theta^2$.
This is a computer-assisted result. Run
`python3 work/theta_interval.py` from the workspace root. The
[verifier](theta_interval.py) uses integer arithmetic only. It closes
50 adjacent intervals $[j/100,(j+1)/100]$, $25\le j<75$, checking
40,938 transitions with at most 417 states per interval.

**Why a finite check suffices.** Use labels 0 through 3. On the six
cumulative masses define the monotone homogeneous map
$$
 (T_i a)_e=\begin{cases}
 (\min_f a_f+\theta a_e)/\lambda & i\in e,\\
 a_e/\lambda & i\notin e .
 \end{cases}
$$
Any actual update divided by $\lambda$ is coordinatewise bounded
above by this map on the pre-event vector. The starting vector is
$$
 c_{ij}=(\theta\lambda^i+\lambda^j)/(\lambda+\theta),\qquad i<j.
$$
It is the cyclic left-limit vector with minimum one.
$T_0 c$ is precisely a cyclic relabeling of $c$ by the root equation.

For each parameter interval the program constructs finitely many
positive vector functions $a$ including $c$. It establishes that each
$T_i a$ lies below a permutation of a stored vector, coordinate by
coordinate, throughout the interval. Equivariance under relabeling
extends this to the set of all relabelings. Fixing $\theta$, scale
$c$ up by a constant to dominate any given schedule's initial vector.
Induction bounds its cumulative masses after $n$ events by this same
constant times $\lambda^n$ times the maximum stored entry. Repeating
a period of length $P$ and $N$ events arbitrarily often gives
$e^P\le\lambda^N$.

**Construction.** A depth-$n$ state has common denominator
$(\lambda+\theta)\lambda^n$. Its numerators are nonnegative
polynomials in $\lambda,\theta$. For a proposed transition the
program uses one fixed input numerator $w$ in place of the minimum,
producing new numerators $w+\theta v_e$ on incident edges and $v_e$
elsewhere. Any choice of $w$ from the six entries gives an upper
bound, so switches of the true minimizing entry are harmless.
If a relabeled stored vector dominates the candidate, that transition
is certified. Otherwise the candidate is itself added and its four
transitions are queued. The queue is processed by depth. Each time
the comparison depth increases, all retained comparison numerators
are multiplied by $\lambda$, preserving their represented vectors.
The queue holds the original numerators for expansion. The sole
transition exempt from this check is $T_0 c$ above. Exhausting the
computation limit raises an error.

**Verification over a continuum.** Each numerator function $v$ is
nonnegative and nondecreasing. The arithmetic encloses its two endpoint
values and stores two uniform nonnegative errors bounding its departure
below and above its endpoint secant. The parameter $\theta$ has zero
error. Endpoint values of $\lambda$ are enclosed by integer bisection.
Implicit differentiation gives
$$
 0<\lambda'=\frac{1+2\theta}{4\lambda^3-1}\le1,\qquad
 -4\le\lambda''=\frac{2-12\lambda^2(\lambda')^2}
                         {4\lambda^3-1}\le1,
$$
using $\lambda\ge1$. On an interval of length $\delta$ the lower
and upper secant errors can thus be taken as $\delta^2/8$ and
$4\delta^2/8$, respectively.

For products, write $S_u$ for the secant, $u_R$ for the right
endpoint and $\Delta u$ for the rise. At relative position $t$,
$$
 uv-S_{uv}=u(v-S_v)+S_v(u-S_u)-t(1-t)\Delta u\,\Delta v .
$$
Thus if $l_u,h_u$ are the errors below and above, the product errors
are bounded by $u_R l_v+v_R l_u+\Delta u\Delta v/4$ and
$u_R h_v+v_R h_u$. Addition just adds the errors. The program rounds
outward in units of $10^{-20}$. Comparing the upper secant plus
error of the proposed state against the lower secant minus error of
a known state at both endpoints proves domination on the entire
interval. The preliminary sorting test only skips potential witnesses.
No discretization of the schedules or interior parameter values is used.

## Testing a particular word exactly

For arbitrary families and costs there is also a direct falsification
test. Fix a label word $W$ hitting every set. Define $F_i$ on cumulative
set masses by updating each incident entry $a_D$ to
$\min_E a_E+\theta a_D$, leaving the others alone. Let $F_W$ apply
these maps in word order. Then $F_W$ has a positive eigenvector and
its eigenvalue $\rho$ gives the **largest possible period** $\log\rho$
for the prescribed word, including arbitrary spacings.

Indeed, the cone $\{a\ge0:\max a\le M\min a\}$,
$M=1/(1-\theta)$, is invariant. Within it, every update weakly
increases every entry and the largest new entry is at most $M\min a$.
Normalize $F_W$ by the sum of its entries on the compact convex
slice $\sum a_D=1$ of this cone. Brouwer's theorem gives
$F_W(v)=\rho v$ for a positive vector $v$. Every entry is hit at
least once, so the final minimum is at least $(1+\theta)\min v$ and
$\rho>1$. Starting with $v$, choose each $e^{t_j}$ equal to the
current minimum. These event times are nondecreasing and lie between
$\log\min v$ and $\log\min v+\log\rho$. Repeating the word with
this period gives a feasible periodic trajectory, since the final
cumulative vector is precisely $\rho v$. Boundary ties are allowed.

For any feasible realization with initial cumulative vector $a$ and
period $P$, monotonicity gives $e^P a\le F_W(a)$. More generally,
if $\sigma a\le F_W(a)$ for any positive $a$, take the least $c$
such that $a\le cv$. At a coordinate attaining equality,
$\sigma a\le F_W(a)\le c\rho v$ forces $\sigma\le\rho$.
This also proves uniqueness of the positive eigenvalue.

Consequently $\rho\ge\sigma$ can be decided by a linear feasibility
program for fixed $\sigma$. Start on the normalized cone slice.
At step $j$ take $0\le x_j\le a_D$ for every current mass and
update incident entries to $x_j+\theta a_D$. Require the final
vector to dominate $\sigma$ times the initial one. These relaxed
updates are dominated by $F_W$, and the eigenvector realizes the
test whenever $\rho\ge\sigma$. Thus a word beating the proposed
cyclic optimum is equivalent to $\rho>\lambda^{|W|}$ in the
unit-cost complete-family problem.
