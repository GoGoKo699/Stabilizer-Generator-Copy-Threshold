# Learning milestones

Thirty milestones form one dependency-ordered route. The first ten are background/preliminaries, the remaining twenty trace the scientific narrative from the operational question to construction, converse, sharpness, implementation and scope. The selected textbook is John Watrous's The Theory of Quantum Information (2018); use the [source bridge](WATROUS_BRIDGE.md) for version and section references. Each milestone specifies a question and the understanding needed to answer it, not a record of a learner's performance.

## Background and preliminaries (1–10)

### 1. Prime-dimensional basis
- **Question:** How does a qudit differ from a qubit when its local dimension is prime?
- **Understanding target:** Work with computational labels in the field of size $`p`$ and understand modular arithmetic for labels.
- **Dependency:** None.
- **Connection:** The field structure later controls which copy coefficients can cancel Weyl phases.
- **Reference:** [Model](../science/model.md); Watrous §4.1.2 for Weyl foundations.

### 2. Shift, clock and commutation
- **Question:** How do the shift and phase operators act, and why does their order matter?
- **Understanding target:** Derive the scalar commutation phase by applying the two operators in opposite orders to a basis state.
- **Dependency:** 1.
- **Connection:** The commutation phase becomes the symplectic pairing of labels.
- **Reference:** [Model](../science/model.md); Watrous §4.1.2 for Weyl foundations.

### 3. Unsigned Weyl labels
- **Question:** What information is lost on quotienting the Pauli group by its scalar phases?
- **Understanding target:** Represent every direction by a vector in a $`2n`$-dimensional vector space and separate a direction from an eigenvalue.
- **Dependency:** 2.
- **Connection:** The required output is a direction; it is not a signed Pauli generator.
- **Reference:** [Model](../science/model.md); Watrous §4.1.2 for Weyl foundations.

### 4. Symplectic orthogonality
- **Question:** What geometric condition means that two Weyl directions commute?
- **Understanding target:** Compute the alternating pairing and identify orthogonal complements.
- **Dependency:** 3.
- **Connection:** Isotropy encodes joint measurability and the project's Fourier-support calculation.
- **Reference:** [Model](../science/model.md); Watrous §4.1.2 for Weyl foundations.

### 5. Pure stabilizers as maximal isotropic subspaces
- **Question:** Why does a pure stabilizer state have $`p^n`$ unsigned stabilizer labels?
- **Understanding target:** Relate a maximal commuting Pauli group to its one-dimensional compatible eigenspace, and recognize that its unsigned subspace is its own symplectic orthogonal complement.
- **Dependency:** 4.
- **Connection:** These facts determine both the successful labels and the identity probability.
- **Reference:** [Model](../science/model.md); Watrous §4.1.2 for Weyl foundations.

### 6. Different sign assignments, same subspace
- **Question:** Can two orthogonal states have the same unsigned stabilizer group?
- **Understanding target:** Identify the compatible eigenvalue assignments on a fixed maximal commuting subgroup; distinguish them from the subspace itself.
- **Dependency:** 5.
- **Connection:** Unknown signs must not shift the extractable label distribution.
- **Reference:** [Model](../science/model.md); Watrous §4.1.2 for Weyl foundations.

### 7. Clifford action
- **Question:** How can a known Clifford transform an arbitrary nonzero label into a standard phase direction?
- **Understanding target:** Explain how commutation-preserving linear changes of symplectic labels are realized by Clifford gates and how Pauli conjugation adjusts eigenvalues.
- **Dependency:** 4–6.
- **Connection:** Symplectic symmetry reduces the lower-bound calculation to the first site and later makes Bayes optimality uniform over inputs.
- **Reference:** [Converse](../science/converse.md); Watrous §4.1.2 for Weyl foundations.

### 8. Weyl expectations of stabilizer states
- **Question:** Why do Weyl operators outside the stabilizer have zero expectation?
- **Understanding target:** Use a stabilizing operator with a nontrivial commutator to force a vanishing matrix element, and compare it with the eigenvalue inside the group.
- **Dependency:** 2, 5, 6.
- **Connection:** These two types of expectation generate the Fourier indicator used by the upper bound.
- **Reference:** [Construction](../science/construction.md).

