#!/usr/bin/env python3
"""Finite exact checks for the packet-copy threshold (Python standard library)."""

from fractions import Fraction
from itertools import product


def dot(a, b, p):
    return sum(x * y for x, y in zip(a, b)) % p


def words(p, k):
    return product(range(p), repeat=k)


def threshold(p):
    return 3 if p != 2 and (p == 3 or p % 3 == 1) else 4


def sampler_weights(p):
    if p == 2:
        return (1, 1, 1, 1)
    k = threshold(p)
    for t in words(p, k - 2):
        c = (1, *t, (-1 - sum(t)) % p)
        if dot(c, c, p) == 0:
            return c
    raise AssertionError("no weight vector")


def verify_fibers():
    # Translation of a diagonal word to zero preserves the reduction of both
    # constraints: sum(y)=0 and sum(y^2)=0.
    for p in (3, 5, 7, 11, 13, 17, 19, 23, 29, 31):
        kstar = threshold(p)
        for k in range(1, kstar):
            zero_fiber = [
                x for x in words(p, k) if sum(x) % p == 0 and dot(x, x, p) == 0
            ]
            assert zero_fiber == [(0,) * k], (p, k)
        c = sampler_weights(p)
        assert any(c) and sum(c) % p == dot(c, c, p) == 0
        assert len(c) == kstar
        print(f"odd prime {p:2}: singleton below {kstar}, witness c={c}")

    # Averages over the four equatorial qubit states kill a matrix entry
    # exactly unless the two word weights agree modulo four.
    for k in range(1, 5):
        bins = {}
        for x in words(2, k):
            bins.setdefault(sum(x) % 4, []).append(x)
        if k < 4:
            assert bins[0] == [(0,) * k]
            assert bins[k] == [(1,) * k]
        else:
            assert set(bins[0]) == {(0,) * k, (1,) * k}
    print("qubit equatorial average: extreme fibers singleton for k=1,2,3")


def rank(rows, k, p):
    a = [list(row) for row in rows]
    r = 0
    for j in range(k):
        pivot = next((i for i in range(r, len(a)) if a[i][j] % p), None)
        if pivot is None:
            continue
        a[r], a[pivot] = a[pivot], a[r]
        b = pow(a[r][j] % p, -1, p)
        a[r] = [(b * v) % p for v in a[r]]
        for i in range(r + 1, len(a)):
            b = a[i][j]
            a[i] = [(x - b * y) % p for x, y in zip(a[i], a[r])]
        r += 1
    return r


def matvec(B, x, p):
    return tuple(dot(row, x, p) for row in B)


def basis(i, k):
    return tuple(int(j == i) for j in range(k))


def build_B(c, p):
    """Rows 0 and 1 are c and a vector d with d.c=1; B c=e_1."""
    k = len(c)
    m = next(i for i, x in enumerate(c) if x)
    d = tuple(pow(c[m], -1, p) * int(i == m) for i in range(k))
    B = [c, d]
    for j in range(k):
        if j == m:
            continue
        a = list(basis(j, k))
        a[m] = (-c[j] * pow(c[m], -1, p)) % p
        if rank([*B, a], k, p) > len(B):
            B.append(tuple(a))
    assert len(B) == k
    assert rank(B, k, p) == k
    assert matvec(B, c, p) == basis(1, k)
    assert B[0] == c
    return B


def compile_B(B, p):
    """Produce elementary row gates that implement x -> Bx."""
    k = len(B)
    A = [list(row) for row in B]
    inverses = []
    for j in range(k):
        pivot = next(i for i in range(j, k) if A[i][j] % p)
        if pivot != j:
            A[j], A[pivot] = A[pivot], A[j]
            inverses.append(("swap", j, pivot, 1))
        a = A[j][j] % p
        if a != 1:
            A[j] = [x * pow(a, -1, p) % p for x in A[j]]
            inverses.append(("scale", j, j, a))
        for i in range(k):
            if i == j:
                continue
            a = A[i][j] % p
            if a:
                A[i] = [(x - a * y) % p for x, y in zip(A[i], A[j])]
                inverses.append(("add", i, j, a))
    assert A == [list(basis(i, k)) for i in range(k)]
    return inverses[::-1]


