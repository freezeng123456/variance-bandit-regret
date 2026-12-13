# Independent replay of the bounded panel

All 1,344 trajectories and 6,881,280 charged calls matched. Five frozen sources matched their hashes. All archived sequence digests, labels, score fields and task identifiers passed. From BanditLab, run `python -m bounded.bounded_replay` to regenerate these tables.

This audit regenerates one read-only calendar-by-arm tape per task and path. It runs the compact tournament callbacks and checks each action before releasing its observation. It implements MOSS, one-pull commit and uniform random sampling separately. It never imports the experiment harness. All metrics use the true mean gaps with no range normalization. Gaps are summed independently with compensated summation.

Fixed exponential priorities cost 0.004345 more per call than Pareto. The gap was +0.014785 in the first quarter and -0.000215 in the last. Pareto won 24 of 24 heavy objectives. Across the other 72 objectives the mean difference was -0.000691. That split is descriptive. All 96 objectives count in the main comparison.

Zero had the lowest mean gap, while MOSS had the smallest worst loss. Commit won on most objectives against Fixed, yet its rare mistakes were large enough to reverse the ordering by mean. These findings concern the reduced constants on this panel. The paired intervals do not assess the theoretical growth rate.

## Path outcomes

Fixed uses exponential priorities shared within each epoch. Fresh redraws them at each thinning stage. Zero omits that perturbation. Pareto also changes allocation, screening, validation and refresh. Each row averages 192 runs equally. P90 and worst refer to per-run means. Hits include any tied maximizer.

| Policy | Mean | P90 | Worst | First quarter | Last quarter | Hits | Switches |
|---|---:|---:|---:|---:|---:|---:|---:|
| Fixed | 0.0216341 | 0.064648 | 0.150741 | 0.058320 | 0.004913 | 71.27% | 1343.2 |
| Pareto | 0.0172889 | 0.045765 | 0.111239 | 0.043536 | 0.005128 | 81.12% | 1158.6 |
| Fresh | 0.0170096 | 0.045665 | 0.118923 | 0.046840 | 0.003725 | 75.87% | 1254.5 |
| Zero | 0.0145048 | 0.038621 | 0.088385 | 0.040310 | 0.002955 | 81.92% | 1189.1 |
| MOSS | 0.0212361 | 0.037183 | 0.067673 | 0.061119 | 0.001665 | 68.04% | 1867.1 |
| Commit | 0.0302474 | 0.022151 | 0.804480 | 0.033297 | 0.029231 | 85.12% | 14.9 |
| Uniform | 0.2684301 | 0.632984 | 0.744302 | 0.268365 | 0.267148 | 14.96% | 4520.0 |

## Paired comparisons

Negative differences favor the first named policy. For each objective, average the two paths before counting wins or resampling. Each of 20,000 draws resamples 16 objectives within each of six families, carrying all policies together. NumPy seed 513141, families sorted alphabetically and seeds ascending. The interval uses percentiles 2.5 and 97.5. Differences of magnitude at most 10⁻¹² tie. Only Fixed − Pareto is primary. The last five rows are additional exploratory comparisons. Intervals have no multiplicity adjustment.

| Pair | Mean difference | 95% interval | Wins/ties/losses | Best | Worst |
|---|---:|---:|---:|---:|---:|
| Fixed − Pareto | +0.0043452 | [+0.0016428, +0.0073687] | 42/0/54 | -0.03202 | +0.06629 |
| Fixed − Fresh | +0.0046245 | [+0.0023878, +0.0071565] | 20/10/66 | -0.02409 | +0.06109 |
| Fixed − Zero | +0.0071293 | [+0.0046621, +0.0099367] | 1/10/85 | -0.00117 | +0.06375 |
| Fixed − MOSS | +0.0003980 | [-0.0038159, +0.0049420] | 58/0/38 | -0.04000 | +0.08313 |
| Fixed − Commit | -0.0086132 | [-0.0274984, +0.0067543] | 13/0/83 | -0.64414 | +0.13699 |
| Fixed − Uniform | -0.2467960 | [-0.2570966, -0.2363575] | 96/0/0 | -0.71393 | -0.00039 |
| Pareto − Fresh | +0.0002793 | [-0.0014500, +0.0019363] | 42/0/54 | -0.03828 | +0.03283 |
| Pareto − Zero | +0.0027841 | [+0.0017081, +0.0039686] | 26/0/70 | -0.00357 | +0.03358 |
| Pareto − MOSS | -0.0039472 | [-0.0063142, -0.0015314] | 68/0/28 | -0.03082 | +0.05357 |
| Fresh − Zero | +0.0025048 | [+0.0015453, +0.0036577] | 5/10/81 | -0.00239 | +0.03705 |
| Zero − MOSS | -0.0067313 | [-0.0092605, -0.0042254] | 72/0/24 | -0.04000 | +0.03222 |

## Signal and noise subgroups

The first six rows split the same 96 objectives by signal, the final four by nominal intensity. Intensity sets the variance multiplier before the time profile and arm means are applied. The last two columns use Fixed minus Pareto.

