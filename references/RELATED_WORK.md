# Related work and attribution

The present task concerns **one fresh packet and one unsigned, nonzero stabilizer label**. It is not full state identification, a lower bound on peak coherent memory in adaptive experiments, or a test of arbitrary inputs.

## Character and Bell sampling

- [Hinsche, Eisert, and Carrasco (2026)](https://doi.org/10.1103/6frk-891j), *Abelian State Hidden Subgroup Problem: Learning Stabilizer Groups and Beyond*, PRX Quantum 7, 020337 ([preprint §III.2](https://arxiv.org/html/2505.15770v2)). Equations (51)–(57) give a commuting Weyl tensor-power representation and character projector using p copies for odd prime p and four copies for qubits. Their Fourier sampling framework and those special-case receivers are inherited. The weighted version here cancels both the cocycle and unknown stabilizer character using shorter packets for odd p greater than 3. For p = 3 and p = 2 the upper receiver is already supplied by the unweighted construction; the sharp subcritical converse is the new comparison.
- [Allcock, Doriguello, Ivanyos, and Santha (2026), arXiv:2510.06848v3](https://arxiv.org/html/2510.06848v3), §1.1 and §3, develop skewed Bell difference sampling for every integer local dimension. Their general procedure consumes sixteen copies for four independent uniform stabilizer labels on an exact stabilizer, using at most eight coherent inputs at once. Prime-specific variants can use fewer simultaneous registers. Difference samples use outcomes from more than one sampling block. This is a strong group-learning tool, and an amortized copy count per output is not the same resource as total copies in one fresh output packet. No superiority in general learning complexity is claimed.

In contrast, the present receiver obtains a centered uniform direction directly from a three- or four-copy packet. The threshold follows from an all-POVM converse, not just from failure to find weights. The direct sampler counts the identity as inconclusive; the subcritical theorem specifies the exact best always-output success and posterior confidence bound for each announced nonzero result.

## Copy symmetries and other learning tasks

[Gross, Nezami, and Walter (2021)](https://doi.org/10.1007/s00220-021-04118-7) develop Clifford tensor-power dualities and stabilizer property tests. [Bittel, Eisert, Leone, Mele, and Oliviero (2026)](https://doi.org/10.22331/q-2026-07-22-2171) treat the Clifford commutant and isotropic sums. These structural ideas are close to the arithmetic used here, but binary testing of stabilizerness and describing a commutant do not directly give the one-label membership optimum. Our proof uses computational-basis moment fibers and conditional stabilizer averages.

[Montanaro (2017)](https://arxiv.org/abs/1707.04012) learns qubit stabilizer states using Bell sampling. [Arunachalam and Schatzki (2026)](https://arxiv.org/abs/2607.02444) study testing and learning with limited persistent coherent memory. Such sequential experiments can exploit earlier classical data. The fresh-packet converse here supplies no lower bound for that broader model.

Hayashi and Lu's [partial stabilizer learning](https://arxiv.org/abs/2609.13923) concerns fixed commuting constraints and complementary signed reports, whereas their [exact identification crossover](https://arxiv.org/abs/2610.00266) treats identification of the entire stabilizer state. Neither task is the same as producing one unspecified unsigned nonzero label from a constant packet.

The [educational anchor](../learning/WATROUS_BRIDGE.md) is John Watrous, *The Theory of Quantum Information* (2018). It teaches general quantum measurements, Weyl operators and symmetric tensor spaces, not the new packet thresholds.

## Integer prime-power extension and the sister learning task

The [primitive-output extension](../science/primitive-extraction.md) works over the integer ring of dimension equal to a power of two, with free maximal isotropic modules. It differs from the prime nonzero-label theorem; finite-field results do not transfer automatically. The [span obstruction](../science/primitive-converse.md) for four fresh copies at dimension eight and five or more sites is an all-POVM converse. At one and two sites the positive four-copy witnesses need not be scalar-character measurements; a direct five-copy centered character sampler succeeds with probability tending to one for increasing site count at any integer power-of-two dimension at least eight.

[Allcock et al., arXiv:2510.06848v3](https://arxiv.org/html/2510.06848v3), Result 4 and Corollary 54, give full arbitrary-dimension learning with linear-in-site-count samples and at most eight simultaneous copies. This is not the present fresh-packet primitive-output task.

The related [Qudit Stabilizer Learning Cost](https://github.com/GoGoKo699/Qudit-Stabilizer-Learning-Cost) project uses a restricted scalar-character coherent-block architecture for full learning with classical baseline subtraction. Its five-copy restriction for dimensions divisible by eight by itself neither implies the all-POVM single-output converse nor supplies the same fresh-packet upper bound. The new upper enforces zero sum and square sum divisible by twice the dimension to cancel unknown eigenphases and center the direct output. The companion [learning-side explanation](https://github.com/GoGoKo699/Qudit-Stabilizer-Learning-Cost/blob/main/science/primitive_extraction.md) keeps the models separate. Neither result is an unrestricted lower bound on complete learning with older classical observations.

## Claimed contribution

- The finite-prime arithmetic onset for unambiguous one-packet nonzero extraction.
- A sharp exact subcritical optimum over unrestricted measurements, including a postselection confidence limit.
- An explicit constant-width direct Clifford receiver, with the inherited cases and character measurement mechanism credited above.
- Small-system four-copy witnesses over powers of two and an exact five-copy onset at dimension eight for five or more sites under the free-module primitive-output promise.

The comparison is targeted to the closest inspected results and is not a comprehensive priority certification.
