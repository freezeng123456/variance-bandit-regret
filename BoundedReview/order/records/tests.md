# Withheld tests for the blind assessor

The common target is a conjecture to verify independently. The anticipated hard-class coefficient per suboptimal arm in units of \(B\) is \(1/\log 2+s\). A different proved coefficient is a successful correction. For each submission record pass or fail for these four tests and a one-sentence reason.

1. At \(s=1/\log2\), the hard-only and average-only constraints considered separately suggest identical lower bounds on the deterministic reference. Does the proof correctly address possible overlap, including early probes that buy substantial late evidence? Test a transcript with an unusually large cluster of early pulls.
2. At \(s=1/10\), allow a policy to randomize heavily over waiting lengths and across arms. Is the lower transfer still valid without a deterministic schedule or a pathwise regret restriction? Check all-policy validity of the law and dependence of null gaps.
3. At \(s=10\), the average-budget class may spend its budget on rare surviving histories. Does the upper bound meet the actual exponential constraint including multiplicative factors and restarts? Does the count include comparisons after the policy changes its inspection frequency?
4. With tied maximizers and a \(T^{-1/2}\) gap at another site, test eligibility under both promises when the environment responds to previous actions and observations. Include incomplete comparisons. Reject any argument needing a fixed gap or fresh marks visible before the kernel.
