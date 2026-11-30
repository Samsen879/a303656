from pathlib import Path
from hashlib import sha256
assert sha256(Path("verify.py").read_bytes()).hexdigest()=="ad67432f1dee4ed1bbe1188cfd202386528b22a8ee8adc5fe6e9f21f4c0fbbfd"
from collections import Counter
from itertools import product
from runpy import run_path

v = run_path("verify.py")
R, M, pell = (v[k] for k in ("R", "M", "powring"))
ps = (7, 19, 31)
for p, step in zip(ps, (29, 229, 745)):
    assert pell(M, p*p) == (1, 0) and pell(2*R, p*p)[1] == 0
    assert pow(25, 9, p*p) == step

p = 4259
assert pell(M, p*p) == (1, 0)
z = pell(2*R, p*p)[1]
assert (2*(500*z**4+180*z*z)+73) % (p*p) == p*4017

def rhs(h, m, n, p):
    x = h*pow(25, m, p)*pow(37**2, n, p) % p
    return (11*x*x+(380 if p == 4259 else 18)*x-4) % p

sq = {p: {k*k % p for k in range(p)} for p in (*ps, 4259)}
phases = list(product(range(9), range(3)))
assert len({tuple(pow(25,m,p)*pow(37**2,n,p)%p for p in ps)
            for m,n in phases}) == 27
counts = Counter()
for hs in product(*(range(1, p) for p in ps)):
    rows = [tuple(rhs(h,m,n,p) in sq[p] for h,p in zip(hs,ps))
            for m,n in phases]
    assert all(any(row[i] and row[j] for row in rows)
               for i,j in [(0,1), (0,2), (1,2)])
    counts[any(all(row) for row in rows)] += 1
assert counts == {True: 3078, False: 162}

for h,m,n,expected in [
    (53,0,2,[4,5,29,1354]), (53,2,0,[4,8,9,3206]),
    (53,0,4,[6,5,9,3668]), (5,1,1,[2,5,20,3210]),
]:
    assert [rhs(h,m,n,p) for p in (*ps,4259)] == expected
assert not any(all(rhs(53,m,n,p) in sq[p] for p in ps)
               for m,n in phases)
