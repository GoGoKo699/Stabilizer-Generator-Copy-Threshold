# Robustness and conclusive-success refinements

The exact onset proved in the [model](model.md), [construction](construction.md) and [converse](converse.md) concerns nonzero unsigned labels from a promised pure stabilizer state. It does not imply optimal conclusive probability for every larger packet. The following results sharpen that distinction and give controlled departures from the identical-copy promise.

## 1. General packet-size bounds above onset

Let $`k_*(p)`$ denote the exact minimum established for positive-probability unambiguous extraction and set $`m=\lfloor k/k_*(p)\rfloor`$. With $`k`$ copies of one signed state, partition the packet into $`m`$ disjoint minimal blocks and apply the character measurement independently to each. Return the first nonzero label, or an inconclusive answer if all outputs are zero. The worst-case conclusive probability is

```math
P_{\rm ua}(p,n,k)\ \ge\ 1-p^{-nm}.
```

This lower bound consumes at most $`k`$ copies in every attempt; unused residual copies are not free resources. It does not claim optimality for arbitrary joint measurement across all $`k`$ copies.

A different argument gives a universal upper bound. Consider the computational and Fourier product states $`|0\rangle^{\otimes n}`$ and $`|+\rangle^{\otimes n}`$. Their Lagrangians are complementary and their overlap has magnitude $`p^{-n/2}`$. A valid nonzero label for one cannot be valid for the other. Therefore a zero-error nonzero-extraction measurement on $`k`$ copies is an unambiguous discrimination measurement for this pair. If the two probabilities of an inconclusive result are $`q_0,q_1`$, positivity of the inconclusive effect and orthogonality of conclusive outcomes give

```math
p^{-nk/2}\ \le\ \sqrt{q_0q_1}.
```

In particular the worst-case inconclusive probability is at least $`p^{-nk/2}`$ and

```math
1-p^{-n\lfloor k/k_*(p)\rfloor}
\ \le\ P_{\rm ua}(p,n,k)
\ \le\ 1-p^{-nk/2}.
```

The same worst-case bound applies to the optimized uniform-prior average by Clifford symmetrization. Exact deterministic nonzero extraction is consequently impossible for any finite packet. The probability of always announcing a correct nonzero label, permitting wrong outputs, is bounded above by the Helstrom success for this two-state equal-prior test,

```math
P_{\rm det}(p,n,k)\le \frac{1+\sqrt{1-p^{-nk}}}{2}.
```

Indeed, outputting a valid nonzero element on this pair certifies the correct hypothesis, and every other outcome may be mapped to a binary guess. This upper bound remains valid under arbitrary joint POVMs. An always-announce lower bound follows from the block strategy by drawing a uniform nonzero label on an all-zero outcome; that random label is valid with probability $`1/(p^n+1)`$. These bounds need not meet.

## 2. Exact unambiguous conclusive probability on one qudit

For a single qudit a nonzero valid Weyl label specifies its entire stabilizer line, so this special case is equivalent to unambiguous identification of which stabilizer basis the state came from, without identifying the eigenvalue. It permits a sharp conclusive probability beyond the onset theorem.

Suppose $`p`$ is odd and $`p\nmid k`$. Put $`r=k-1`$, $`a=p^{-r/2}`$, and denote by $`\eta`$ the quadratic character of the prime field, taking values $`\pm1`$ on nonzero elements. Define the normalized Gauss sum

```math
\gamma_p=p^{-1/2}\sum_{x\in\mathbb F_p}\omega^{x^2}.
```

Its magnitude is one and $`\gamma_p^2=\eta(-1)`$. The optimal (uniform-prior and minimax) unambiguous success on one qudit is

```math
P_{\rm ua}(p,1,k)=
\begin{cases}
1-p^{-(k-2)/2},&k\ \text{even},\\
1-a,&k\ \text{odd},\quad
\kappa=\eta(k)\gamma_p^{k-1}=+1,\\
1-pa,&k\ \text{odd},\quad
\kappa=\eta(k)\gamma_p^{k-1}=-1.
\end{cases}
```

The signs and field arithmetic here use $`k`$ reduced modulo $`p`$ when evaluating the quadratic character. This result is specific to one qudit and the indicated coprime copy count.

**Reduction to pure basis tags.** The $`p+1`$ stabilizer bases consist of the computational basis and the bases of normalized chirps

```math
|b,s\rangle=p^{-1/2}\sum_{j\in\mathbb F_p}
             \omega^{b j^2+s j}|j\rangle,
\qquad b,s\in\mathbb F_p.
```

