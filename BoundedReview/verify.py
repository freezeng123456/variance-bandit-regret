"""Read-only verification from stored actions, not bench.py / analyze.py.
From this directory run OPENBLAS_NUM_THREADS=1 python -B verify.py
Python 3.12 and NumPy 2.3.5. No extra policy runs or new paths.
"""
from pathlib import Path
import csv, hashlib, math, operator, sys, itertools
from collections import Counter, defaultdict
import numpy as np

root = Path(__file__).resolve().parent
res = root / 'results'
sys.path.insert(0, str(root))
import unseen, hazel, larch
assert __debug__ and np.__version__ == '2.3.5'
for lock in ('design', 'proposals', 'analysis'):
    for line in (root/'records'/f'{lock}.sha256').read_text().splitlines():
        digest, name = line.split()
        assert hashlib.sha256((root/name).read_bytes()).hexdigest() == digest, name

def records(table):
    with (res / (table+'.csv')).open(newline='') as f:
        return list(csv.DictReader(f))

def index(table, *keys):
    rows = records(table)
    d = {tuple(r[k] for k in keys):r for r in rows}
    assert len(d) == len(rows)
    return d

def same(x, y):
    assert math.isclose(float(x), float(y), rel_tol=1e-12, abs_tol=1e-14), (x, y)

def check(row, **values):
    for name, v in values.items():
        same(row[name], v)

def law(t):
    m, K, T, Q, f = (t[k] for k in ('means', 'K', 'T', 'Q', 'family'))
    assert (K,) == m.shape and np.count_nonzero(m == max(m)) == 1
    assert 0 <= min(m) <= max(m) <= 1 and 0 <= Q <= T/4 and K < T
    if f == 'beta':
        a, b = t['shape']*m, t['shape']*(1-m)
        assert np.all((a > 0) & (b > 0))
        mu = a/(a+b)
        v = mu*(1-mu)/(1+a+b)
    elif f == 'edge_tail':
        z = t['z']
        assert 0 <= min(z) <= max(z) < 1
        # U**h has raw moments 1/(1+jh). Reflecting preserves variance.
        h = z/(1-z)
        mu = 1/(1+h) if t['reflect'] else h/(1+h)
        v = z**2*(1-z)/(1+z)
    else:
        a, b, p = np.broadcast_arrays(*unseen._atoms(t))
        for x in a, b, p:
            assert np.all((x >= 0) & (x <= 1))
        mu = (1-p)*a + p*b
        v = (1-p)*(a-mu)**2 + p*(b-mu)**2
    assert np.max(np.abs(mu-m)) < 1e-14
    cost = math.fsum(np.max(np.broadcast_to(v, (T,K)), axis=1))
    assert cost >= 0 and cost <= Q+max(1,Q)*1e-12
    if f not in ('beta', 'slack'):
        assert abs(cost-Q) <= max(1,Q)*1e-12
    return cost

def control(name, a, rewards):
    # At row t verify action against the prefix of recorded choices ending at t-1.
    T, K = rewards.shape
    assert np.array_equal(a[:K], np.arange(K))
    take = a[:-1, None] == np.arange(K)
    counts = take.cumsum(axis=0)[K-1:]
    totals = np.where(take, rewards[:-1], 0.).cumsum(axis=0)[K-1:]
    value = totals/counts
    if name == 'moss':
        value += np.sqrt(np.maximum(np.log(T/(K*counts)), 0)/counts)
    assert np.array_equal(a[K:], value.argmax(axis=1))

# Observe executed lines without modifying either submitted policy.
mon = sys.monitoring
tool = mon.COVERAGE_ID
mon.use_tool_id(tool, 'bound_verify')
def line_event(code, line):
    if line in watched:
        events.add(watched[line])
mon.register_callback(tool, mon.events.LINE, line_event)
for module in hazel, larch:
    mon.set_local_events(tool, module.policy.__code__, mon.events.LINE)
watches = {'larch':{13:'bonus', 26:'priority', 55:'cut', 52:'choose', 59:'reset-done'},
           'hazel':{13:'Q=0', 38:'reset-done', 49:'priority', 54:'skip', 56:'resample',
                    58:'cut', 62:'epoch-done'}}

def submit(name, t, a, rewards, private):
    global watched, events
    watched, events = watches[name], set()
    mod = hazel if name == 'hazel' else larch
    gen = mod.policy(t['K'], t['T'], t['Q'], np.random.default_rng(private))
    y = None
    for k, arm in enumerate(a):
        assert operator.index(gen.send(y)) == arm, (t['seed'], name, k)
        y = float(rewards[k, arm])
    gen.close()
    return events