| Group | N | Fixed | Pareto | Fresh | Zero | MOSS | Commit | Difference | Wins/ties/losses |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| needle | 16 | 0.03669 | 0.03375 | 0.02864 | 0.02719 | 0.02039 | 0.06882 | +0.00294 | 6/0/10 |
| duel | 16 | 0.02620 | 0.02489 | 0.02387 | 0.02022 | 0.02372 | 0.01078 | +0.00131 | 9/0/7 |
| ladder | 16 | 0.03024 | 0.01950 | 0.02239 | 0.01777 | 0.02467 | 0.05354 | +0.01074 | 7/0/9 |
| crowded | 16 | 0.01156 | 0.00945 | 0.01028 | 0.00809 | 0.01706 | 0.02656 | +0.00211 | 7/0/9 |
| low | 16 | 0.01084 | 0.00511 | 0.00664 | 0.00463 | 0.02098 | 0.00280 | +0.00573 | 4/0/12 |
| plateau | 16 | 0.01427 | 0.01103 | 0.01023 | 0.00912 | 0.02059 | 0.01898 | +0.00324 | 9/0/7 |
| tiny | 24 | 0.00521 | 0.00786 | 0.00514 | 0.00502 | 0.02124 | 0.00121 | -0.00266 | 20/0/4 |
| light | 24 | 0.00877 | 0.01154 | 0.00778 | 0.00721 | 0.02076 | 0.03574 | -0.00277 | 18/0/6 |
| medium | 24 | 0.02428 | 0.02093 | 0.02163 | 0.01846 | 0.02059 | 0.02073 | +0.00335 | 4/0/20 |
| heavy | 24 | 0.04828 | 0.02882 | 0.03350 | 0.02733 | 0.02235 | 0.06330 | +0.01945 | 0/0/24 |

## Largest objective differences

For each pair, the first row shows the largest gain and the second the largest regression by the first policy. Entries separated by a slash follow the order of the pair. Each uses both paths. These examples were selected after seeing outcomes.

| Pair | Seed | Signal | Time/shape/level | K/T | Difference | Mean gaps | Last quarter |
|---|---:|---:|---:|---:|---:|---:|---:|
| Fixed − Pareto | 4923967 | needle | warming/down/medium | 32/2048 | -0.03202 | 0.07861/0.11063 | 0.00000/0.03868 |
| Fixed − Pareto | 4936176 | ladder | sweep/up/heavy | 16/2048 | +0.06629 | 0.12482/0.05853 | 0.02685/0.01873 |
| Fixed − Fresh | 4927756 | duel | sweep/diffuse/heavy | 8/2048 | -0.02409 | 0.06703/0.09112 | 0.01269/0.02124 |
| Fixed − Fresh | 4924388 | needle | cooling/sparse/heavy | 32/8192 | +0.06109 | 0.09946/0.03837 | 0.00687/0.00686 |
| Fixed − Zero | 4940807 | crowded | cooling/diffuse/medium | 8/8192 | -0.00117 | 0.00492/0.00608 | 0.00187/0.00229 |
| Fixed − Zero | 4936176 | ladder | sweep/up/heavy | 16/2048 | +0.06375 | 0.12482/0.06108 | 0.02685/0.01975 |
| Fixed − MOSS | 4956805 | plateau | pulses/down/tiny | 32/2048 | -0.04000 | 0.01321/0.05322 | 0.00001/0.00000 |
| Fixed − MOSS | 4936176 | ladder | sweep/up/heavy | 16/2048 | +0.08313 | 0.12482/0.04170 | 0.02685/0.00825 |
| Fixed − Commit | 4923546 | needle | pulses/up/light | 32/2048 | -0.64414 | 0.06398/0.70811 | 0.00000/0.70805 |
| Fixed − Commit | 4931124 | duel | warming/up/heavy | 32/2048 | +0.13699 | 0.14304/0.00605 | 0.02985/0.00000 |
| Pareto − Zero | 4920599 | needle | sweep/sparse/medium | 8/2048 | -0.00357 | 0.04698/0.05054 | 0.00614/0.00397 |
| Pareto − Zero | 4923967 | needle | warming/down/medium | 32/2048 | +0.03358 | 0.11063/0.07704 | 0.03868/0.00000 |
| Zero − MOSS | 4956805 | plateau | pulses/down/tiny | 32/2048 | -0.04000 | 0.01321/0.05322 | 0.00001/0.00000 |
| Zero − MOSS | 4927756 | duel | sweep/diffuse/heavy | 8/2048 | +0.03222 | 0.05407/0.02186 | 0.01589/0.00000 |

On needle 4923967, the first-quarter gaps were 0.26817 for Fixed and 0.28291 for Pareto. Fixed played a maximizing arm on 100.0% of final-quarter calls, compared with 94.3% for Pareto.

On ladder 4936176, the first-quarter gaps were 0.22227 for Fixed and 0.10375 for Pareto. Fixed played a maximizing arm on 31.7% of final-quarter calls, compared with 48.0% for Pareto.

On needle 4923546, Commit sampled all 32 labels once per path before repeating the initial leader. Both paths illustrate the risk of a single reading.
- Path 0 chose label 10 after observing 1.00000. Its true mean was 0.08079, with gap 0.80594.
- Path 1 chose label 17 after observing 1.00000. Its true mean was 0.27658, with gap 0.61015.
