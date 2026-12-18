# Educational bridge: Gottesman's stabilizer formalism

## Selected source and reading route

Daniel Gottesman, *Surviving as a Quantum Computer in a Classical World*, **2024 draft dated May 7, 2024**, [author-hosted PDF](https://www.cs.umd.edu/~dgottesm/QECCbook-2024.pdf). The title page establishes the date; the [2024 course page](https://www.cs.umd.edu/class/spring2024/cmsc858G/) explains the draft-version convention. Use this fixed edition rather than silently substituting a later draft. The source teaches stabilizer groups and Clifford transformations; the packet-extraction theorem and its converse are the scientific contribution developed here, not claims attributed to the textbook.

| Read in the 2024 draft | What to retain | Where it becomes useful |
|---|---|---|
| [§§3.2–3.3 (pp. 45–51)](https://www.cs.umd.edu/~dgottesm/QECCbook-2024.pdf#page=45) | Pauli operators and common eigenspaces | [Model: what an unsigned output means](../science/model.md) |
| [§3.5 (p. 56)](https://www.cs.umd.edu/~dgottesm/QECCbook-2024.pdf#page=56) | Binary symplectic labels and commutation | [Converse: change of basis and qubit case](../science/converse.md) |
| [§§6.1, 6.3 (pp. 87, 100)](https://www.cs.umd.edu/~dgottesm/QECCbook-2024.pdf#page=87) | Clifford conjugation, symplectic transformations, generators | [Construction: reversible linear change of coordinates](../science/construction.md) |
| [§4.4 (p. 69)](https://www.cs.umd.edu/~dgottesm/QECCbook-2024.pdf#page=69) | Nonbinary linear codes and finite-field linear algebra | [Construction: copy-index coefficient vectors](../science/construction.md) |
| [§8.1.1 (p. 126)](https://www.cs.umd.edu/~dgottesm/QECCbook-2024.pdf#page=126) | Prime-dimensional Pauli group, shifts and phases | [Model: odd-prime Weyl convention](../science/model.md) |
| [§8.2 (p. 131)](https://www.cs.umd.edu/~dgottesm/QECCbook-2024.pdf#page=131) | Qudit stabilizer codes and their dimensions | [Converse: sample space of signed pure stabilizers](../science/converse.md) |
| [§8.4 (p. 138)](https://www.cs.umd.edu/~dgottesm/QECCbook-2024.pdf#page=138) | Qudit Clifford group and symplectic actions | [Construction: native gate realization](../science/construction.md) |

Page references are to this draft. The sections on prime-power codes motivate a different setting but do not by themselves justify passing the packet theorem to arbitrary local dimension. Read the [milestone map](MILESTONES.md) alongside this bridge.

## From a stabilizing eigenoperator to an unsigned direction

For prime local dimension $`p`$, label each qudit by $`j\in\mathbb F_p`$ and use

```math
X|j\rangle=|j+1\rangle,\qquad Z|j\rangle=\omega^j|j\rangle,
\qquad \omega=\exp(2\pi i/p).
```

The Pauli group modulo its scalar phases is a symplectic vector space of dimension $`2n`$. A pure stabilizer state specifies a maximal isotropic subspace $`L`$ and compatible eigenvalues. The chapter's stabilizer of a code is a group of operators including appropriate scalar factors; the project's unsigned $`L`$ deliberately forgets those factors. For example, on a single qubit both eigenstates of $`Z`$ have the same unsigned direction. Neither the unknown eigenvalue nor the full state is demanded by the task. The identity label belongs to every $`L`$ and is therefore explicitly excluded as a successful output.

This translation is the essential starting point: distinguish membership in the unknown subspace from the eigenvalue problem for an already known element, and distinguish one certified element from complete group learning.

## Two cancellations on the copy index

Consider several copies of a pure stabilizer. For odd prime $`p`$, use a symmetric Weyl convention $`W_v`$. For a vector of coefficients $`c`$ over $`\mathbb F_p`$, form

```math
U_c(v)=\bigotimes_{i=1}^{k} W_{c_i v}.
```

Two independent identities are needed:

```math
\sum_i c_i=0,\qquad \sum_i c_i^2=0.
```

The first cancels the unknown stabilizer eigenvalue (a character). The second cancels the symplectic multiplication phase between $`U_c(v)`$ and $`U_c(w)`$, so these operators define a commuting representation of the additive label group. A joint character measurement then has a distribution whose Fourier transform is the indicator of $`L`$: a nonzero coefficient makes the single-copy expectation vanish for every label outside $`L`$, while the first identity makes the product equal to one inside $`L`$. The inverse transform is uniform on $`L`$ since $`L=L^\perp`$ for the symplectic pairing. The exact outcome zero occurs with probability $`p^{-n}`$ and must be counted as an inconclusive attempt, not a certified nonzero generator.

This is a different role for Clifford measurements than standard syndrome measurement of a chosen known stabilizer. Instead, the measurement is fixed in advance and its classical outcome gives a direction in the previously unknown group.

## Worked example: three copies for qutrits, four for five-level qudits

At $`p=3`$, choose $`c=(1,1,1)`$. Both sums vanish mod 3. In the one-qutrit case, if the hidden subspace is the line generated by the phase operator, the output consists of its three labels with equal probability; the two nonzero labels succeed with probability $`2/3`$ in total. The unknown eigenvalue of the phase operator is irrelevant.

At $`p=5`$, the analogous three-copy coefficient system fails. After eliminating the third variable using the zero-sum equation, the quadratic condition becomes

```math
2(x^2+xy+y^2)=0\pmod 5.
```

A nontrivial solution with $`y\ne0`$ would give a nontrivial cubic root of unity from $`x/y`$; none exists in $`\mathbb F_5`$. With $`y=0`$ it also forces $`x=0`$. But four copies admit $`c=(1,2,3,4)`$: the sums are 10 and 30, both zero mod 5. The measurement is now a uniform sampler on the hidden subspace. On four five-level qudits it announces a valid nonzero label with probability $`1-5^{-4}=624/625`$.

For comparison, with only three copies of four five-level qudits, the exact optimum for outputting a nonzero label is $`(1+5^2)^{-1}=1/26`$. Even after abstention, a declared nonzero label cannot have larger posterior correctness under the uniform signed-stabilizer prior. Thus the difference is not just failure to find a convenient circuit: [the converse](../science/converse.md) excludes every allowed packet measurement.

## Connecting Clifford algebra to implementation

Gottesman's symplectic Clifford description says an invertible linear map on computational labels has a Clifford implementation. In this packet circuit it acts across copies at each physical site, rather than along the physical qudit chain. For odd prime $`p`$, complete the isotropic coefficient vector to an invertible matrix whose first row is $`c^T`$ and whose second row has scalar product one with $`c`$; complete the other rows inside the orthogonal complement of $`c`$. A reversible linear basis transformation then moves the two commuting weighted Weyl coordinates into separate registers. Their conjugate-basis measurements return the two character coordinates. The [construction](../science/construction.md) supplies the exact coordinate convention, qubit treatment, and gate accounting; the number of extra ancillas is zero.

This implementation uses only the input packet and known Clifford gates. At fixed prime dimension, Gaussian elimination costs quadratically in the copy-index size per site, hence linearly in $`n`$ for the threshold packets. The parallel-depth statement assumes corresponding-site inter-copy connectivity; it does not price an arbitrary hardware routing graph.

## What the textbook does not establish

The no-go proof uses an order comparison between the two **averaged packet states** conditioned on a particular nonzero label being in or out of the hidden Lagrangian. The relevant ensembles and their higher-copy moments are not inferred merely from the stabilizer formalism. Read [the converse](../science/converse.md) for its singleton-fiber argument, finite-field geometry, and complete measurement attaining the subcritical Bayes and minimax bound. The qubit converse takes a separate phase-average route.

Finally, a uniform outcome law can be exact without returning a successful nonzero label every run. Nonorthogonal stabilizers with disjoint unsigned groups obstruct deterministic certain extraction for any finite number of copies. The theorem is about a fresh one-packet decision without previous state-dependent data, not a universal lower bound on total adaptive stabilizer learning. See [Extensions and scope](../science/extensions.md) for the boundary of the result and further guarantees.