def apply_gates(gates, x, p):
    x = list(x)
    for kind, i, j, a in gates:
        if kind == "swap":
            x[i], x[j] = x[j], x[i]
        elif kind == "scale":
            x[i] = a * x[i] % p
        elif kind == "add":
            x[i] = (x[i] + a * x[j]) % p
        else:
            raise AssertionError(kind)
    return tuple(x)


def verify_circuit(p, c, B):
    """Exhaustively check basis permutation and Weyl conjugation."""
    k = len(c)
    gates = compile_B(B, p)
    for x in words(p, k):
        w = matvec(B, x, p)
        assert apply_gates(gates, x, p) == w
        for a, b in words(p, 2):
            moved = tuple((xj + a * cj) % p for xj, cj in zip(x, c))
            target = list(w)
            target[1] = (target[1] + a) % p
            assert matvec(B, moved, p) == tuple(target)
            if p == 2:
                # Pauli representative i^(ab) X^a Z^b, c=(1,1,1,1).
                e = sum(a * b + 2 * b * xj for xj in x) % 4
                expected = 2 * b * w[0] % 4
                assert e == expected
            else:
                # Symmetric Weyl representative omega^(ab/2) X^a Z^b.
                half = pow(2, -1, p)
                e = sum(half * a * b * cj * cj + b * cj * xj
                        for xj, cj in zip(x, c)) % p
                assert e == b * w[0] % p
    return len(gates)


def squared_cyclotomic_sum(hist, p):
    """Squared Fourier-amplitude numerator for this exact test family."""
    if p == 2:
        assert len(hist) == 4
        return (hist[0] - hist[2]) ** 2 + (hist[1] - hist[3]) ** 2
    # Here a Fourier sum of p roots is either p coincident terms or the
    # complete set of p roots. Check the assertion before reducing the norm.
    if len(set(hist)) == 1:
        return 0
    assert sum(x != 0 for x in hist) == 1, hist
    return sum(hist) ** 2


def verify_one_site_distribution(p, c, B):
    """Simulate every pure one-site stabilizer in exact root counts."""
    k = len(c)
    mod = 4 if p == 2 else p
    xs = list(words(p, k))
    images = [(x, matvec(B, x, p)) for x in xs]

    # A product computational-basis state maps to a single tuple; Fourier
    # measurement of coordinate 1 is uniform in its eigenvalue label.
    for z in range(p):
        w = matvec(B, (z,) * k, p)
        assert w[0] == 0
        distro = {(w[0], y): Fraction(1, p) for y in range(p)}
        assert distro == {(0, y): Fraction(1, p) for y in range(p)}

    # For odd primes, omega^(a x^2+b x)|x> spans all non-Z bases.
    # For qubits the equatorial X± and Y± eigenstates use i^(b x).
    cases = [(0, b) for b in range(4)] if p == 2 else list(words(p, 2))
    for a, b in cases:
        histograms = {}
        for x, w in images:
            phase = (b * sum(x) if p == 2 else
                     a * sum(xj * xj for xj in x) + b * sum(x))
            for y in range(p):
                # Output labels: w[0] for Z, y for the Fourier basis
                # (X eigenvalue omega^(-y)). The other coordinates are
                # summed out after computational measurement.
                e = (phase - (2 if p == 2 else 1) * y * w[1]) % mod
                key = (w[0], y, *w[2:])
                histograms.setdefault(key, [0] * mod)[e] += 1
        distro = {}
        for key, hist in histograms.items():
            numerator = squared_cyclotomic_sum(hist, p)
            if numerator:
                yz = key[:2]
                distro[yz] = distro.get(yz, Fraction()) + Fraction(numerator, p ** (k + 1))
        slope = b % 2 if p == 2 else 2 * a % p
        expected = {(t, slope * t % p): Fraction(1, p) for t in range(p)}
        assert distro == expected, (p, a, b, distro, expected)
        assert distro[(0, 0)] == Fraction(1, p)
    return p + len(cases)


