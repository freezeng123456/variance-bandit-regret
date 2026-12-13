# Blind static assessment

I used the frozen rubric before seeing numerical outcomes. Both final submissions fit the size limits. Each makes one projection, uses the specified memory for a predictable weight in the next regression update, and takes quadratic time and space plus the supplied memory. Pooling is a meaningful intervention in each. Neither method needs the cell to change the current draw. The weight changes future draws through the fitted mean and covariance. I found no static eligibility defect. This assessment covers the final texts and headers only.

| Submission | Correctness / 4 | Consequence / 3 | Final words | Nonblank header lines |
|---|---:|---:|---:|---:|
| Cedar | 4 | 2 | 869 | 74 |
| Iris | 4 | 2 | 818 | 75 |

Both have nontrivial guarantees for their actual rules in exact arithmetic. Their consequences differ. Cedar bounds regret in a small-budget regime, while Iris controls one component of the weight error. I count each as a specific new guarantee. Neither establishes a general improvement in regret, a superior estimator of the current noise, or a performance advantage over pooling. The common exposure inequality is an adaptation of BUCKET and carries no separate novelty credit.

## Cedar

The identity for a predictable gain follows by conditioning on history and the arm. The positive diagonal initial component and positive observation floor keep the covariance positive definite by the inverse update. Uniform mixing gives a probability floor of \(2^{-35}\) even at the largest parameters. In each occupied dyadic cell the preceding probability is at most twice the current one. Pairing is injective and future restrictions can be dropped on the nonnegative charge before conditioning at the earlier draw. Thus the stated \(2Q\) exposure holds for separated memory.

I tried an unseen optimum, an arbitrarily misleading kernel fit, and a rare shock followed by persistent errors. The clamp bounds the best score from above even when unvisited, since its center is then zero and losses are nonnegative. A repeated site's empirical mean is within the pathwise maximum played noise \(D\) of its mean. The two one-sided errors therefore total at most \(2D+2\sqrt Q\). The expected sum of played noise squares bounds both \(\mathbb E D^2\) and expected within-arm scatter by \(Q\). This gives expected pooled variance at most \(Q/T+Q/6\le Q\). For the projected part, stationarity bounds conditional score excess by \(\beta\sqrt K+2cK\) in expectation, and the excess is nonnegative so restricting to repeats cannot increase that cost. The first plays of suboptimal arms cost at most \(K-1\) and uniform draws add at most \(1/T\) in expectation. These terms verify the claimed coefficient 4.36. The argument survives the shock because it never conditions the budget on that path.

This is informative for sufficiently small positive budgets and applies equally to pooled memory. The two-variance calculation checks algebraically for fixed forecasts. Endogenous cell changes and inaccurate centering can defeat that example's motivation, as the submission allows. It proves no gain from memory in the regret bound.

## Iris

Positive observation weights ensure the stated least-squares identity and a nonincreasing covariance diagonal. At the extreme horizon the score spread is at most \(1+\sqrt{.9(.29)\log(8193)}<2.54\). The shifted projection multiplier is below 1.03, so the supplied lower probability bound exceeds \(2^{-32}\). Cell truncation cannot merge remote probability ranges. The same predictable pairing as for Cedar gives the separated exposure bound.

I tried residuals straddling the cap, a predictor far from the mean, and very small positive baseline variance. The log multiplier stays continuous at the cap and its global Lipschitz constant is at most \(\sqrt{.4/.75}\). Holding fit and scale fixed, multiplication by \(v\) cancels the squared normalization by \(\sqrt v\). The resulting bound per fixed arm is \((.4/.75)2Q=16Q/15\), including under adaptive laws. The prescribed pooled example has a squared stored error of one quarter until the next draw, and the two multipliers have ratio \(3.15/.75=4.2\). Its waiting-time lower bound is valid.

The precision guarantee concerns a single substitution within each realized update. It is a new consequence for this weighting rule even with a misspecified predictor. A law reversing the noise pattern can make the resulting weights poor forecasts. The example does not show the proposed policy induces that schedule, and the bound cannot compare full fitted trajectories. Those limitations justify the narrower consequence score.

Both zero-budget branches visit each site before committing and satisfy the stated almost-sure regret bound. No data, executions, or empirical claims enter these scores.
