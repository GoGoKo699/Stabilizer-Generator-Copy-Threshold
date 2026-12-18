# Direct sampling by a Clifford character measurement

This construction samples one Weyl direction from one fresh packet of identical copies. Its output includes the identity, which is detected and reported as inconclusive for the nonzero-extraction task.

## 1. Weighted Weyl cancellation

For an odd prime $`p`$, write $`\omega=e^{2\pi i/p}`$. With $`X|j\rangle=|j+1\rangle`$ and $`Z|j\rangle=\omega^j|j\rangle`$, take

```math
W_{(x,z)}=\omega^{x\cdot z/2}X^x Z^z,
\qquad
[u,v]=z\cdot x'-x\cdot z',
\qquad
W_u W_v=\omega^{[u,v]/2}W_{u+v}.
```

Here $`u=(x,z)`$, $`v=(x',z')`$, with division by two in the prime field. Choose a nonzero coefficient vector $`c=(c_1,\ldots,c_k)\in\mathbb F_p^k`$ satisfying two different cancellation conditions:

```math
\sum_i c_i=0,\qquad \sum_i c_i^2=0.
```

On $`k`$ copies consider the operators $`R_u=\bigotimes_i W_{c_i u}`$. The second condition cancels the projective multiplication phase, giving $`R_u R_v=R_{u+v}`$. This is an ordinary representation of the additive phase space $`\mathbb F_p^{2n}`$. Its character measurement is the projective POVM

```math
P_y=p^{-2n}\sum_{u\in\mathbb F_p^{2n}}\omega^{-[u,y]}R_u,
\qquad y\in\mathbb F_p^{2n}.
```

Finite character orthogonality proves that the projectors are pairwise orthogonal and sum to the identity. Equivalently this is a simultaneous eigenvalue measurement of the commuting $`R_u`$.

For a signed pure stabilizer state $`|S\rangle`$ with unsigned Lagrangian $`L`$, its expectations on $`L`$ form a character: $`\langle S|W_u|S\rangle=\omega^{\lambda(u)}`$ for $`u\in L`$, with linear $`\lambda`$. Outside $`L`$ these expectations vanish. On the identical-copy input the first cancellation condition removes the unknown character:

```math
\langle S|^{\otimes k}R_u|S\rangle^{\otimes k}
=\prod_i\langle S|W_{c_i u}|S\rangle
=\begin{cases}1,&u\in L,\\0,&u\notin L.\end{cases}
```

Outside $`L`$, any nonzero coefficient suffices for the vanishing factor. A character sum then gives

```math
\Pr(Y=y)=p^{-2n}\sum_{u\in L}\omega^{-[u,y]}
=p^{-n}\mathbf 1_{y\in L^\perp}
=p^{-n}\mathbf 1_{y\in L}.
```

The last identity uses maximal isotropy. Excluding the identity, the conclusive probability is exactly $`1-p^{-n}`$ for every signed input, with zero false announcements. The [converse](converse.md) shows that fewer copies cannot have even positive unambiguous success.

## 2. Why three or four copies suffice

- For $`p=3`$, choose $`c=(1,1,1)`$.
- If $`p\equiv1\pmod3`$, choose $`\zeta\ne1`$ with $`\zeta^3=1`$. Then $`c=(1,\zeta,\zeta^2)`$ satisfies both conditions.
- If $`p\equiv2\pmod3`$ is odd, the quadratic $`\sum_i c_i^2`$ has a nonzero root on the three-dimensional hyperplane $`\sum_i c_i=0`$ in four variables. Substituting $`c_4=-c_1-c_2-c_3`$ gives a homogeneous degree-two polynomial in three variables. By Chevalley–Warning the number of roots is divisible by $`p`$. Since the zero root exists, some nonzero root exists. No coordinate can vanish, as a three-coordinate solution would contradict the anisotropy argument in the converse.

Here Chevalley–Warning follows directly by summing $`1-Q^{p-1}`$ over the three free coordinates in the prime field: each monomial in $`Q^{p-1}`$ has total degree at most $`2(p-1)`$, so at least one coordinate has exponent below $`p-1`$ and its field sum vanishes. The constant sum also vanishes in the field. Thus the integer root count is zero modulo $`p`$.

For the qubit use the Hermitian section $`W_{(x,z)}=i^{\sum_j x_j z_j}X^xZ^z`$. A product of two Weyl operators may contribute a fourth-root phase; taking four equal factors eliminates it, giving $`R_u=W_u^{\otimes4}`$. Stabilizer eigenvalues are signs whose fourth powers are one. The same character measurement works with $`\omega=-1`$ and the binary symplectic form. This four-copy measurement is the established qubit Bell-difference/Fourier-sampling primitive; the distinct contribution for qubits is the copy-threshold converse and exact subthreshold success law.

