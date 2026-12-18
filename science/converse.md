# Converse and exact subcritical measurement optimum

The input and two performance notions are defined in [the model](model.md). This proof compares the two ensembles compatible and incompatible with one proposed nonzero Weyl label. Positive semidefinite order gives an outcome-by-outcome converse, and a separate overlap-moment argument certifies saturation by a POVM.

## 1. Conditional ensembles and the Clifford stabilizer of one label

Give the promised pure stabilizer states the uniform prior. Fix $`v\in V\setminus\{0\}`$. Its membership probability is

```math
\pi=\Pr(v\in L_s)=\frac{D-1}{D^2-1}=\frac{1}{D+1}.
```

Indeed every Lagrangian has $`D-1`$ nonzero labels, and the symplectic group acts transitively on all $`D^2-1`$ nonzero labels. The prior does not bias compatible eigenvalues. Let

```math
\begin{aligned}
\sigma_+(v)&=\mathbb E[\rho_s^{(k)}\mid v\in L_s],\\
\sigma_-(v)&=\mathbb E[\rho_s^{(k)}\mid v\notin L_s],\\
\sigma&=\pi\sigma_+(v)+(1-\pi)\sigma_-(v).
\end{aligned}
```

The unconditional moment $`\sigma`$ is independent of $`v`$.

Use a Clifford to put $`v`$ into the form of the first site's $`Z`$. A stabilizer containing this label has first site in a computational basis state and therefore factors as $`|z\rangle\otimes|t\rangle`$, with $`|t\rangle`$ a pure stabilizer on $`n-1`$ sites. Conversely every such product contains the label. Under the positive prior, $`z\in\mathbb F_p`$ and the remaining stabilizer $`t`$ are independent and uniform. The empty remaining register for $`n=1`$ is interpreted as a one-dimensional space.

The group of Clifford transformations whose symplectic action fixes $`v`$ acts transitively on the pure stabilizers whose Lagrangian omits $`v`$. To prove this, let $`L`$ be such a Lagrangian. Because $`L=L^\perp`$, some $`u\in L`$ has $`[v,u]=1`$. Choose a basis of $`L\cap v^\perp`$ and complete it to a symplectic basis in the nondegenerate complement of the plane spanned by $`v,u`$. This exhibits a symplectic basis of $`V`$ containing $`v`$ and a basis for $`L`$. Repeating for another such $`L'`$ gives a symplectic isomorphism taking $`L`$ to $`L'`$ and fixing $`v`$. It lifts to a prime-dimensional Clifford. Weyl translations, whose symplectic action is the identity, change the compatible eigenvalues on a fixed Lagrangian transitively because the symplectic pairing realizes every character on it.

Consequently the finite average over the Clifford subgroup (modulo global phases) sends the $`k`$-copy moment of any distribution of negative stabilizers to $`\sigma_-(v)`$. It leaves $`\sigma_+(v)`$ invariant. Averaging by unitary conjugation preserves positive semidefinite order. It therefore suffices to dominate the first-site positive ensemble by a convenient first-site negative ensemble, with the same independent uniform distribution of stabilizers on the other sites.

## 2. Single-site moment domination in odd prime dimension

On the first site define

```math
|q_{a,b}\rangle=p^{-1/2}\sum_{x\in\mathbb F_p}
\omega^{ax^2+bx}|x\rangle,
\qquad a,b\in\mathbb F_p.
```

These quadratic-phase states are pure stabilizers and are not computational-basis eigenstates. To see that they are stabilizers, conjugate the Fourier-basis states by the quadratic diagonal unitary, which is a Clifford by its action on the shift and clock operators. All their amplitudes have magnitude $`p^{-1/2}`$, so their Lagrangian does not contain the $`Z`$ label.

Average their $`k`$-copy density matrices over $`a,b`$. Orthogonality of finite-field characters yields

```math
T_k=p^{-2}\sum_{a,b} (|q_{a,b}\rangle\langle q_{a,b}|)^{\otimes k}
=p^{-k}\sum_{s,t\in\mathbb F_p}|F_{s,t}\rangle\langle F_{s,t}|,
```

where the mutually orthogonal, unnormalized fiber vectors are

```math
|F_{s,t}\rangle=
\sum_{\substack{\mathbf x\in\mathbb F_p^k:\\
\sum_i x_i=s,\ \sum_i x_i^2=t}}
|x_1,\ldots,x_k\rangle.
```

A diagonal string $`(z,\ldots,z)`$ is a singleton fiber exactly when the sole vector $`\mathbf y`$ satisfying

```math
\sum_i y_i=0,\qquad \sum_i y_i^2=0
```

is zero. This follows by substituting $`x_i=z+y_i`$ into the two moments. It holds for $`k=1,2`$ over all odd prime fields: for $`k=2`$ the first equation gives $`y_2=-y_1`$, then $`2y_1^2=0`$.

For $`k=3`$, eliminating the third coordinate reduces the second equation to