Write a computational string of length $`k`$ in the coordinates $`j=t\mathbf 1+y`$, with $`t=k^{-1}\sum_i j_i`$ and $`y\in H=\{y:\sum_i y_i=0\}`$. The coordinate permutation is unitary, identifying the tensor-copy register with a $`p`$-dimensional center and a relative register labeled by $`H`$. The computational stabilizer tensor factors as $`|t\rangle|R_\infty\rangle`$, where $`R_\infty=|0\rangle_H`$. A chirp tensor factors as

```math
\left(p^{-1/2}\sum_t\omega^{kb t^2+ks t}|t\rangle\right)
\otimes |R_b\rangle,\qquad
|R_b\rangle=p^{-r/2}\sum_{y\in H}\omega^{bQ(y)}|y\rangle,
\quad Q(y)=\sum_i y_i^2.
```

For each basis, averaging the unknown eigenvalue produces exactly $`I_p/p`$ on the center. Thus the optimal averaged unambiguous identification is an ordinary measurement on the $`p+1`$ pure basis tags $`R_b,R_\infty`$; averaging any full-register effect over the center gives a valid tag effect with identical success probabilities. Errors averaging to zero cannot hide nonzero errors on any individual eigenvalue, since all probabilities are nonnegative.

Let $`G`$ be the Gram matrix of these tags. Clifford covariance of the original signed stabilizer ensemble allows symmetrizing any unambiguous POVM so that every signed state has the same conclusive probability $`s`$, without changing its prior average. After reduction this yields equal conclusive probability for all the tags. If $`M_i`$ are the tag effects, each annihilates every incorrect tag. Therefore for any coefficient vector $`\alpha`$,

```math
\left\|\sum_i\alpha_i R_i\right\|^2
\ge\sum_j\left\langle\sum_i\alpha_i R_i\middle|
M_j\middle|\sum_i\alpha_i R_i\right\rangle
=s\sum_i|\alpha_i|^2.
```

Hence $`s\le\lambda_{\min}(G)`$. Conversely, if $`G`$ is invertible, construct reciprocal vectors $`\widetilde R_i`$ with $`\langle \widetilde R_i|R_j\rangle=\delta_{ij}`$ in the span of the tags. The effects $`\lambda_{\min}(G)|\widetilde R_i\rangle\langle\widetilde R_i|`$ sum to at most identity because the reciprocal frame operator has largest eigenvalue $`1/\lambda_{\min}(G)`$. They attain the same success probability on every tag. When $`G`$ is singular the symmetrized upper bound is zero. This proves the exact minimax and averaged optimum $`\lambda_{\min}(G)`$.

**Gram calculation.** Parametrize $`H`$ by the first $`r`$ coordinates and use $`y_k=-\sum_{i\lt k}y_i`$. Its quadratic form has matrix $`I_r+\mathbf 1\mathbf 1^T`$, determinant $`1+r=k`$, nonzero by hypothesis. Diagonalizing this nondegenerate form over the field and evaluating its one-dimensional Gauss sums gives, for $`b\ne b'`$,

```math
\langle R_b|R_{b'}\rangle
=a\,\eta(k)\gamma_p^r\,\eta(b'-b)^r,
\qquad
\langle R_\infty|R_b\rangle=a.
```

For completeness, a nonzero quadratic coefficient $`q`$ gives the sum $`\sum_x\omega^{q x^2}=\eta(q)\gamma_p\sqrt p`$ because each nonzero square has two roots; the normalized Gauss sum has unit modulus by finite character orthogonality, and conjugation multiplies it by $`\eta(-1)`$. Products of these sums yield the displayed determinant factor.

If $`r`$ is even, the finite-basis block of $`G`$ is $`(1-\kappa a)I+\kappa a J`$, where $`J`$ is the all-ones matrix. The $`p-1`$ finite-label modes orthogonal to the uniform vector thus have eigenvalue $`1-\kappa a`$. The uniform vector and the computational-basis tag give the remaining two-dimensional block

```math
\begin{pmatrix}
1&\sqrt p\,a\\
\sqrt p\,a&1+\kappa(p-1)a
\end{pmatrix}.
```

If $`\kappa=+1`$ its eigenvalues are $`1-a,1+pa`$; if $`\kappa=-1`$ they are $`1-pa,1+a`$. If $`r`$ is odd, the finite block is circulant with kernel proportional to the quadratic character. The uniform mode has eigenvalue one because the character sums to zero; the other Fourier modes have eigenvalues $`1\pm\sqrt p\,a`$ by the same Gauss identity. The uniform and computational tag block has diagonal entries one and off-diagonal $`\sqrt p\,a`$, giving the same extremes. These eigenvalues establish the formula.

