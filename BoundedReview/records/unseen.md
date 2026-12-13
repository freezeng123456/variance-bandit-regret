# Private test panels

Keep this file, the generator, seeds, means, schedules and unobserved rewards away from policies. Freeze both submissions before instantiating the panels. Run `work/venv/bin/python -B work/unseen.py` to validate all 144 laws without drawing rewards. Use `tasks("first")` and `tasks("stress")`, then `draw(task, path)` for paths 0 through 3. Replay with NumPy 2.3.5.

Each panel has twelve objectives per family. Each family uses the same twelve arm counts in a different pairing with horizons. The two panels average 1,709.58 and 1,667.83 rounds. The generator assigns each objective a distinct integer seed. PCG64 channel zero fixes means, arm permutation and any random schedule. Channels one through four generate separate paths. Conditioning on the objective, all schedules are fixed and reward draws across rounds are independent. Some burst and comb objectives share one fresh uniform across arms each round. The policy's private randomness must be separate.

## Budget calculation

Write \(m\) for an arm mean. A two-point law on \(y_0,y_1\) with second probability \(p\) has mean \(y_0+p(y_1-y_0)\) and variance \(p(1-p)(y_1-y_0)^2\). In particular, symmetric offsets \(\pm s\) with equal probabilities give variance \(s^2\). The validator checks every support, mean and sum of roundwise maximum variances using analytic moments.

* **ordinary** uses Bernoulli arms. \(Q=T\max_i m_i(1-m_i)\).
* **small_gap** and **tight_groups** use endpoints \(1/2\pm r\) with probability \(1/2+(m-1/2)/(2r)\) on the upper endpoint. The best mean is exactly 1/2, so \(Q=Tr^2\) for radii .50 and .46 respectively.
* **beta** uses shapes \(sm,s(1-m)\). Variance \(m(1-m)/(1+s)\) gives \(Q=T/[4(1+s)]\).
* **symmetric_cross** and **skew_cross** use \(q=Q/T\). The first uses equal offsets \(\sqrt q\). The second uses offsets \(-a,b\) with \(\{a,b\}=\{.30,q/.30\}\) swapping by arm and quarter. Upper probability \(a/(a+b)\) preserves the mean and gives variance \(ab=q\). The grid includes zero, \(K^2/T\) and \(K\), plus factors of four around both positive thresholds.
* **burst**, **comb** and **decoy** spend \(Q=N/4+(T-N)s^2\). On each of the \(N\) scheduled rounds at least one mean-1/2 arm is Bernoulli. The first two switch all arms together in a block or scattered rounds. The last rotates among inferior arms only. All inactive coordinates have equal offsets \(s\).
* **hidden_tail** adds a signed .55 Bernoulli jump to an arm-specific baseline. The largest jump probability is \(p\le .35\). Thus \(Q=T(.55)^2 p(1-p)\). The most frequent outcome favors a suboptimal arm.
* **edge_tail** uses \(1-U^h\) or its reflection with \(h=z/(1-z)\). Since \(E[U^c]=1/(1+c)\), the mean is \(z\) or \(1-z\) and \(Q=T\max_i z_i^2(1-z_i)/(1+z_i)\). Zero exponents give deterministic endpoints.
* **slack** uses equal offsets \(s\le .009\). Actual variance totals \(Ts^2\le .26<K\), with disclosed bounds \(Ts^2,K\) or \(T/4\).
