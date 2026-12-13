# A continuous covering clock

Let $\mathcal D$ be a nonempty family of nonempty subsets of $[K]$.
An event of label $i$ at time $s$ costs $w_i>0$ and adds
$e^{s-t}$ to every load $D\ni i$ at time $t\ge s$.
A schedule repeats a finite list of events every $P>0$ in both directions.
Coincident events count with multiplicity. Every load must stay at least one,
including in the left limit at each event. Write $R$ for the infimum of the
cost per unit time. All logarithms are natural.

**Triangle.** For the three pairs on three labels with unit costs,
$$
 R=\frac{1}{\log\lambda}=2.383122015\ldots,
 \qquad \lambda^3=\lambda+2,\quad\lambda>1.
$$
Sample $1,2,3,1,2,3,\ldots$ at spacing $\log\lambda$.
This strictly separates the fractional and integral hitting bounds
$1.5/\log 2<R<2/\log 2$. The strict inequalities follow by evaluating
$x^3-x-2$ at $2^{1/2}$ and $2^{2/3}$. Both bounds are exact whenever
the fractional and integral hitting costs coincide.

## Sharp universal bounds by largest set size

Let $m=\max_{D\in\mathcal D}|D|$, and let $F$ and $H$ be the minimum
fractional and integral hitting costs, respectively. Then
$$
 \boxed{\max\left\{\frac F{\log 2},\frac H{\log(m+1)}\right\}
 \le R\le
 \min\left\{\frac H{\log 2},\frac{mF}{\log(m+1)}\right\}.}
$$
For **each fixed $m$**, the factors of $H$ on the left and $F$ on the
right are best possible. The same complete families below approach both.

For the lower bounds, let $z_i(t)$ denote the individual load. For every
$D$, the log of its load decreases at speed one and each hit increases
it by at most $\log 2$. Thus the counts per period multiplied by
$\log 2/P$ give a fractional cover. For the second bound, the labels
with $z_i(t)\ge1/m$ hit every set at every time. The potential
$\log\max(1,mz_i(t))$ decreases at speed one above the threshold and
stays zero below it. Each event of label $i$ increases the potential
by at most $\log(m+1)$, with the largest jump at the threshold.
Over a period the time above threshold is therefore at most the event
count times $\log(m+1)$. Equality with the threshold occurs only at
isolated times. Weight by $w_i$, sum, and divide by $P$.

For the upper bounds, an integral hitting set repeated every $\log 2$
suffices. For a fractional cover $x$, sample each label on its own
uniform clock of rate $r_i=mx_i/\log(m+1)$, omitting zeros. Its minimum
load in the left-limit sense is
$$
 g(r_i)=\frac{1}{\exp(1/r_i)-1},\qquad g(0)=0.
$$
This function is increasing and convex. For $u=1/r>0$,
$$
 g''(r)=\frac{u^3 e^u}{(e^u-1)^3}
 \big[u(e^u+1)-2(e^u-1)\big]\ge0,
$$
since the bracket and its first derivative vanish at zero and its
second derivative is $ue^u$. Pad each $D$ to $m$ entries with zeros.
Jensen's inequality gives
$$
 \sum_{i\in D}g(r_i)\ge m g\left(\frac1m\sum_{i\in D}r_i\right)
 \ge m g(1/\log(m+1))=1.
$$
To ensure a common period $P$, round each rate up to
$\lceil Pr_i\rceil/P$. This preserves coverage and costs at most
$\sum_i w_i/P$ extra per unit time, which vanishes as $P\to\infty$.

## All sets of a fixed size

Suppose $\mathcal D=\binom{[K]}m$, $1\le m\le K$, and $w_i=1$.
The optimum is attained by cyclically sampling all $K$ labels with spacing
$\log\lambda$, where
$$
 \lambda^K=1+\sum_{j=0}^{m-1}\lambda^j,
 \qquad R=1/\log\lambda.
$$
Dividing by $\lambda^K$ gives a strictly decreasing right side for
$\lambda>0$ that exceeds one at $1$ and is at most one at $2$.
This defines $1<\lambda\le2$ uniquely.

Immediately before any cyclic event, the individual loads in increasing
order are $1,\lambda,\ldots,\lambda^{K-1}$ divided by $\lambda^K-1$,
by geometric summation over past cycles. The smallest $m$ sum to exactly
one. This suffices for feasibility since loads decrease between events.

For the converse, multiply each individual load by $e^t$, and sort these
cumulative masses as $a_1\le\cdots\le a_K$. They are constant between
events. Each event adds $x=e^t$ to a single mass, with
$x\le S=\sum_{j=1}^m a_j$ by feasibility. We can order simultaneous
events arbitrarily since the masses only increase.