```math
2(y_1^2+y_1y_2+y_2^2)=0.
```

If $`y_2=0`$, the only solution is zero. Otherwise the ratio $`r=y_1/y_2`$ solves $`r^2+r+1=0`$. Such a root exists precisely when $`p=3`$ or $`p\equiv1\pmod3`$: in characteristic three it is $`r=1`$; otherwise it is a nontrivial cube root of unity. Thus every subcritical $`k\lt k_*(p)`$ places each diagonal string in a distinct singleton fiber. (If two diagonal strings shared a fiber, it would not be a singleton.) Removing the corresponding terms of the sum defining $`T_k`$ leaves a positive semidefinite operator. For the positive computational ensemble

```math
C_k=p^{-1}\sum_z |z\rangle\langle z|^{\otimes k},
```

this proves the sharp domination

```math
T_k\succeq p^{1-k}C_k.
```

This argument uses the full density matrices of the copied states, not only their computational-basis outcome probabilities.

## 3. The qubit moment

For $`p=2`$, use the four stabilizers

```math
|q_r\rangle=\frac{|0\rangle+i^r|1\rangle}{\sqrt2},
\qquad r=0,1,2,3 .
```

These are the $`X`$ and $`Y`$ eigenstates, all negative for the first-site $`Z`$ label. The $`k`$-copy moment averaged over $`r`$ has nonzero matrix elements between binary strings only if their Hamming weights coincide modulo four. For $`k=1,2,3`$ the weights range from zero to $`k`$, so equality modulo four is ordinary equality. With $`|F_h\rangle`$ the unnormalized sum of all strings of weight $`h`$ we have

```math
T_k=2^{-k}\sum_{h=0}^k|F_h\rangle\langle F_h|.
```

The extremal weight fibers are the singletons $`|0\rangle^{\otimes k}`$ and $`|1\rangle^{\otimes k}`$. Therefore $`T_k\succeq2^{1-k}C_k`$, where $`C_k`$ is the uniform computational ensemble, exactly as needed for $`k\lt4`$.

## 4. From moment domination to an all-POVM bound

Tensor the first-site inequality with the uniform $`k`$-copy moment on the other sites, permuting registers into copy order if necessary. The two ensembles are supported on the negative and positive classes respectively, and the positive class is already uniform. The subgroup twirl of Section 1 gives

```math
\boxed{\sigma_-(v)\succeq p^{1-k}\sigma_+(v)}
\qquad (1\le k\lt k_*(p)).
```

For a POVM effect $`E\succeq0`$ whose outcome makes the receiver report $`v\ne0`$, let $`a=\mathrm{Tr}(E\sigma_+(v))`$ and $`b=\mathrm{Tr}(E\sigma_-(v))`$. Then $`b\ge p^{1-k}a`$. For an outcome of positive probability, Bayes' rule gives

```math
\Pr(v\in L_s\mid E)=
\frac{\pi a}{\pi a+(1-\pi)b}
\le \frac{1}{1+D p^{1-k}}
=\frac{1}{1+p^{n+1-k}}.
```

This proof permits an arbitrary collective effect, state-independent ancillas, any classical record within the packet and postselection. It also bounds mean confidence conditioned on any event composed of nonzero reports, by averaging the bound on its individual outcomes. Since the full prior gives every state positive probability, positive-probability unambiguous reports in the subcritical regime would violate the strict bound below one. The same bound upper-bounds unconditional always-output Bayes success and hence worst-case success.

There is a simple experiment attaining the conditional confidence exactly. Choose a uniformly random nonzero $`v`$, measure its Weyl eigenvalue separately on the $`k`$ copies, and announce $`v`$ only if all readings agree. If $`v\in L_s`$ the outcomes are certain to coincide. Otherwise the eigenvalue is uniform on its $`p`$ possible values and independent across the copies. Uniformity follows because every nontrivial power of the Weyl has a label outside $`L_s`$ and expectation zero. The negative acceptance probability is therefore $`p^{1-k}`$. This experiment does not always report a label; the next section constructs an attaining always-output POVM.

## 5. Exact saturation without postselection

Set $`\alpha=p^{1-k}`$ and $`K_v=\sigma_-(v)-\alpha\sigma_+(v)\succeq0`$. We will prove that $`K_v`$ vanishes on the range of $`\sigma_+(v)`$.

### 5.1 Intersection moment

Fix a pure stabilizer $`s_0`$ with Lagrangian $`L_0`$ containing $`v`$. For a second Lagrangian $`L'`$, set $`r=\dim(L_0\cap L')`$. The overlap of $`s_0`$ with a pure stabilizer $`s'`$ of $`L'`$ is zero unless their eigenvalue assignments agree on the intersection. If they agree, the squared overlap is $`p^{r-n}`$.