mtd = ('hazel', 'larch', 'moss', 'greedy')
summ = index('summary', 'panel', 'method')
pairs = index('pairs', 'panel', 'a', 'b')
fams = index('family', 'panel', 'family')
seen, private_seeds = set(), set()
for panel in ('first', 'stress'):
    rows = records(panel)
    with np.load(res/(panel+'.npz'), allow_pickle=False) as z:
        lengths, actions = z['lengths'], z['arms']
    assert len(rows) == len(lengths) == 72*4*4
    assert len(actions) == sum(lengths) and np.issubdtype(actions.dtype, np.integer)
    scenarios = list(unseen.tasks(panel))
    assert len(scenarios) == 72
    group = defaultdict(list)
    loss = defaultdict(list)
    timing = Counter()
    positions = Counter()
    covered = defaultdict(set)
    by_label = Counter()
    at = n = 0
    for i, t in enumerate(scenarios):
        actual = law(t)
        seed, family, K, T, Q = (t[s] for s in ('seed','family','K','T','Q'))
        assert seed not in seen
        seen.add(seed)
        task = (family, seed)
        small = Q <= (K/T)**2
        large = Q >= T/64
        assert not (small and large)
        label = 'commit' if small else 'bonus' if large else 'median' if K<=32 else 'cut'
        group[label].append(task)
        if Q-actual > max(1,Q)*1e-12:
            by_label['slack'] += 1
        if t.get('shared', False):
            by_label['shared'] += 1
        for p in range(4):
            rewards = unseen.draw(t,p)
            assert rewards.shape == (T,K) and 0 <= rewards.min() <= rewards.max() <= 1
            digest = hashlib.sha256(rewards.tobytes(order='C')).hexdigest()
            private = int(np.random.default_rng([146389,seed,p]).integers(0,2**63-1))
            assert private not in private_seeds
            private_seeds.add(private)
            for j in range(4):
                row = rows[n]
                name = mtd[(i+p+j)%4]
                positions[name, j] += 1
                assert row['panel']==panel and row['family']==family and row['method']==name
                assert int(row['private'])==private and row['reward_sha256']==digest
                assert (int(row['K']),int(row['T']),float(row['Q']),int(row['seed']),int(row['path'])) == (K,T,Q,seed,p)
                a = actions[at:at+T]
                assert lengths[n] == T and 0 <= a.min() <= a.max() < K
                at += T
                n += 1
                if name in ('moss', 'greedy'):
                    control(name,a,rewards)
                else:
                    visited = submit(name,t,a,rewards,private)
                    for event in visited:
                        covered[name,event].add(task)
                    if name=='larch':
                        assert ('bonus' in visited)==large and ('priority' in visited)==(label=='cut')
                        if small:
                            assert np.unique(a[K:]).size==1
                    else:
                        assert ('Q=0' in visited)==(Q==0)
                m = t['means']
                score = math.fsum(np.bincount(a, minlength=K)*(m.max()-m))/T
                check(row, loss=score, final=m.max()-m[a[-1]])
                loss[task,name].append(score)
                assert int(row['cpu_ns']) > 0
                timing[name] += int(row['cpu_ns'])
    assert n==len(rows) and at==len(actions) and set(positions.values())=={72}
    keys = sorted(set(k for k, _ in loss))
    family_names = sorted(set(k[0] for k in keys))
    assert len(keys)==72 and len(family_names)==6
    assert all(len(v)==4 for v in loss.values())
    rounds = sum(t['T'] for t in scenarios)*4
    assert rounds<=72*2000*4 and at == 4*rounds
    risk = {name: np.array([math.fsum(loss[k,name])/4 for k in keys]) for name in mtd}
    print(panel, 'rounds', rounds, 'shared / slack', by_label)
    for f in family_names:
        mask = [k[0]==f for k in keys]
        assert sum(mask)==12
        check(fams.pop((panel,f)), **{name:risk[name][mask].mean() for name in mtd})
    for name,x in risk.items():
        check(summ.pop((panel,name)), mean=math.fsum(x)/72, median=np.quantile(x,.5),
              q90=np.quantile(x,.9), q95=np.quantile(x,.95), max=max(x),
              rounds=rounds, cpu_seconds=timing[name]/1e9, us_per_round=timing[name]/rounds/1000)
        print(name, round(x.mean(),7), 'us/round', round(timing[name]/rounds/1000,3))
    # Recover within-family bootstrap multiplicities, then apply to paired deltas.
    draws = np.random.default_rng(90713).integers(12, size=(20000,6,12))
    weights = np.empty((20000,6,12),dtype=np.int16)
    for col in range(12):
        weights[:,:,col]=(draws==col).sum(axis=2)
    for a,b in itertools.combinations(mtd,2):
        d = risk[a]-risk[b]
        dist = (weights.reshape(20000,72) * d).sum(1)/72
        low,high=np.quantile(dist,[.025,.975])
        check(pairs.pop((panel,a,b)), diff=math.fsum(d)/len(d), low=low,high=high,
              wins=np.count_nonzero(d<-1e-12),ties=np.count_nonzero(abs(d)<=1e-12),
              losses=np.count_nonzero(d>1e-12))
        if b=='moss' or (a,b)==('larch','greedy'):
            print(a,b, *[round(v,7) for v in (d.mean(),low,high)])
    for label, tasks in group.items():
        d = (risk['larch']-risk['moss'])[[keys.index(k) for k in tasks]]
        print(label,len(tasks),'mean delta',round(d.mean(),8),'contribution',round(d.sum()/72,8))
    print('coverage objectives', {k:len(v) for k,v in covered.items()})
    print('cut families', sorted(k[0] for k in covered['larch','cut']))
    print('cut and choose',len(covered['larch','cut'] & covered['larch','choose']))
    print('cut and reset',len(covered['larch','cut'] & covered['larch','reset-done']))
mon.clear_tool_id(tool) if hasattr(mon,'clear_tool_id') else None
mon.free_tool_id(tool)
assert not summ and not fams and not pairs
print('All checks passed')