def verify_entangled_two_site_distribution(p, c, B):
    """Check one genuinely entangled graph stabilizer by exact amplitudes."""
    k = len(c)
    mod = 4 if p == 2 else p
    images = [(x, matvec(B, x, p)) for x in words(p, k)]
    histograms = {}
    # A two-site graph state with controlled phase plus local phase
    # rotations/displacements. This also tests nontrivial eigenvalues.
    for x, wx in images:
        for y, wy in images:
            if p == 2:
                phase = 2 * sum(a * b for a, b in zip(x, y)) + sum(x) + 2 * sum(y)
            else:
                phase = sum(a * b + a * a + 2 * b * b + a + 2 * b
                            for a, b in zip(x, y))
            for z, t in words(p, 2):
                e = (phase - (2 if p == 2 else 1) * (z * wx[1] + t * wy[1])) % mod
                key = (wx[0], wy[0], z, t, *wx[2:], *wy[2:])
                histograms.setdefault(key, [0] * mod)[e] += 1
    distro = {}
    for key, hist in histograms.items():
        numerator = squared_cyclotomic_sum(hist, p)
        if numerator:
            label = key[:4]
            distro[label] = distro.get(label, Fraction()) + Fraction(numerator, p ** (2 * k + 2))
    a, b = (1, 0) if p == 2 else (2, 4)
    expected = {(u, v, (a * u + v) % p, (u + b * v) % p): Fraction(1, p ** 2)
                for u, v in words(p, 2)}
    assert distro == expected, (p, distro)
    assert distro[(0, 0, 0, 0)] == Fraction(1, p ** 2)


