from fractions import Fraction
from itertools import product
from math import prod

G, N = 6, 4

def split_gate(a, b, c, e, p):
    m4 = (G*a - e)**2 + (G*b + c)**2
    next4 = (G*a + e)**2 + (G*b - c)**2
    return m4 * next4 % p == 0

def shared_fiber(b):
    return {
        c for c in range(125)
        if b % 5 and (N + b*c) % 25 == 0
        and split_gate(25, b, c, (N + b*c)//25, 5)
    }

assert shared_fiber(1) == {21, 96, 121}
assert {c for c in range(125) if c % 25 == 21} - shared_fiber(1) == {46, 71}

def local_fiber(b, q, alpha):
    if q == 125:
        return shared_fiber(b)
    result = set()
    for c in range(q):
        e = (N + b*c) * pow(25, -1, q) % q
        if q == 13:
            live = split_gate(25, b, c, e, 13)
        else:
            live = (G*G*(625 + b*b) + c*c + e*e - 48 - 4*alpha) % q == 0
            if q == 32:
                live = live and (c - G*b) % 2 == (e - 25*G) % 2 == 0
        if live:
            result.add(c)
    return result

for alpha in (73, 181):
    counts = []
    for q in (32, 27, 125, 13):
        fibers = [local_fiber(b, q, alpha) for b in range(q)]
        counts.append(sum(len(fibers[b]) * len(fibers[(b + 36) % q])
                          for b in range(q)))
    assert counts == [256, 72, 675, 168]
    print(alpha, counts, prod(counts))

for p in (5, 13, 17, 29):
    roots = [i for i in range(p) if (i*i + 1) % p == 0]
    for a in range(1, p):
        inv_a = pow(a, -1, p)
        for b in range(p):
            literal = {c for c in range(p)
                       if split_gate(a, b, c, (N + b*c)*inv_a % p, p)}
            graphs = {(sign*i*a*G - N*pow(b - i*a, -1, p)) % p
                      for sign, i in product((-1, 1), roots)
                      if (b - i*a) % p}
            assert literal == graphs
        merged = {(j - i)*a % p for i, j in product(roots, repeat=2)}
        assert merged == {r for r in range(p) if r*(r*r + 4*a*a) % p == 0}

def graph(p, a, b, i):
    return (i*a*G - N*pow(b - i*a, -1, p)) % p

residues = [4*(graph(13, 5, b + 2, 8) - graph(13, 5, b, 5)) % 13
            for b in range(13) if (b - 25) % 13]
assert residues == [9]*12  # A genuine merged-pole branch.

J = 6
def triangle(r):
    return max(Fraction(0), 1 - Fraction(abs(r), 2*J))

def reweight(r):
    return 1 / triangle(r) if abs(r) <= J else Fraction(0)

assert all(triangle(r)*reweight(r) == (abs(r) <= J)
           for r in range(-15, 16))
assert sum(abs(reweight(r + 1) - reweight(r)) for r in range(-15, 16)) == 6
print("PASS: shared 5^3, native split collisions, and sharp-lag mask")