### 9. Character orthogonality
- **Question:** How does a Fourier transform turn a subgroup indicator into the uniform measure on its orthogonal complement?
- **Understanding target:** Derive cancellation of a nontrivial character sum and normalization of the inverse transform over the finite symplectic label group.
- **Dependency:** 4, 5.
- **Connection:** Sampling is possible once a measured representation has expectation one inside the unknown subspace and zero outside it.
- **Reference:** [Construction](../science/construction.md).

### 10. Measurements and averaged states
- **Question:** How does a positive operator-valued measurement test a mixture of unknown quantum states?
- **Understanding target:** Express an outcome probability by the trace pairing of an effect and a density matrix; use linearity and positivity to transfer an operator inequality to every effect.
- **Dependency:** 1, 6.
- **Connection:** A positive-semidefinite order bound on two ensemble moments will constrain all packet measurements, not just circuits built from Clifford gates.
- **Reference:** [Converse](../science/converse.md); Watrous §2.3.1.

## Scientific narrative (11–30)

### 11. One fresh packet, one declared label
- **Question:** What is supplied and what counts as a successful answer?
- **Understanding target:** Specify identical signed pure-stabilizer copies, no prior state-dependent record, a nonzero unsigned output, and possible abstention.
- **Dependency:** 3, 5, 6, 10.
- **Connection:** The resource is total supplied copies in that packet, not retained quantum memory or the total cost of an adaptive state-learning algorithm.
- **Reference:** [Model](../science/model.md).

### 12. Three notions of success
- **Question:** Why are conditional correctness, unconditional success, and deterministic certainty different?
- **Understanding target:** Track accepted correct labels, accepted wrong labels, and abstention separately; distinguish a promise of no error on accepted outcomes from returning a valid nonzero label every run.
- **Dependency:** 11.
- **Connection:** The identity sample has to be flagged even though the exact distribution is supported on the correct group.
- **Reference:** [Model](../science/model.md).

### 13. A baseline prior for one candidate
- **Question:** Before reading any copies, how likely is a fixed nonzero direction to belong to a uniformly random stabilizer?
- **Understanding target:** Count nonzero labels in a maximal isotropic subspace and compare them with all nonzero symplectic labels, obtaining $`1/(p^n+1)`$ by symmetry.
- **Dependency:** 5, 7, 11.
- **Connection:** This prior odds ratio is amplified by the copy measurement in the exact subcritical success formula.
- **Reference:** [Converse](../science/converse.md).

### 14. Two simultaneous cancellations
- **Question:** Why does a weighted product of Weyl operators require both a linear and a quadratic coefficient constraint?
- **Understanding target:** Separate removal of the unknown eigenvalue phase from removal of the Weyl multiplication cocycle; derive the zero-sum and zero-square-sum conditions for odd primes.
- **Dependency:** 6, 8, 9.
- **Connection:** A measurement independent of the sign assignment needs both cancellations.
- **Reference:** [Construction](../science/construction.md).

### 15. Character measurement samples the hidden group
- **Question:** How do the two cancellations turn stabilizer expectations into an exact sample distribution?
- **Understanding target:** Show that the weighted commuting representation has expectation equal to the subspace indicator, and invert it using character orthogonality.
- **Dependency:** 5, 8, 9, 14.
- **Connection:** This gives uniform sampling without learning any unknown Clifford or stabilizer eigenvalue.
- **Reference:** [Construction](../science/construction.md).

### 16. The three-copy odd-prime arithmetic
- **Question:** Why are three copies enough for qutrits and primes congruent to one modulo three?
- **Understanding target:** Verify all-one coefficients in characteristic three and the coefficients from a nontrivial cubic root of unity in the other allowed fields; reduce the forbidden three-copy equation to a quadratic in the ratio of two coordinates.
- **Dependency:** 1, 14.
- **Connection:** The multiplicative group of the field controls which smallest weighted sampler exists.
- **Reference:** [Construction](../science/construction.md); [worked bridge examples](WATROUS_BRIDGE.md).

