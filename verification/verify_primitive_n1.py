"""Exact d=8 one-site free lines, signed states, and fourth-copy witnesses."""
from itertools import product

d = 8
h = d // 2
pairs = [(v, w) for v, w in product(range(d), repeat=2) if v % 2 or w % 2]
def line(v, w):
    return tuple(sorted(((a*v) % d, (a*w) % d) for a in range(d)))

lines = {}
for v, w in pairs:
    lines.setdefault(line(v, w), (v, w))
assert len(pairs) == 48 and len(lines) == 12
target = line(0, 1)
seen, count, wrong = set(), 0, 0

for L, (v, w) in lines.items():
    visited = set()
    local = 0
    for x in range(d):
        if x in visited:
            continue
        support = []
        y = x
        while y not in support:
            support.append(y)
            y = (y + v) % d
        visited.update(support)
        ell = len(support)
        # lambda = tau^(v*w + 2*j), tau^8=-1.  Orbit recurrence
        # is exact in exponents, with every nonzero amplitude equal in modulus.
        for j in range(d):
            lam = (v*w + 2*j) % (2*d)
            phase = lambda a: (-a*lam + 2*a*w*x + a*(a-1)*v*w) % (2*d)
            if phase(ell):
                continue
            exp = [-1]*d
            for a, y in enumerate(support):
                exp[y] = phase(a)
            # Each support orbit begins with phase zero. Repetitions
            # would witness the same pure state, not simply another phase label.
            assert tuple(exp) not in seen
            seen.add(tuple(exp))
            local += 1
            count += 1
            if L != target:
                wrong += 1
                for z in range(h):
                    if exp[z] == -1:
                        assert exp[z+h] == -1
                    else:
                        assert exp[z+h] >= 0
                        assert (4*(exp[z] - exp[z+h])) % (2*d) == 0
    assert local == d

assert count == 96 and wrong == 88
print('primitive labels:',len(pairs),'free lines:',len(lines),'signed states:',count)
print('all',wrong,'wrong-line fourth-copy states have equal paired amplitudes exactly')
