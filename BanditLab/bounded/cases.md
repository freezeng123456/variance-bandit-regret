# Held-out bounded-reward panel

The generator fixes 96 tasks and two independent paths per task. Each path is a \(T\times K\) matrix indexed by **round and arm**. A policy sees only the selected coordinate. Comparisons on a path should use the same matrix, so two policies receive the same observation whenever they select the same arm at the same time. Parameters and seeds were chosen without evaluating policies on the panel.

## Design

Each signal family has 16 tasks with permuted arm labels.

* **needle** has one separated high mean.
* **duel** has two close leaders above a weaker group.
* **ladder** has ordered gaps following a power curve.
* **crowded** places three quarters of the arms close to the maximum.
* **low** has small means, all below 0.067.
* **plateau** has multiple equal maximizers near one and a close runner-up.

Within each family, every pair of settings of K (4, 8, 16, 32), intensity, time profile and dominant shape occurs once for each pair of these factors. Both horizons, 2,048 and 8,192, occur twice at every single setting. Higher-order interactions need not balance. Each law string gives profile, dominant shape and intensity, separated by slashes.

The variance multiplier \(v_t\) equals a time profile multiplied by one of \((K/T)^2/2, K/T, 0.20, 0.94\), called tiny, light, medium and heavy. Cooling and warming are opposite inverse-square profiles with a floor. Pulses have three intensities in shuffled blocks. Sweep oscillates at increasing frequency. Of 16 equal time blocks, ten use the dominant shape and two use each other shape, in a fixed random order.

## Exact moments

For a mean \(\mu\), set \(l=\mu v_t^{1-s}\), \(h=(1-\mu)v_t^s\). Assign probabilities \(h/(l+h)\) and \(l/(l+h)\) to \(\mu-l\) and \(\mu+h\). Up uses \(s=0\) for upward shocks, down uses \(s=1\) for downward shocks, and diffuse samples an independent uniform s for each coordinate. Even conditional on s, the mean is \(\mu\) and the variance is \(lh=v_t\mu(1-\mu)\). Sparse instead returns \(\mu\) with probability \(1-v_t\) and otherwise draws a Bernoulli observation with mean \(\mu\). This gives the same moments. All outcomes lie in the unit interval.

Consequently \(Q=(\sum_t v_t)\max_i\mu_i(1-\mu_i)\) is the exact variance budget. Random streams separate signal generation, the two schedules, and each path's shape and outcome draws. Times and labels have independent draws, with their laws fixed before play.

## Verification

Running `bounded_cases.py` checks design balance, support, both conditional moments and the budget on every input, then checks exact reproduction and path separation. All 192 paths passed. Q ranged from 0.00000355445 to 465.79387. Across all 14,745,600 coordinates the mean centered observation was −0.00001473, and the sum of squared centered outcomes was 1.00108 times its expectation. These empirical checks supplement the conditional calculations above.
