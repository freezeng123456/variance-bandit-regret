# Choosing how long to wait when the noise promise is uncertain

**Question.** How much can a policy save on nearly noiseless searches if it must also cope with a variance cap that holds only in expectation?

**Assumptions.** Fixed candidate count and positive variance budget. A public history determines each bounded observation law with constant conditional means. Fresh actions are private. A single policy must satisfy the looser promise's regret limit and minimize regret under the stronger promise.

**Evidence.** The [known-order proof](../reconstruction/THEOREM.md) predicts different inspection rates. Its lower examples all share the same deterministic reference. Its comparison policy has a separate variance account at each waiting time.

**Obstacle.** The two lower bounds cannot simply be added. The same observation can carry information under both laws, and policies can randomize the inspection times.

**Decisive test.** Check whether the likelihood under the weaker promise has an upper bound at the time the stronger promise first supplies substantial evidence. Compare the resulting cost with the number of checks made by a single policy. Two blinded submissions address a fixed pair. The broader test allows the moment orders to move with the horizon.
