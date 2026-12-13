"""Enclose a continuum of complete pair clocks on 4 labels, with integers."""
from itertools import combinations, permutations
from collections import deque

LABELS = range(4)
EDGES = tuple(combinations(LABELS, 2))
ACTIONS = [
    tuple(EDGES.index(tuple(sorted((p[i], p[j])))) for i, j in EDGES)
    for p in permutations(LABELS)
]
B = 10**20


def ceil_div(x, y):
    return (x+y-1)//y


def root(r, s):
    # lambda^4 - lambda - theta - theta^2 = 0, theta=r/s
    lo, hi = B, 2*B
    while hi > lo+1:
        x = (lo+hi)//2
        if s*s*x**4 <= s*s*x*B**3 + r*(s+r)*B**4:
            lo = x
        else:
            hi = x
    return lo, hi


# A monotone nonnegative function is represented by six integers in
# units of 1/B. First come enclosures of its left and right endpoints.
# Last are upper bounds on how far BELOW or ABOVE its secant it may be.
def add(x, y):
    return tuple(a+b for a,b in zip(x,y))


def mul(x, y):
    a,b,c,d,l,h = x
    A,C,D,E,L,H = y
    return (a*A//B, ceil_div(b*C,B), c*D//B, ceil_div(d*E,B),
            ceil_div(4*(d*L+E*l)+(d-a)*(E-A),4*B),
            ceil_div(d*H+E*h,B))


def lower(x):
    return x[0]-x[4], x[2]-x[4]


def upper(x):
    return x[1]+x[5], x[3]+x[5]


def verify(r, R, s, limit=2400):
    """Certify theta in [r/s,R/s]. Return None if the search is exhausted."""
    if not 0 < r <= R < s:
        raise ValueError("invalid interval")
    theta = (B*r//s,ceil_div(B*r,s),B*R//s,ceil_div(B*R,s),0,0)
    # 0 < lambda' <= 1 and -4 <= lambda'' <= 1. Apply the secant
    # remainder bound on an interval of length (R-r)/s.
    u = B*(R-r)**2
    lam = (*root(r,s),*root(R,s),ceil_div(u,8*s*s),ceil_div(u,2*s*s))
    powers = [(B,B,B,B,0,0)]
    for _ in range(3):
        powers.append(mul(powers[-1],lam))
    start = [add(mul(theta,powers[i]),powers[j]) for i,j in EDGES]

    # The stored representative at depth n has a common denominator
    # lambda^n*(lambda+theta). Move all accepted numerators to the
    # candidate's depth before comparing them.
    accepted = []
    bounds = []

    def store(x):
        left = [lower(v)[0] for v in x]
        right = [lower(v)[1] for v in x]
        bounds.append((sorted(left),left,right))

    def dominated(x):
        U = [upper(v)[0] for v in x]
        V = [upper(v)[1] for v in x]
        order = sorted(U)
        for sorted_L, L, M in bounds:
            if any(v>w for v,w in zip(order,sorted_L)):
                continue
            for perm in ACTIONS:
                if all(U[i]<=L[j] and V[i]<=M[j] for i,j in enumerate(perm)):
                    return True
        return False

    # Action 0 at start is exactly a cyclic shift (root equation).
    pending = deque([(start,0,(1,2,3))])
    accepted.append(start)
    depth = tested = 0
    while pending:
        a, n, choices = pending.popleft()
        if n+1 > depth:
            depth += 1
            bounds.clear()
            for i, old in enumerate(accepted):
                accepted[i] = [mul(lam,v) for v in old]
                store(accepted[i])
        # Any coordinate upper bounds the minimum for ALL theta. Use
        # one fixed coordinate in this transition, even at branch changes.
        w = min(a,key=lambda x:x[0]+x[2])
        for i in choices:
            tested += 1
            if tested>limit:
                return None
            new = [add(w,mul(theta,v)) if i in e else v for v,e in zip(a,EDGES)]
            if not dominated(new):
                accepted.append(new)
                store(new)
                pending.append((new,n+1,LABELS))
    return len(accepted),tested,depth

if __name__ == "__main__":
    total = count = max_states = 0
    for i in range(25,75):
        result = verify(i,i+1,100,limit=5000)
        if result is None:
            raise RuntimeError(f'certificate failed on interval {i}')
        else:
            states, transitions, depth = result
            count += 1
            total += transitions
            max_states = max(max_states, states)
    print(f"intervals={count} transitions={total} largest_certificate={max_states}")
