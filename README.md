# Variance budgets and bandit regret

Internal AI-assisted research draft. The proposed theorems and computational checks have not received external peer review.

## Main question

How often must a learner revisit a seemingly inferior arm when the reward law can change with past actions? The [main derivation](BoundedReview/reconstruction/THEOREM.md) treats a fixed number $K$ of arms, constant conditional means, rewards in $[0,1]$ and a fixed positive budget $Q$. The current reward vector and privately randomized action are independent given public history. Only the chosen reward is observed.

Let $V$ sum the largest conditional arm variance at each round. For $\lVert V\rVert_r\le Q$, the learner knows the horizon and the order $r$. With $S=\log T/\log\log T$ and $\lambda=1-1/r$, the proposed leading expected minimax cumulative regret is

$$
(K-1)\frac{\log(1+\lambda S)}{\log(1+\lambda)}.
$$

At $r=1$ the continuous value is $(K-1)S$. An almost-sure budget instead gives leading term $(K-1)\log\log T/\log 2$. See the [quantifiers and remainder](BoundedReview/reconstruction/README.md), [review](BoundedReview/reconstruction/finalrate.md) and [unknown-order extension](BoundedReview/order/README.md).

## Computational evidence

The [tournament experiment](BoundedReview/README.md) uses independent time vectors. Larch beat MOSS on both panels, while greedy had the lowest mean on both. Only three objectives reached priority elimination. [Paired results](BoundedReview/results/pairs.csv) and the [failed Hazel policy](BoundedReview/ASSESSMENT.md) document the limitations. A [separate 96-objective experiment](BoundedReview/practical/README.md) found no reliable gain from more elaborate memory. Neither benchmark measures the asymptotic coefficient above.

## Reproduce

Use CPython 3.12 and NumPy 2.3.5, the version required by the verifier. Run in a working copy. The first command checks a structured allocation calculation. The next three regenerate the two tournament panels and verify their actions.

```sh
cd BoundedReview
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
python3 -B profile_check.py
python3 -B bench.py
python3 -B analyze.py
python3 -B verify.py
```

For the kernel experiment, use the `practical` directory and run `python3 -B run.py` before `python3 -B validate.py --kernel` and `python3 -B analyze.py`. The original build uses clang++ with C++17 and `shasum`. The snapshot retains generators, seed material, test protocols, reviews and compact results. Large arrays are regenerated locally. Historical hashes can refer to generated files. Timing varies by machine.