In particular, for $`p\equiv1\pmod3`$ and $`k=3`$, the binary relative form is split ($`\eta(-3)=1`$), giving exact success $`1-1/p`$. For odd $`p\equiv2\pmod3`$ and $`k=4`$ the even-copy formula gives the same success. Thus at the onset the direct sampler is also conclusive-probability optimal on one qudit.

The two exceptional one-site onset cases are direct. At $`p=3,k=3`$, the negative chirp mixture's moment fiber containing $`|z\rangle^{\otimes3}`$ contains exactly the three computational diagonal strings. Every effect announcing the computational line annihilates their equal sum. Its conclusive probability on a computational eigenstate is consequently at most $`2/3`$. At $`p=2,k=4`$, averaging the four noncomputational eigenstates gives weight fibers modulo four and forces annihilation of $`|0000\rangle+|1111\rangle`$, bounding that success by $`1/2`$. Clifford symmetry transfers the bounds to every line, and the direct sampler attains both.

This single-site refinement does not determine the optimal conclusive probability at onset for $`n>1`$, or the general one-site formula for odd primes dividing the copy count. No above-onset deterministic optimum is asserted.

## 3. Stability for a nearly ideal input packet

Let $`|\Phi\rangle=|S\rangle^{\otimes k_*}`$ be the ideal packet for a target unsigned Lagrangian $`L`$. Suppose the actual packet is any state $`\rho`$ (not necessarily independently prepared) whose overlap with the ideal obeys

```math
\langle\Phi|\rho|\Phi\rangle\ge1-\delta.
```

The sum of the character projectors for labels outside $`L`$ is itself a projector and annihilates $`|\Phi\rangle`$. Hence the probability of a false nonzero announcement is at most $`\delta`$. Also the trace distance to the ideal packet is at most $`\sqrt\delta`$. Therefore

```math
\Pr(Y\notin L)\le\delta,\qquad
\Pr(Y\in L\setminus\{0\})\ge 1-p^{-n}-\sqrt{\delta}.
```

When the second lower bound is positive, the error probability conditional on announcing a nonzero label is at most $`\delta/(1-p^{-n}-\sqrt\delta)`$ (capped at one). More precisely it can be bounded using the observed nonzero probability. If each independent supplied copy has overlap at least $`1-\epsilon`$ with the same target, one may take $`\delta=1-(1-\epsilon)^{k_*}\le k_*\epsilon`$. This is a local robustness statement around a single ideal packet, not an unconditional certification guarantee for arbitrary nonstabilizer input states.

## 4. Common-mode versus differential eigenvalue changes

The identical-copy condition can be relaxed in one exact direction and must not be silently dropped. Suppose the inputs are product pure stabilizer states with the *same* unsigned Lagrangian $`L`$, but possibly different eigenvalue characters $`\lambda_i`$ for odd prime $`p`$. The weighted measurement has characteristic function

```math
\mathrm{Tr}(\rho R_u)=
\begin{cases}
\omega^{\sum_i c_i\lambda_i(u)},&u\in L,\\
0,&u\notin L.
\end{cases}
```

Its outcome is uniform on the affine coset

```math
\{y:[u,y]=\sum_i c_i\lambda_i(u)\ \text{for all }u\in L\}
=y_0+L.
```

The coset is nonempty by nondegeneracy of the symplectic pairing and linearity of the weighted character. It is $`L`$ exactly when the weighted character vanishes. In particular common-mode changes to the eigencharacters cancel. If the remaining weighted drift is nonzero, the coset is disjoint from $`L`$ and every label from this measurement is invalid for the promised task. The qubit four-copy version satisfies the analogous condition on the sum mod two of the relative sign characters with respect to one common signed reference; the reference sign itself cancels in the fourth power. This is why the exact copy theorem charges identical copies within one fresh packet, not arbitrary unrelated state preparations, even if their unsigned groups agree. It is not a general impossibility theorem for all measurements on a differential-drift source.

[Return to the scientific account](README.md).

## Separate prime-power primitive extraction

A distinct integer-ring extension proves four-copy small-system primitive witnesses, an arbitrary-POVM obstruction for dimension eight and five or more sites, and a direct five-copy sampler over powers of two. See [Primitive extraction](primitive-extraction.md) and [its converse](primitive-converse.md).