### 17. A four-copy solution for remaining odd primes
- **Question:** How does a fourth coordinate make the coefficient conditions solvable?
- **Understanding target:** Reduce the linear constraint to a three-variable homogeneous quadratic and understand the nonzero-solution argument; verify an explicit witness for the five-level case.
- **Dependency:** 14, 16.
- **Connection:** The exact existence result completes the odd-prime constructive onset at three or four copies.
- **Reference:** [Construction](../science/construction.md); [bridge](WATROUS_BRIDGE.md).

### 18. The exceptional binary convention
- **Question:** Why should qubit Pauli phases be treated separately rather than substituting $`p=2`$ in an odd-prime Weyl formula?
- **Understanding target:** Track the scalar phases of Hermitian Pauli products and see why four identical factors cancel them and the unknown signs.
- **Dependency:** 2–3, 14–15.
- **Connection:** Four-copy qubit extraction illustrates a separate characteristic-two mechanism.
- **Reference:** [Construction](../science/construction.md).

### 19. Reversible linear basis transformation
- **Question:** How can the two commuting weighted Weyl coordinates become two ordinary output measurements?
- **Understanding target:** Complete the coefficient vector to an invertible copy-index matrix with the needed row and dot-product constraints, then track how a basis permutation conjugates shift and clock operators.
- **Dependency:** 7, 14, 16–18.
- **Connection:** The character measurement becomes an explicit ancilla-free Clifford circuit rather than an abstract joint spectral measurement.
- **Reference:** [Construction](../science/construction.md).

### 20. Physical resource count and identity probability
- **Question:** What resources and failure probability remain once the circuit is compiled?
- **Understanding target:** Count all supplied copies, Gaussian-elimination gates per site, parallel corresponding-site depth, and the zero output with probability $`p^{-n}`$.
- **Dependency:** 11–12, 15, 19.
- **Connection:** Linear gate count at fixed prime and copy budget is compatible with a nonzero inconclusive probability; hardware routing is a separate resource.
- **Reference:** [Construction](../science/construction.md).

### 21. Positive and negative conditional packet ensembles
- **Question:** How can a label prediction problem become a two-hypothesis operator comparison?
- **Understanding target:** Define the averaged $`k`$-copy density matrices conditioned on a fixed candidate belonging or not belonging to the stabilizer subspace.
- **Dependency:** 10–13.
- **Connection:** Every reported nonzero label has its own pair of conditioned ensembles, so an order bound can apply to all labels.
- **Reference:** [Converse](../science/converse.md).

### 22. Standardizing the candidate and factoring the positive ensemble
- **Question:** What does a pure stabilizer state look like when it has the first site's phase direction?
- **Understanding target:** Use a Clifford to change coordinates, and decompose the positive states into computational-basis states on that site and independent stabilizers on the remaining sites.
- **Dependency:** 5–7, 21.
- **Connection:** The lower bound can compare a local phase-average with a local computational mixture before lifting to all sites.
- **Reference:** [Converse](../science/converse.md).

### 23. Odd-prime chirps and moment fibers
- **Question:** Why does averaging quadratic-phase states isolate fibers labeled by the first and second power sums?
- **Understanding target:** Expand a tensor power of a uniformly modulated chirp state, average its two independent phase parameters using character orthogonality, and identify the surviving equal-power-sum blocks.
- **Dependency:** 8–10, 22.
- **Connection:** The same coefficient conditions that help the upper bound decide whether computational diagonal tuples are isolated in this moment matrix.
- **Reference:** [Converse](../science/converse.md).

### 24. Singleton fibers below onset
- **Question:** Why does the absence of a nonzero coefficient solution create an operator inequality rather than just a failed construction?
- **Understanding target:** Translate a diagonal tuple in its moment fiber to the zero tuple, show that the power-sum equations have only the zero solution below onset, and compare the isolated diagonal block with the positive computational mixture.
- **Dependency:** 14, 16–17, 21–23.
- **Connection:** The singleton blocks prove positive-semidefinite domination by the negative ensemble, which applies to arbitrary quantum effects.
- **Reference:** [Converse](../science/converse.md).

