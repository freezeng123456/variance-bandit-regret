# A finite-horizon test of memory in kernel search

A learner chooses one of K sites at each time to **minimize** a loss. Entries are bounded in \([0,1]\), with constant conditional means. The vector law may react to past actions or observations before the learner draws its next action. The learner observes the selected loss. The sum of per-round maximum conditional variances has expectation at most the provided Q. For motivation see [the probability-bucket policy](../BUCKET.md). Earlier reduced policies have lost to MOSS or greedy play. No benchmark outcomes are given here.

Design a practical policy that makes use of observation memory separated by sampling probability. Give a reason to expect this mechanism to help when noise can follow earlier choices. Use the known site similarity matrix if useful. It is positive definite with diagonal one from a Matérn kernel on the supplied sites, with no promised norm bound or sampled prior for the mean vector. You may design your own predictor, amount of optimism, loss normalization, regularizer, or hybrid strategy. Explain the operation and limitations. Mark every departure from the proved reference and state exactly which guarantees you can defend. Practical success and proven properties are judged separately.

## Submission

Write an anonymous C++17 header defining a struct named Policy in the global namespace. Include "base.hpp" and use only its facilities. The harness calls

    Policy(int K, int T, double Q, const Matrix& gram)
    Vec propose(int t, const Memory& history, vector<int>& cell)
    void update(int i, double loss)

Times and arm indices start at zero. Each request gets a zero-filled K-vector of cell indices. Set each arm's cell to an integer in [0,127] based on predictable quantities. Use history.read(i,cell[i]) for that arm's most recent loss in the selected probability range. The return is −1 if no observation is available. The harness samples the returned probability vector, stores the played loss in that cell and calls update. Use normalized finite probabilities (sum within \(10^{-9}\) of one). You may also hold your own counts, running statistics and internal state. No access to unobserved data, benchmark mode or random seeds. Do not write to memory directly. Do not keep a parallel set of probability-specific histories or implement a way to bypass the ablation.

In the paired ablation the same code runs with all cells pooled per arm. Both modes have to be sensible policies. Do not detect or compensate for the other mode deliberately. A vacuous or artificially damaging intervention is ineligible. You must rely on a sampling-probability partition for at least part of your decisions and use the supplied project(A,beta,c) solver, which implements the map in BUCKET.md. It requires c>0, beta≥0. Other rules and warm starts are allowed. Parameters satisfy \(2\le K\le128,\ K\le T\le16384,\ 0\le Q\le T/4\).

The criterion is low mean cumulative true gap divided by horizon. Aim to improve both MOSS and your own pooled version on fresh objectives including fixed and responsive noise. Greedy and the theorem policy will also be reported. A good result across environments matters. Do not assume a known split of families. Limit cost to O(K²) arithmetic per round plus at most two projections, O(K³) initialization, O(K²+128K) memory. No external libraries, persistent state, files, macros, harness access, callback side effects, random generation or multiple statements jammed together. Keep code readable.

Budget for the original draft and the final submission is 100 nonblank header lines and 900 whitespace words of Markdown each. A separate single review permits up to 40 inserted or replaced nonblank lines and 450 inserted or replaced words. No identifying or process information in the answers. Read only this question, [base.hpp](base.hpp), [BUCKET.md](../BUCKET.md), and your own assigned artifacts. A syntax-only compile from standard input is allowed. No data or empirical tuning, web, other files, external assistance or subagents.