Define the potential $V(a)=\sum_j q_j a_j$ on sorted vectors by
$$
 q_1=2/\lambda,\qquad
 q_j=(q_{j-1}+\mathbf 1_{j\le m})/\lambda
 \quad (2\le j\le K).
$$
The root equation gives $q_K=1$. We have $q_j\ge1$ through $m$ by
induction and $q_j=\lambda^{K-j}$ for $m\le j\le K$. In particular
the weights decrease from position $m$ onward. For the triangle they
are $(2/\lambda,\lambda,1)$.

For an event on the mass at position $i$, the new potential is bounded
above by that for the full increment $S$, since every order statistic
is coordinatewise nondecreasing. Write $B_i$ for the weighted sum
obtained by deleting $a_i$ and appending $a_i+S$ at the end, before
resorting. The appended mass is at least $a_m$ and at least $a_i$.
Resorting needs only swaps at positions $m$ and later, where the weights
decrease. Each such swap weakly reduces the sum. Consequently
$$
 V_{\rm new}\le B_i\le B_1=\lambda V_{\rm old},
 \qquad B_i-B_{i+1}=(q_i-1)(a_{i+1}-a_i)\ge0.
$$
The last equality for $B_1$ is the weight recurrence. Across one period
with $n$ events the cumulative masses scale by $e^P$, so
$e^P\le\lambda^n$. Thus every schedule costs at least $1/\log\lambda$
per unit time.

For comparison the hitting costs are $K/m$ (sum all constraints and
use uniform weights $1/m$) and $K-m+1$ (at most $m-1$ labels can be
omitted). For fixed $m$ as $K\to\infty$, the root satisfies
$\lambda^{K-m+1}\le m+1$, so $\lambda\to1$ and
$\lambda^K\to m+1$. Hence $R\sim K/\log(m+1)$, proving the claimed
sharpness. When $m/K\to\alpha\in(0,1)$, the fractional
bound stays bounded, the integral bound grows linearly, and
$$
 R\sim\frac{K-m}{\log K}.
$$
Indeed, putting $d=\log\lambda$ and $h=K-m$ gives
$e^{hd}=e^{-md}+\sum_{j=1}^m e^{-jd}$. The right side is at most
$m+1$, so $d=O(\log K/K)$. Then its first $\lfloor K/\log K\rfloor$
summands in the sum are bounded below by a positive constant, giving
$hd\ge\log K-\log\log K-O(1)$. Thus both hitting bounds can miss by
unbounded factors on the same examples.

## A finite computation for arbitrary costs and families

Fix $L>0$ and $W=\sum_i w_i$. Let $A(L)$ be the minimum cost to start
with nonnegative real individual loads $z_i$ priced at $w_i z_i$ and
then buy ordinary events to cover the entire interval $[0,L]$, including
the left limit at the end. Then
$$
 \boxed{\frac{A(L)}{L+1}\le R\le\frac{A(L)+W}{L}}.
$$
For the lower bound, choose a uniform starting phase of a periodic
schedule of rate $r$. The expected cost in the interval is $Lr$.
The expected weighted initial load is $r$, since each impulse has
unit integral over its future. This proves $A(L)\le (L+1)r$.
For the upper bound, buy $\lceil z_i\rceil$ events for each label at
the start of the interval and repeat the resulting list with period $L$.
Contributions from earlier periods can only help. Discard any events at
the right endpoint since the left limit is covered. The gap between
these bounds is at most $(U+W)/L$ for any known rate upper bound $U$,
for instance $W/\log 2$.

Here is a finite algorithm. For $b=e^L>1$, enumerate event words
$i_1,\ldots,i_n$ of total cost at most
$C=W\min\{b,2+\lfloor\log_2 b\rfloor\}$. The two feasible plans buy
$z_i=b$ for every label, or start each label at two and refresh it
at every positive multiple of $\log 2$. Thus $n\le C/\min_i w_i$.
For each word use variables $z_i\ge0$ and
$1\le x_1\le\cdots\le x_n\le b$, and set $x_{n+1}=b$. Solve
$$
 \min\left(\sum_i w_i z_i+\sum_{j=1}^n w_{i_j}\right)
 \quad\text{subject to}\quad
 \sum_{i\in D}z_i+\sum_{h<j:\,i_h\in D}x_h\ge x_j
 \quad(D\in\mathcal D,\ 1\le j\le n+1).
$$
The substitution $x_j=e^{t_j}$ gives exactly the left-limit constraints.
Events at zero can be absorbed into $z$ at equal cost. Taking the least
objective gives $A(L)$. Rational $b,w$ give rational linear programs.
The lower and upper bounds converge as $b\to\infty$, with no assumption
that an optimal period exists.
