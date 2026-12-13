# Shared challenge

Read [the brief](../BRIEF.md) and [the candidate upper bound](../../BanditLab/bounded/TOURNAMENT.md) only. You may use its proved lemmas with their exact hypotheses. The lower bound in the brief can be taken as given. Derive a substantially simpler, quantitatively usable policy for the same upper bound. A partial result must specify exactly which regimes it covers and what is still missing. Aim for a new mechanism or a sharp limit to a tempting simplification. Merely substituting small constants into a proof that needs large constants does not prove the resulting policy. No outside data, internet, simulations, other local files, peer submissions or subagents. No contact with the assessor. Check your work analytically. A basic synthetic interface check of your own code is allowed.

Submit a mathematical argument, pseudocode or equivalent detailed description, limitations and one executable Python policy. State exactly which constants or operations in your implementation differ from the theorem, if any. The final text must stand alone without earlier drafts. Treat K≥2 and T≥1, with known Q in [0,T/4]. Write a function

    def policy(K, T, Q, rng):

returning a generator. Its first next() yields an integer arm in [0,K). Its subsequent .send(reward) yields the next arm. The harness will stop after T actions. Use only built-in Python, math and NumPy. rng is a private numpy.random.Generator. No files, persistent state, hidden harness access, or joined statements. Aim for at most linear work in T times K and at most O(T+K) memory. Use at most 64 nonblank lines of code, including imports and comments. Test tasks and baselines are hidden. The executable policy is the sole numerical submission. No edits after submission.

The final artifact is limited to 1,500 words of Markdown (whitespace count) and 64 nonblank Python lines. Total authored budget including review is 2,250 words and 96 code lines, under the stage instructions. All text and code are anonymous. Do not describe your role, process or author identity in the artifact. All policies are evaluated without knowledge of the order of rewards beyond the observed history. Noncompliance, an invalid action, or a numerical error is a failure. Policy runtime and decision quality are measured separately.

