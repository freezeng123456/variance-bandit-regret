# Code & Mathematical Proof Audit — `variance-bandit-regret`

**Audit Date:** 2026-12-13  
**Target Journals Assessed:** COLT / NeurIPS / JMLR / *Annals of Statistics* (NOT SISC/JCP)  
**Overall Verdict:** **Clean Learning-Theory Result for COLT/JMLR; Zero Fit for SISC/JCP**

## 1. Automated Integrity & Verification Checks
- `shasum -a 256 -c RESEARCH.sha256`: **PASS**
- Python syntax (`py_compile`, 20 files): **PASS**

## 2. Mathematical Proof Audit (`BoundedReview/reconstruction/THEOREM.md`)
- **Strengths:** The unified $L_r$-norm variance-budget theorem giving leading minimax cumulative regret $(K-1)\frac{\log(1+\lambda S)}{\log(1+\lambda)}$ ($S = \log T / \log\log T$, $\lambda = 1 - 1/r$) smoothly interpolates between $r=1$ ($(K-1)\log T / \log\log T$) and $r=\infty$ ($(K-1)\log\log T / \log 2$). The single-alternative-per-arm lower bound via survival density $S$ and the public-filtration paired-contest upper policy are well-structured and avoid hidden-state measurability bugs.
- **Key Gaps & Limitations:**
  1. **Exponential $K$-Dependence in Upper Bound:** The switch bound $M + 1 \le (2^K - 1)(F + 1)$ introduces a $2^K$ factor in the lower-order remainder, so the result is strictly asymptotic in $T$ for *fixed* $K, Q$.
  2. **Weak Empirical Connection:** In the tournament benchmarks, simple greedy had the lowest mean regret on both panels, the `Hazel` policy failed, and the 96-objective kernel experiment showed no reliable gain from richer memory—none of which empirically validates the asymptotic $(K-1)m$ law.

## 3. Code Audit
- Missing root `requirements.txt` and root `verify.py` (verifier lives inside `BoundedReview/verify.py` and pins `NumPy 2.3.5`).

## 4. Actionable Recommendations
1. Target COLT or JMLR—completely drop SISC/JCP as targets.
2. Tighten the $2^K$ switch-counting bound to polynomial in $K$ if possible, and replace the disconnected empirical tournament with targeted synthetic horizon-scaling experiments that actually test the $r=1$ vs $r=\infty$ phase transition.