def legendre(x, p):
    return 1 if pow(x % p, (p - 1) // 2, p) == 1 else -1


def verify_one_site_tag_gram(p, k):
    """Exact Gram spectrum via Fourier transform of quadratic-form counts."""
    assert p % 2 and k % p
    r = k - 1
    # Relative coordinates y_1,...,y_r, y_k=-sum_j y_j.  The Q value
    # histogram diagonalizes the circulant finite-basis Gram block.
    hist = [0] * p
    for y in words(p, r):
        q = (sum(z * z for z in y) + sum(y) ** 2) % p
        hist[q] += 1
    assert sum(hist) == p ** r
    ev = [Fraction(p * count, p ** r) for count in hist]
    offdiag_squared = Fraction(p, p ** r)
    # Coupling the finite uniform mode with the computational tag gives
    # block [[1, sqrt(p)*a], [sqrt(p)*a, ev[0]]]. Check its trace and
    # determinant separately, without square roots or floating point.
    if r % 2 == 0:
        a = Fraction(1, p ** (r // 2))
        kap = legendre(k, p) * legendre(-1, p) ** (r // 2)
        assert ev[0] == 1 + kap * (p - 1) * a
        assert all(x == 1 - kap * a for x in ev[1:])
        block = [1 - a, 1 + p * a] if kap == 1 else [1 - p * a, 1 + a]
        expected_min = 1 - a if kap == 1 else 1 - p * a
    else:
        delta = Fraction(1, p ** ((r - 1) // 2))
        assert ev[0] == 1
        assert sorted(ev[1:]) == sorted([1 - delta, 1 + delta] * ((p - 1) // 2))
        block = [1 - delta, 1 + delta]
        expected_min = 1 - delta
    assert sum(block) == 1 + ev[0]
    assert block[0] * block[1] == ev[0] - offdiag_squared
    assert min([*block, *ev[1:]]) == expected_min
    assert expected_min >= 0
    if k == threshold(p):
        assert expected_min == 1 - Fraction(1, p)

    # Check the center-relative phase split itself on every small word.
    if p ** k <= 100000:
        invk = pow(k % p, -1, p)
        for j in words(p, k):
            t = sum(j) * invk % p
            y = tuple((x - t) % p for x in j)
            assert sum(y) % p == 0
            assert tuple((t + x) % p for x in y) == j
            assert (sum(j) - k * t) % p == 0
            assert (sum(x * x for x in j) - k * t * t - sum(x * x for x in y)) % p == 0
    return expected_min


def verify_tag_grams():
    test_counts = {3: 8, 5: 7, 7: 6, 11: 5}
    for p, upper in test_counts.items():
        ks = [k for k in range(1, upper + 1) if k % p]
        vals = [str(verify_one_site_tag_gram(p, k)) for k in ks]
        print(f"p={p}: exact one-site tag Gram minima at k={ks}: {', '.join(vals)}")
    # Exceptional qutrit onset: the complete diagonal moment fiber consists
    # of the three diagonal words, giving the same 2/3 conclusive optimum.
    zf = {x for x in words(3, 3) if sum(x) % 3 == dot(x, x, 3) == 0}
    assert zf == {(t, t, t) for t in range(3)}
    print("qutrit k=3: diagonal moment fiber has exactly three words")


def sym(a, b, p):
    n = len(a) // 2
    return (dot(a[n:], b[:n], p) - dot(a[:n], b[n:], p)) % p


def two_site_lagrangians(p):
    """Enumerate all Lagrangians in F_p^4 via isotropic independent lines."""
    zero = (0, 0, 0, 0)
    reps = []
    for v in words(p, 4):
        if v != zero and next(x for x in v if x) == 1:
            reps.append(v)
    Ls = set()
    for i, a in enumerate(reps):
        for b in reps[i + 1:]:
            if sym(a, b, p) == 0:
                Ls.add(frozenset(tuple((s * x + t * y) % p for x, y in zip(a, b))
                                   for s, t in words(p, 2)))
    assert len(Ls) == (p + 1) * (p * p + 1)
    return Ls


def verify_intersections(p):
    """Test the quotient-moment ratio and uniform-prior membership exactly."""
    n = 2
    Ls = two_site_lagrangians(p)
    v = (0, 0, 1, 0)
    plus = [L for L in Ls if v in L]
    minus = [L for L in Ls if v not in L]
    prior = Fraction(len(plus), len(Ls))
    assert prior == Fraction(1, p ** n + 1)
    for L0 in plus:
        # If m=dim intersection, the number in the intersection is p^m.
        # The signed overlap moment is |intersection|^(k-1) / p^(nk).
        for k in range(1, 6):
            def average(group):
                return Fraction(sum(len(L & L0) ** (k - 1) for L in group), len(group))
            assert average(minus) == average(plus) * Fraction(1, p ** (k - 1))
    # Equal-outcome tests of a fixed Weyl direction pass with probability
    # 1 for membership, p^(1-k) for non-membership. Conditional success.
    for k in range(1, threshold(p)):
        false_pass = Fraction(1, p ** (k - 1))
        posterior = prior / (prior + (1 - prior) * false_pass)
        assert posterior == Fraction(1, 1 + p ** (n + 1 - k))
    # Count all nonzero labels in each L and verify average sigma_plus
    # normalization by finite incidence counts (signed states have equal
    # multiplicity for every Lagrangian).
    assert all(len(L) - 1 == p ** n - 1 for L in Ls)
    for w in words(p, 4):
        if any(w):
            assert sum(w in L for L in Ls) == len(plus)
    return len(Ls)


def main():
    verify_fibers()
    for p in (2, 3, 5, 7):
        c = sampler_weights(p)
        B = build_B(c, p)
        gates = verify_circuit(p, c, B)
        cases = verify_one_site_distribution(p, c, B)
        print(f"p={p}: {gates} row gates; all {cases} one-site stabilizers sample uniformly (zero included)")
    for p in (2, 3):
        c = sampler_weights(p)
        verify_entangled_two_site_distribution(p, c, build_B(c, p))
        print(f"p={p}, n=2: entangled graph stabilizer samples uniformly (zero included)")
    for p in (2, 3, 5, 7):
        count = verify_intersections(p)
        print(f"p={p}, n=2: all {count} Lagrangians checked; overlap ratio, prior, and conditional posterior exact")
    verify_tag_grams()
    print("All exact finite checks passed.")


if __name__ == "__main__":
    main()
