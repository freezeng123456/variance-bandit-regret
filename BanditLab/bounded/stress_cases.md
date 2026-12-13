# Held-out stress panel for bounded stationary means

[The generator](bounded_stress.py) defines 96 tasks with two independent paths each. The panel was specified without consulting competing policies or empirical results. Only the existing case generator's API and family names were used for compatibility. No policy is imported. The measurements below describe the task laws and replay checks.

## Panel design

Each family contains one task for every combination of four noise calendars and four contamination levels. All six families use the same 16 arm counts and 16 horizons once apiece, with different pairings. Every arm count is a non-power of two from 3 through 48. The horizons range from 1,800 to 9,000. Within each family, every calendar and every contamination level occurs once in each arm-count quartile and once in each horizon quartile. Arm labels are shuffled.

| Family | Geometry of the fixed means |
|---|---|
| `complements` | Means come in pairs summing to one, plus a midpoint for odd arm counts. |
| `arches` | Irregular samples of two overlapping quadratic peaks of unequal height. |
| `binary` | Six binary contributions produce separated clusters at several scales. |
| `ceiling` | Most means are near the upper endpoint, with one lower reference arm. |
| `bimodal` | Two disjoint reward ranges with a smaller upper group. |
| `binomial` | Discrete, concentrated means with possible exact ties. |

The noise calendar changes the probability of a full-range observation and the width of a local two-point distribution. In `carousel`, a wave of noise travels across randomly permuted arms. In `exchange`, the high-mean arms grow noisier while lower arms quiet down. In `retreat`, the middle of the horizon has a quiet interval of arm-dependent duration. In `shutters`, abrupt changes occur at unevenly spaced boundaries and one arm group runs in the opposite direction. A second factor controls the local coin's asymmetry. The `inverting` shape reverses the skew every 41 rounds.

| Level | Tasks | Maximum full-range probability | Observed range of exact \(Q/T\) |
|---|---:|---:|---:|
| `dust` | 24 | 1/2048 | 0.000140–0.000335 |
| `broad` | 24 | 1/2 | 0.07288–0.13670 |
| `rough` | 24 | 3/4 | 0.09728–0.18794 |
| `full` | 24 | 1 | 0.11124–0.24560 |

The rare-contamination tasks have only intermittent small local fluctuations between full-range observations. The other 72 tasks all have \(Q/T\ge1/32\). Every arm in every task has nonconstant variance through time.

## Exact reward law

For arm i write its fixed mean as \(m/256\). At each calendar position the generator supplies integer gate g, local low-outcome weight q and local span h. Let \(p=g/2^{19}\).

* With probability p, observe a Bernoulli draw of mean \(m/256\).
* Otherwise observe \([m-(8-q)h]/256\) with probability \(q/8\), or \([m+qh]/256\) with probability \(1-q/8\).

Both components have the same mean. The support stays in \([0,1]\). The variance at that time and arm is
\[
 v_{ti}=\frac{g m(256-m)+(2^{19}-g)q(8-q)h^2}{2^{19}256^2}.
\]
Each task supplies \(Q=\sum_t\max_i v_{ti}\). The common denominator is \(2^{35}\). Summing the integer numerators before division keeps Q exact in binary64. Both paths share this complete law calendar and Q. Independent random words at distinct times and labels use disjoint bit fields for the gate and the two coins. The task seed and separate stream identifiers distinguish signal, calendar and path generation.

## Use and verification

`tasks()` yields dictionaries with keys `seed`, `family`, `K`, `T`, `means`, `Q`, and `law`. The law string is `calendar/shape/level`. For path number 0 or 1, `tape(task, path)` returns a binary64 array of shape \((T,K)\). A policy choosing arm i at zero-based time t must receive only the entry at \([t,i]\). For a paired comparison use the same task and path, resetting the time counter for each policy. The simulator must advance time even on filler actions.

Running `python bounded_stress.py` checks all specifications, all four atoms and their first two moments at all 9,014,838 calendar–arm positions, and exact budget reconstruction from the second moments. It also regenerates all 192 reward matrices, checks ranges and shapes, verifies exact replay, and confirms that the two realized paths differ for every task. An additional independent check used rational arithmetic at 288 sampled positions. These checks passed with NumPy 2.3.5. The panel contains 18,029,676 realized rewards across both paths.

The SHA-256 digest over the concatenated reward matrices, in task order followed by path order 0 then 1 and encoded as little-endian row-major binary64, is `ec4ca64e6fa547b211c5661df7a2b5aedfa92de44df86e68f4dced14ce75b761`. The digest identifies the realized panel if another NumPy installation changes a sampling routine. Two paths per task are for stress testing. They give limited precision for rare-event comparisons.
