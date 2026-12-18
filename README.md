# Stabilizer Generator Copy Threshold

**How many identical copies of an unknown stabilizer state are needed to certify a nonidentity stabilizer direction in one measurement?** The minimum depends on the arithmetic of the local dimension.

The input is one packet of independently prepared copies of the same unknown pure stabilizer state on $`n`$ qudits of prime dimension $`p`$. The signed eigenvalues are unknown. The task is to return a nonzero unsigned Pauli/Weyl label belonging to the state's stabilizer subspace, or to flag an inconclusive outcome. Every input copy is charged.

| Local dimension | First packet size allowing unambiguous extraction | Nonzero success of the explicit sampler at onset |
|---|---:|---:|
| Qubits, p = 2 | 4 | $`1-2^{-n}`$ |
| Odd primes p = 3 or p = 1 mod 3 | 3 | $`1-p^{-n}`$ |
| Odd primes p = 2 mod 3 | 4 | $`1-p^{-n}`$ |

Below the onset, for a packet of $`k`$ copies, the optimal worst-case success probability when a nonzero label must always be reported is exactly

```math
P_{\mathrm{opt}}(p,n,k)=\frac{1}{1+p^{n+1-k}}.
```

The same bound applies to the confidence of any announced nonzero label under a uniform signed-stabilizer prior, even with postselection. Thus no smaller packet can extract even one nonzero direction unambiguously with positive probability on any source.

At the onset, a transversal, ancilla-free Clifford receiver samples the underlying stabilizer subspace uniformly. Above the onset, the construction can repeat independent packets. The identity label is a genuine inconclusive event, not a successful generator. No finite packet can guarantee a correct nonzero answer on every run for every source. On one qudit the onset sampler attains the optimal unambiguous conclusive probability; a closed-form extension covers odd-prime copy counts coprime to the local dimension.

## Run the direct generator sampler

1. Select a nonzero vector of copy weights with vanishing sum and vanishing sum of squares modulo the odd prime. For example use (1,1,1) at p = 3, (1,2,3,4) at p = 5, or (1,2,4) at p = 7. For qubits use four equal weights.
2. On each physical site, apply a reversible linear Clifford across the incoming copies to diagonalize the commuting weighted shift and clock observables.
3. Read two output coordinates in conjugate bases, form the symplectic character label from the classical outcomes, and return it only if nonzero.

The [circuit and exact guarantee](science/construction.md) charge the full packet and all gates. At fixed prime dimension the gate count is linear in site count; depth is constant when corresponding sites of the copies can interact in parallel. The subcritical optimality proof allows unrestricted POVMs, not just this circuit class.

## Read the science

| Question | Account |
|---|---|
| What copies, promises, scores and quantifiers define the problem? | [Model and precise results](science/model.md) |
| How do weighted Weyl characters produce the direct sample? | [Exact sampling construction](science/construction.md) |
| Why do arbitrary measurements fail below the arithmetic threshold, and what attains the bound? | [Converse and exact finite-packet optimum](science/converse.md) |
| What survives imperfect packets, phase drift, and larger copy budgets? | [Extensions and limitations](science/extensions.md) |
| Which established tools and related sampling algorithms are inherited? | [Related work](references/RELATED_WORK.md) and [bibliography](references/references.bib) |
| Which finite calculations reproduce key identities? | [Verification](verification/README.md) |

## Learn the project

The single educational anchor is **Daniel Gottesman, *Surviving as a Quantum Computer in a Classical World* (2024 author's draft)**. The [Gottesman bridge](learning/GOTTESMAN_BRIDGE.md) develops the connection from prime-dimensional Pauli operators and Clifford gates to the copy-weight measurement. The [30-milestone map](learning/MILESTONES.md) leads from the stabilizer formalism through the construction, converse, and operational scope. The [reading guide](llms.txt) maps scientific questions to proofs and reproducible checks.

## Reproduce the finite checks

From the repository root:

```bash
python3 verification/run_all.py
```

Finite calculations test arithmetic witnesses, representative stabilizer ensembles and measurement identities; they are not a replacement for the general analytical proof. See the [verification guide](verification/README.md) for coverage and requirements.

## Scope

The copy threshold is for a single fresh packet with no source-dependent prior information. The output is an unsigned Weyl direction, not an eigenvalue or complete classical description. This is not a lower bound on general sequential or adaptive stabilizer learning across many packets; ordinary protocols can combine earlier outcomes. The construction and its no-ancilla gate count assume ideal native Clifford measurements and stated connectivity, not a hardware benchmark.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
