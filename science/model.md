# Model and exact claims

A stabilizer description contains a commuting family of Weyl observables and the eigenvalues selecting one joint eigenstate. Here the unknown object is a pure stabilizer state, and the receiver need only report one nonidentity member of its commuting family, without an eigenvalue. The observable itself is the output; a complete classical description of the state is not required.

## Registers and Weyl labels

Fix a prime local dimension $`p`$ and an integer $`n\ge1`$. Write $`D=p^n`$ and let $`V=\mathbb F_p^{2n}`$ be the Weyl label space. For labels $`v=(x,z)`$ and $`v'=(x',z')`$, use the alternating form

```math
[v,v']=z\cdot x'-x\cdot z'.
```

On a single qudit, let $`X|j\rangle=|j+1\rangle`$ and $`Z|j\rangle=\omega^j|j\rangle`$, where $`\omega=e^{2\pi i/p}`$. For odd $`p`$, take $`W_v=\omega^{x\cdot z/2}X^xZ^z`$; tensor-product notation over the sites is implicit and $`1/2`$ denotes the inverse of two in the field. Then

```math
W_vW_{v'}=\omega^{[v,v']/2}W_{v+v'},
\qquad
W_v^\dagger=W_{-v}.
```

For $`p=2`$ use the Hermitian Pauli representative $`W_v=i^{\sum_j x_j z_j}X^xZ^z`$. Products in this convention may contain fourth roots of unity; commutativity is still determined by $`[v,v']`$. For each prime, the Weyls have orthogonality relation $`\mathrm{Tr}(W_v^\dagger W_{v'})=D\,\delta_{v,v'}`$.

A maximal isotropic subspace $`L\subset V`$ has dimension $`n`$ and equals its symplectic orthogonal $`L^\perp`$. Its commuting Weyls admit $`D`$ distinct one-dimensional joint eigenspaces. A pure stabilizer state $`|s\rangle`$ is a unit vector in one of these, with physically irrelevant global phase omitted. Write $`L_s=L`$. For odd primes the eigenvalue assignment on $`L`$ is a character; for qubits the assignments obey the phase convention above, and their ratios are characters. In both cases

```math
|\langle s|W_v|s\rangle|=
\begin{cases}
1, & v\in L_s,\\
0, & v\notin L_s.
\end{cases}
```

For the second line, use a member of $`L_s`$ with nonzero symplectic pairing with $`v`$ and conjugate $`W_v`$.

## One-packet access and outputs

In one attempt, the receiver receives precisely $`k\ge1`$ independent identical physical copies of the unknown pure stabilizer state, hence the joint input density matrix

```math
\rho_s^{(k)}=(|s\rangle\langle s|)^{\otimes k}.
```

The receiver knows $`p,n,k`$, but has no previous state-dependent information, other copies, conjugated copies or access to a state-preparation or inverse-preparation oracle. Arbitrary joint quantum measurements, arbitrary state-independent ancillas, randomness and classical processing are allowed. Any such procedure which produces a classical report defines a POVM on the supplied joint input.

The report is one $`v\in V\setminus\{0\}`$. Success means $`v\in L_s`$. No eigenvalue and no basis of $`L_s`$ need be reported. An always-output procedure makes a nonzero report on every trial. A heralded procedure may instead announce failure; its declared nonzero report must be valid if the procedure claims unambiguous extraction. In particular a zero from a uniform label sampler must be counted as failure for the nonzero extraction task. Every consumed packet counts, including failures.

Two performance notions are relevant:

- For the uniform prior over all pure stabilizer states (equivalently, uniform $`L`$ and uniform compatible eigenvalues), the Bayes success of an always-output procedure is the probability that its single reported label is valid. Its worst-case success is the minimum over promised states.
- The conditional confidence of a report $`v`$ is the probability, under that prior and conditioned on the actual report, that $`v\in L_s`$. This is defined only for reports of positive probability. An unambiguous procedure requires no invalid reported labels for any promised state, with nonzero probability of a valid report for each state.

Clifford symmetries act transitively on all pure stabilizer states. A measurement can be randomized over these symmetries while undoing their induced action on the classical label. Thus optimization of always-output Bayes success also gives the optimal worst-case success. This argument does not equate arbitrary source-dependent conditional acceptance rates with a minimax performance measure.

## Exact onset and subcritical optimum

Define

```math
k_*(p)=
\begin{cases}
3,& p=3\ \text{or}\ p\equiv1\pmod3,\\
4,& p=2\ \text{or}\ p\equiv2\pmod3.
\end{cases}
```

**Theorem 1 (extraction onset).** A single packet permits positive-probability unambiguous nonzero extraction if and only if $`k\ge k_*(p)`$. At $`k=k_*(p)`$, an explicit ancilla-free Clifford measurement samples the uniform distribution on $`L_s`$, including zero. It heralds a valid nonzero label with probability exactly $`1-D^{-1}`$ for every promised state. The zero case is inconclusive. For additional supplied copies, discarding the surplus retains this guarantee.

**Theorem 2 (exact subcritical decision law).** For every $`1\le k\lt k_*(p)`$, even an unrestricted POVM obeys

```math
\Pr(v\in L_s\mid\text{report }v)
\le \frac{1}{1+p^{n+1-k}}
\qquad(v\ne0).
```

The bound also applies to confidence conditioned on any collection of nonzero-report outcomes. The optimal Bayes and minimax success probabilities among always-output procedures are both exactly

```math
P_{\mathrm{opt}}(n,p,k)=\frac{1}{1+p^{n+1-k}}.
```

For completeness, $`k=0`$ would give success $`1/(1+p^n)`$ by random guessing, but that case is outside the stated packet theorem. At fixed $`p,k`$ below onset the success probability decays exponentially as $`n`$ increases. At onset the constructive probability of extracting a valid nonzero label tends to one.

The lower bound and sharpness are proved in [the converse](converse.md). The [explicit native measurement](construction.md) supplies the other direction of Theorem 1.

## Why certainty on every run remains impossible

No finite packet permits an always-output procedure that is correct with probability one on every promised state. Consider the computational stabilizer $`|0\rangle^{\otimes n}`$ and the product Fourier-basis stabilizer $`|+\rangle^{\otimes n}`$. Their unsigned stabilizers are complementary Lagrangians and have disjoint nonzero label sets. A perfectly correct always-output measurement would distinguish these two states with certainty. But their $`k`$-copy overlap has magnitude $`p^{-nk/2}>0`$, so no such measurement exists. The same argument rules out always-output Bayes success one under the full finite-support prior.

The onset concerns **unambiguous nonzero reports with possible failure**, not perfect discrimination or perfect nonzero reports on every trial. The above-onset probability $`1-D^{-1}`$ is an achievable rate of that particular uniform sampler, not an asserted optimum among all measurements.

## Scope of the result

The theorems price the number of identical physical copies in one fresh packet for this one classical output. They do not give a lower bound on total copies or coherent memory in multi-packet adaptive learning, where later output decisions can exploit accumulated state-dependent classical records. They also do not assume a free method for producing the unknown state or a guarantee of state purity under noise. The field argument uses prime local dimensions; prime powers and other composite dimensions are not covered by these prime-dimensional optimality theorems. For integer powers of two and primitive output labels, see the [separate model and threshold](primitive-extraction.md).

