# Reproduce the finite checks

Run from the repository root:

```sh
python3 verification/run_all.py
```

The suite uses Python 3.8 or newer and only its standard library. All calculations are deterministic and exact: modular arithmetic, integer root-of-unity counts and rational probabilities. It requires no device, numerical tolerance, random seed, data files or network access.

## What each check establishes

| Check | Coverage | Relation to the scientific account |
|---|---|---|
| Singleton moment fibers and sampler weights | Odd primes 3, 5, 7, 11, 13, 17, 19, 23, 29 and 31; qubit tensor powers with one through four copies | The finite-field constraints in the lower-bound and commuting-Weyl constructions. |
| Elementary row gates | Every computational input tuple and every one-site Weyl label for prime dimensions 2, 3, 5 and 7 | Construct the invertible basis change, synthesize it from row gates and check both the basis action and Weyl conjugation, including the qubit phase convention. |
| Exact Fourier probabilities | All 6, 12, 30 and 56 signed one-site pure stabilizer states in the same prime dimensions | Verify the sampler produces the uniform distribution on the appropriate stabilizer line, including the zero label. |
| Entangled graph-state Fourier probabilities | One two-site graph stabilizer with nontrivial local phases in each of dimensions 2 and 3 | Check independent transversal basis changes on an entangled input, including the identity probability. |
| Intersection moments and incidence | All Lagrangians in the two-site symplectic spaces over the same four prime fields | For a fixed nonzero target vector, test the conditional intersection-moment ratio for every compatible reference Lagrangian and powers one through five; verify uniform-prior membership and exact collision-test posterior in the subcritical regime. |
| One-site tag Gram minima | Odd primes 3, 5, 7 and 11, at the coprime copy counts printed below | Directly enumerate the relative quadratic-form values; test the finite-basis Fourier eigenvalues and the coupled computational-tag block through exact trace and determinant. Verify the exceptional qutrit onset fiber separately. |

The one-site probability calculation constructs the weighted basis permutation on the tensor-power input, measures the first output coordinate computationally and the second in its Fourier basis, and sums over the remaining coordinates. For odd primes the tested amplitude sums consist of either identical or mutually cancelling prime roots of unity. For qubits the corresponding sums of fourth roots are evaluated as integer real and imaginary parts. Thus these examples do not depend on floating point approximations. The entangled graph-state checks apply the same amplitude-count method to two sites. The separate intersection-moment checks operate on phase-space subspaces, not on physically simulated statevectors.

## Expected results

The printed weight witnesses are chosen by deterministic lexicographic enumeration. The finite gate counts use generalized weighted SUM, nonzero scale and swap row gates; they are counts for these example basis changes, not a claim of optimal native circuit size.

The final portion of the output is

```text
qubit equatorial average: extreme fibers singleton for k=1,2,3
p=2: 8 row gates; all 6 one-site stabilizers sample uniformly (zero included)
p=3: 7 row gates; all 12 one-site stabilizers sample uniformly (zero included)
p=5: 10 row gates; all 30 one-site stabilizers sample uniformly (zero included)
p=7: 7 row gates; all 56 one-site stabilizers sample uniformly (zero included)
p=2, n=2: entangled graph stabilizer samples uniformly (zero included)
p=3, n=2: entangled graph stabilizer samples uniformly (zero included)
p=2, n=2: all 15 Lagrangians checked; overlap ratio, prior, and conditional posterior exact
p=3, n=2: all 40 Lagrangians checked; overlap ratio, prior, and conditional posterior exact
p=5, n=2: all 156 Lagrangians checked; overlap ratio, prior, and conditional posterior exact
p=7, n=2: all 400 Lagrangians checked; overlap ratio, prior, and conditional posterior exact
p=3: exact one-site tag Gram minima at k=[1, 2, 4, 5, 7, 8]: 0, 0, 2/3, 2/3, 8/9, 26/27
p=5: exact one-site tag Gram minima at k=[1, 2, 3, 4, 6, 7]: 0, 0, 0, 4/5, 24/25, 24/25
p=7: exact one-site tag Gram minima at k=[1, 2, 3, 4, 5, 6]: 0, 0, 6/7, 6/7, 6/7, 48/49
p=11: exact one-site tag Gram minima at k=[1, 2, 3, 4, 5]: 0, 0, 0, 10/11, 120/121
qutrit k=3: diagonal moment fiber has exactly three words
All exact finite checks passed.
```

The earlier lines report the finite-field weight witnesses for the ten odd primes.

## Scope

These are finite consistency checks for the constructions, moment inequalities and probability conventions. The general arbitrary-POVM converse, nonabstaining optimum below the onset, saturation by a covariant pretty-good measurement and resource bounds rely on the analytical proofs in [the scientific account](../science/README.md). In particular, the script does not construct an exponential-size pretty-good measurement or optimize joint conclusive success for multiple qudits at and above the onset. The one-qudit Gram check tests the spectral formula in [the conclusive-success refinement](../science/extensions.md#2-exact-unambiguous-conclusive-probability-on-one-qudit); the analytical reciprocal-frame argument establishes its optimality. Its uniform-sampling test explicitly includes the identity outcome. It does not interpret that outcome as a valid nonzero generator or assert deterministic exact nonzero recovery.

## Primitive-label checks

The prime-power extension has three independent finite checks, separate from the prime-dimensional suite above. Python 3 with NumPy installed is needed for the second script; the other two use only the standard library. From the repository root:

```sh
python3 verification/verify_primitive_n1.py
python3 verification/verify_primitive_n2.py
python3 verification/verify_primitive_span.py
```

- **One qudit at dimension eight.** Enumerate the 12 free lines and all 96 signed states by support and eigenphase recurrence. Check both half-period fourth-copy amplitudes coincide for all 88 states outside the computational line.
- **Two qudits at dimension eight.** Enumerate all 960 free maximal isotropic modules through Fourier, phase and SUM actions, and their 61,440 signed states by Weyl recurrences. The polynomial witness vanishes exactly for the 60,672 wrong-label states; the calculation uses integer arithmetic in the cyclotomic basis with eighth power of the primitive sixteenth root equal to minus one, without tolerance. The independent proof treats entangled as well as product states.
- **Span and five-copy coefficients.** Verify the full ordered-tuple identity for the six affine classes of a binary four-dimensional space by rational enumeration. Check coefficient sums and square congruences in the five-copy lift through exponent 64.

The proofs in [primitive extraction](../science/primitive-extraction.md) and [its converse](../science/primitive-converse.md), rather than finite enumeration, establish the general stated claims. In particular the span certificate's orbit proof holds at every size covered by the theorem, and the lifting proof holds for every exponent at least three. The one- and two-site conclusive probabilities are achievable guarantees, not asserted optima.
