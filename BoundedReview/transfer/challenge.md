# A fixed cloud with unknown noise

For fixed \(K\ge2\), let \(\mathcal M\subset(0,1)^K\) be a known full-dimensional compact convex set. An ellipsoid of kernel values on a fixed cloud is one example. Independent exogenous vectors in \([0,1]^K\) have common mean \(\nu\in\mathcal M\). Their laws can differ at every time. Dependence within a time is arbitrary. Observe only the chosen coordinate. A policy knows K, horizon T and the class, but has no variance input. Demand
\[
 \mathbb E\sum_{t=1}^T(\max_i \nu_i-\nu_{I_t})
       \le C_{K,\mathcal M}\big(\log(eT)+\sqrt Q\big),\qquad
 Q=\sum_{t=1}^T\max_i\operatorname{Var}(Y_{ti})
\]
for **every** horizon and law, including boundary means and arbitrarily small gaps. You may take a fresh restart of a policy with this guarantee as a given black box. You may also use exact optimization oracles over the known class. Computational efficiency is secondary.

Among such policy sequences, find the smallest possible leading coefficient of expected regret divided by \(\log T\) at **each fixed deterministic instance** \(Y_t\equiv\mu\) with \(\mu\) in the ordinary interior of \(\mathcal M\). Include ties. Prove a converse and give **one** policy sequence simultaneously achieving the coefficients and the uniform guarantee, or prove an obstruction. Give an interpretable structured example or a sharp failure case where feasible. State any restrictions. A theorem for a nontrivial subclass earns partial credit.

The supplied [unstructured analysis](../ADAPTIVE.md) can be used as a lemma with its stated assumptions, including the sharp deterministic result and its proof. Read the exogenous portions only. No literature search, other files, experiments or subagents. Use just this task, the supplied analysis and your own argument. Provide one anonymous mathematical answer in Markdown. No author, role, process, time, identities or other identifying signals. No post-submission changes except the single specified review stage.
