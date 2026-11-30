from fractions import Fraction
from hashlib import sha256
from math import isqrt, lcm
from pathlib import Path
from runpy import run_path
import sys

old, first48 = sys.argv[1:]
for path, digest in [
    (old, "17cc0683829590fd8f9afe92e7ec4e6ba2f9ed12a6315cdd18be67e2da082e06"),
    (first48, "ad67432f1dee4ed1bbe1188cfd202386528b22a8ee8adc5fe6e9f21f4c0fbbfd"),
]:
    assert sha256(Path(path).read_bytes()).hexdigest() == digest

run_path(old, run_name="__main__")
v = run_path(first48)
R, M, pell = (v[k] for k in ("R", "M", "powring"))
assert 2*R > 10**116

P = (3, 7, 11, 19, 23, 31, 4259)
expected = [
    [[1,0],[1,0]], [[1,0],[2,0]], [[3,0],[2,1]],
    [[6,1],[2,1]], [[4,0],[8,0]], [[9,2],[6,0]],
    [[1057,0],[1072,0]],
]
residues = []
for p, want in zip(P, expected):
    q = p*p
    assert pell(M, q) == (1, 0)
    Z = pell(2*R, q)[1]
    B = (100*Z*Z+18) % p
    if p == 4259:
        assert B == 380
        assert (2*(500*Z**4+180*Z*Z)+73) % q == p*4017
    else:
        assert Z == 0 and B == 18 % p
    assert (B*B+176) % p

    sq = {t*t % p for t in range(1, p)}
    counts = [[0,0], [0,0]]
    for x in range(1, p):
        f = (11*x*x+B*x-4) % p
        if f in sq or f == 0:
            counts[x not in sq][f == 0] += 1
    assert counts == want

    x = 17*457**2
    f = (11*x*x+B*x-4) % p
    assert f in sq
    residues.append(f)

assert residues == [1,4,1,4,4,25,1125]
assert all(457 % d for d in range(2, isqrt(457)+1))
assert 457 % 4 == 1 and lcm(*(p-1 for p in P)) == 2107710
assert 34*457**2 == 7100866
assert 33**2-17*8**2 == 1
assert Fraction(16,10)*10**19*5*Fraction(2,10**22)*53 == Fraction(106,125)
print("PASS: seven coupled counts, e73, h=17 control and cutoff margin")
