# Independent frozen-panel check

One replay passed under Python 3.12.16 and NumPy 2.3.5. All lock digests, 576 reward arrays and 3,890,784 actions matched. Each submission saw only past selected rewards, public parameters and its seeded RNG. I checked both controls from cumulative prefixes with first-index ties. All 144 laws satisfy support, fixed means and the variance cap. Conditional on each objective, schedules are fixed and uniforms are fresh across rounds. Six objectives per panel share noise across arms.

All recorded scores, tails, win counts and intervals reproduced. I used arm counts times gaps divided by T, averaged four paths per objective, then weighted each objective equally. Intervals resample objectives within families 20,000 times with seed 90713. They describe the chosen panels, with one objective per arm count per family.

Larch minus MOSS was −0.005128 [−0.006943, −0.003307] on first and −0.004008 [−0.005341, −0.002760] on stress. Only Larch cleared the numerical criterion. Greedy had lower mean loss on both panels. Its advantage over Larch excluded zero only on stress.

Larch used MOSS with shuffled initialization on 41/36 objectives, committed after initialization on 1/2, and selected directly from clipped estimates on 28/33. The latter group contributed −0.004795/−0.003566 to the overall differences. Just 2/1 objectives reached priority elimination, all K=48, none completing a reset.

Recorded process CPU totals agree. Larch cost 3.20/2.89 µs per round versus MOSS 2.43/2.53. Timing includes simulation overhead and excludes array and RNG construction. Original elapsed times cannot be independently reconstructed.