### 25. Binary obstruction, twirl and posterior bound
- **Question:** How does the local moment-fiber inequality constrain reporting on the full prime stabilizer ensemble?
- **Understanding target:** For qubits average the four equatorial eigenstates to obtain singleton extreme fibers through three copies. In the prime cases, average the local inequality over Clifford symmetries fixing the label. Convert PSD order into an outcome-likelihood ratio and combine it with the prior to obtain $`(1+p^{n+1-k})^{-1}`$.
- **Dependency:** 18, 21–24.
- **Connection:** The ensuing posterior bound applies to every declared label even with arbitrary POVMs and abstention.
- **Reference:** [Converse](../science/converse.md); Watrous §2.3.1.

### 26. Exact saturation, minimax and certainty
- **Question:** Which guarantees are optimal, and can any finite packet yield certain nonzero success?
- **Understanding target:** Track compatible-character overlap moments and ensemble normalization to see the conditional and always-output attainments below onset, and Clifford symmetry giving a worst-input guarantee. Explain why nonorthogonal stabilizers with complementary groups prohibit deterministic certainty on every run.
- **Dependency:** 13, 21–25.
- **Connection:** Sharpness closes the prime-dimensional theorem before extending its arithmetic promise.
- **Reference:** [Converse](../science/converse.md); [Extensions](../science/extensions.md).

### 27. Integer-ring primitive output
- **Question:** Why does a nonzero label cease to be the same as a primitive label at dimension eight?
- **Understanding target:** For $`d=2^e`$, distinguish the integer ring from a field, identify odd coordinates as primitive, and show that a free maximal isotropic module is a direct summand with nonprimitive portion exactly twice the module.
- **Dependency:** 3–8, 11–12.
- **Connection:** The different output promise requires its own construction and converse, and a uniform module sample fails with probability $`2^{-n}`$.
- **Reference:** [Primitive extraction](../science/primitive-extraction.md); Watrous §4.1.2 for discrete Weyl operators.

### 28. Small-system primitive witnesses
- **Question:** How can a general four-copy POVM produce primitive labels even when a four-copy scalar-character architecture does not exist?
- **Understanding target:** Prove equality of the paired fourth powers for states not belonging to the candidate one-site line, then build the orthogonal witness projectors. For two sites derive the signed quartic difference and its squared overlap $`3/16`$; use the order-two shift relations for exclusion including entangled states.
- **Dependency:** 7, 10, 27.
- **Connection:** These probabilities give constructive small-system lower bounds, not the uniform guarantee in size and dimension.
- **Reference:** [Primitive extraction](../science/primitive-extraction.md); Watrous §7.1.1.

### 29. Wrong-label span and arbitrary-POVM no-go
- **Question:** Why does four-copy unambiguous extraction become impossible for dimension eight and at least five sites?
- **Understanding target:** Use diagonal phase averaging to constrain the ordered tuples, isolate affine binary spaces by Hadamard characters, group the tuples into six invariant classes, and evaluate the exact span certificate. Apply positivity of a measurement effect to show it annihilates the target state too.
- **Dependency:** 10, 23–24, 27–28.
- **Connection:** A span inclusion rules out any measurement, not merely one coefficient-vector construction.
- **Reference:** [Primitive converse](../science/primitive-converse.md); Watrous §§2.3.1, 7.1.1; [verification](../verification/README.md#primitive-label-checks).

### 30. Direct five-copy sampler and the learning boundary
- **Question:** Which new primitive-output threshold is exact, and what does it leave open?
- **Understanding target:** Lift the zero-sum weights $`(1,1,1,3,-6)`$ with square sum zero modulo twice the local dimension; derive the centered Fourier distribution and success $`1-2^{-n}`$. Combine with the large-system obstruction to obtain the exact first positive packet size at dimension eight and at least five sites. Keep other sizes, nonprimitive outputs and complete sequential learning separate.
- **Dependency:** 14–15, 26–29.
- **Connection:** Unlike the restricted scalar-character learning-width bound, the converse for this task covers unrestricted effects; the direct upper does not require a baseline or conjugated copy.
- **Reference:** [Primitive extraction](../science/primitive-extraction.md); [Sister learning account](https://github.com/GoGoKo699/Qudit-Stabilizer-Learning-Cost/blob/main/science/primitive_extraction.md); [finite verification](../verification/README.md).