To check this statement, expand each rank-one stabilizer projector as $`D^{-1}`$ times the sum of the Weyl operators in its subspace with the conjugate eigenvalue coefficients. Weyl orthogonality reduces the trace of their product to $`D^{-1}`$ times the sum over $`L_0\cap L'`$ of the ratios of these coefficients. These ratios are a character of the intersection, even in the qubit convention. The character sum gives the stated value when trivial and zero otherwise. Exactly a fraction $`p^{-r}`$ of the compatible eigenvalue assignments on $`L'`$ agree on the intersection, so

```math
\mathbb E_{s'\mid L'}|\langle s_0|s'\rangle|^{2k}
=p^{-kn}p^{(k-1)r}.
```

### 5.2 Quotient geometry

The symplectic quotient $`Q=v^\perp/\langle v\rangle`$ has dimension $`2n-2`$ and a nondegenerate alternating form. Let $`M_0=L_0/\langle v\rangle`$.

When $`v\in L'`$, $`M=L'/\langle v\rangle`$ is a uniform Lagrangian of $`Q`$, and the intersection dimension is

```math
r=1+\dim(M_0\cap M).
```

The quotient map gives a bijection between the positive Lagrangians and Lagrangians in $`Q`$.

When $`v\notin L'`$, its intersection with $`v^\perp`$ has dimension $`n-1`$. It projects injectively onto a Lagrangian $`M`$ of $`Q`$. The distribution of $`M`$ is again uniform: the subgroup of the symplectic group fixing $`v`$ induces all symplectic transformations of $`Q`$, which act transitively on its Lagrangians. The map is equivariant and the negative input distribution is invariant under this subgroup. The dimension in this case is

```math
r=\dim(M_0\cap M).
```

Indeed membership of a negative-space vector in $`L_0`$ is equivalent to its quotient label being in $`M_0`$, since $`L_0`$ is the full preimage of $`M_0`$ in $`v^\perp`$.

Substituting these two dimension laws into the intersection moment above gives

```math
\langle s_0|^{\otimes k}\sigma_-(v)|s_0\rangle^{\otimes k}
=\alpha\langle s_0|^{\otimes k}\sigma_+(v)|s_0\rangle^{\otimes k}.
```

For positive semidefinite $`K_v`$, zero expectation in a vector implies that the vector is annihilated by $`K_v`$. The $`k`$-copy vectors of all positive stabilizers span the range of $`\sigma_+(v)`$. Hence $`K_v`$ annihilates that entire range, as promised.

### 5.3 Attaining POVM

Let $`S_v=\mathrm{ran}(\sigma_+(v))`$ and write $`\sigma=\pi\sigma_+(v)+(1-\pi)\sigma_-(v)`$. The preceding argument shows that $`\sigma`$ has no off-diagonal blocks between $`S_v`$ and its orthogonal complement, and on $`S_v`$ satisfies

```math
\sigma|_{S_v}
=(\pi+(1-\pi)\alpha)\sigma_+(v)|_{S_v}.
```

Define $`\sigma^{-1/2}`$ as the inverse square root on the support of $`\sigma`$ and zero on its kernel. The effects

```math
E_v=\frac{1}{D^2-1}
\sigma^{-1/2}\sigma_+(v)\sigma^{-1/2},
\qquad v\ne0,
```

are positive and supported on $`S_v`$. They sum to the projector onto the support of $`\sigma`$, since

```math
\sum_{v\ne0}\sigma_+(v)=(D^2-1)\sigma.
```

For the latter identity, sum over the $`D-1`$ valid nonzero labels of each promised state using the uniform conditional probability $`\pi=(D+1)^{-1}`$. Complete the POVM on the kernel by any allocation of the orthogonal projector among the nonzero labels; this changes no promised state's outcome distribution.

For each effect, $`\mathrm{Tr}(E_v K_v)=0`$ because the range of $`E_v`$ is contained in $`S_v`$. Thus the posterior confidence exactly equals the upper bound of Section 4 on every positive-probability outcome, despite making a nonzero report on every trial. The Bayes optimum is precisely the stated expression. Covariance or Clifford randomization (as in [the model](model.md)) ensures the same probability for each promised state, establishing the minimax optimum as well.

This attaining measurement is an explicit finite-dimensional construction in terms of the ensemble moments. No claim of its efficient classical synthesis or native circuit implementation is made. The efficient native procedure at and above onset is a different measurement.

## 6. Consequences and limitations

Together with the [uniform character sampler](construction.md), the confidence bound and strictness below one prove the exact packet onset. They do not establish the optimal always-output or unambiguous success probability above onset. The distinction between a correct nonzero report, an identity label and an inconclusive result is necessary; the impossibility of deterministic certainty at finite $`k`$ follows from the complementary-state argument in [the model](model.md).

The converse only uses the fresh packet promise. A protocol with side information correlated with the unknown state need not have the same prior, conditional ensembles or confidence law. The field and Clifford symmetry arguments are exact for prime local dimensions. They should not be transferred to a composite ring by substitution without reestablishing the geometric and moment hypotheses.