## 3. Ancilla-free implementation

There is no need for a large Fourier transform on the phase-space labels. For a minimal coefficient vector $`c`$ above (including $`(1,1,1,1)`$ for qubits), choose an invertible $`k\times k`$ matrix $`B`$:

- The first row is $`c^T`$.
- The second row is $`d^T`$ with $`d\cdot c=1`$.
- The first row and rows three through $`k`$ form a basis of $`c^\perp`$.

Thus $`Bc=e_2`$ and $`B^Te_1=c`$. The permutation unitary $`U_B|q\rangle=|Bq\rangle`$ acts on the $`k`$ registers belonging to one corresponding site across the copies. It satisfies

```math
U_B X^c U_B^\dagger=X_2,\qquad
U_B Z^c U_B^\dagger=Z_1.
```

Apply it independently at every physical site. The character operators become products of $`X_2^xZ_1^z`$. Measure output register one in the computational basis and register two in the Fourier basis, recording the eigenvalue exponents $`v`$ and $`u`$ respectively. The measured character on $`(x,z)`$ is $`\omega^{x\cdot u+z\cdot v}`$, which identifies $`y=(v,-u)`$ in our convention. For qubits the same formula is over the binary field. Discard the unmeasured outputs; no additional quantum system is needed.

The following exact choices give small worked examples. Rows of $`B`$ are ordered as above; entries are reduced modulo the local prime.

| Local dimension | Coefficients | Rows of $`B`$ |
| --- | --- | --- |
| 2 | $`(1,1,1,1)`$ | $`(1,1,1,1);(1,0,0,0);(1,0,1,0);(1,0,0,1)`$ |
| 3 | $`(1,1,1)`$ | $`(1,1,1);(1,0,0);(2,0,1)`$ |
| 5 | $`(1,2,3,4)`$ | $`(1,2,3,4);(1,0,0,0);(2,0,1,0);(1,0,0,1)`$ |
| 7 | $`(1,2,4)`$ | $`(1,2,4);(1,0,0);(3,0,1)`$ |

In local dimension five the coefficient sum is ten, and the sum of squares is thirty, both zero modulo five. The row conditions also hold. For a one-site computational basis state the measurement keeps one coordinate zero and yields the other uniformly; this is uniform sampling from its stabilizer line.

The $`B`$ permutation factors by Gaussian elimination into $`O(k^2)`$ elementary row operations. A row addition is a generalized SUM gate (with coefficient); a nonzero row scaling is a one-qudit basis permutation, and a row exchange is a SWAP. These are Clifford gates. If the primitive SUM has coefficient one, an arbitrary nonzero coefficient is implemented by conjugating with local field-scaling permutations. Thus there are $`O(nk^2)`$ Clifford gates and depth $`O(k^2)`$ provided corresponding sites from the different copies can interact in parallel. At fixed local prime the depth is constant and gate count linear in $`n`$. These ideal counts do not cover additional physical routing or hardware latency.

Classical arithmetic for selecting coefficients and factoring the known matrix is separate. One can fix the prime in advance, or enumerate up to $`O(p^2)`$ pairs for the four-copy coefficient search after normalizing a nonzero coordinate to one by permutation and scaling. For a variable prime this is not asserted to be preprocessing time polynomial in $`\log p`$. No state-dependent compilation data or data-loading oracle is supplied.

## 4. Relation to earlier sampling

The character-projector identity is the Fourier sampling mechanism of Hinsche, Eisert and Carrasco, [PRX Quantum 7, 020337 (2026)](https://doi.org/10.1103/6frk-891j), Eqs. 51–57 in the preprint. Their $`p`$ identical copies (four for qubits) cancel phases through equal tensor factors. Weighted factors here reduce the direct packet to at most four for every prime. The three-copy qutrit and four-copy qubit measurements are inherited special cases.

Allcock et al.'s [skewed Bell difference sampling](https://arxiv.org/html/2510.06848v3) provides an alternative route by differencing repeated affine-coset samples and can attain low coherent width and low total copy cost for full learning. Here the task is one direct, fresh packet with no state-dependent earlier sample. We identify the exact minimum total number of copies per direct output attempt and a matching confidence law below that onset; we do not lower-bound retained memory or the overall sample complexity of unrestricted sequential learning.

[Return to the scientific account](README.md).
