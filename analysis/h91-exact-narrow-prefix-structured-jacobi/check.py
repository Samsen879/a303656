from fractions import Fraction as Q
from hashlib import sha256
from itertools import combinations
from math import ceil, factorial, floor, gcd, lcm
from pathlib import Path
from runpy import run_path
import sys

old, trace = sys.argv[1:]
for p, digest in [
    (old, "17cc0683829590fd8f9afe92e7ec4e6ba2f9ed12a6315cdd18be67e2da082e06"),
    (trace, "ad67432f1dee4ed1bbe1188cfd202386528b22a8ee8adc5fe6e9f21f4c0fbbfd"),
]:
    assert sha256(Path(p).read_bytes()).hexdigest() == digest
v = run_path(old, run_name="__main__")
w = run_path(trace)
R,M,pell = (v[x] for x in ("R","M","power"))
assert (R,M) == (w["R"],w["M"])
P = sorted({3,7,11,19,23,31} | {row[2] for row in v["ROWS"]})
assert len(P) == 30
assert sum(Q(37,2)**j / factorial(j) for j in range(64)) > 2*39480499

def rhs(z, a, q):
    x = 17*pow(457,2*a,q) % q
    return (11*x*x+(100*z*z+18)*x-4) % q

rows = {}
for p in P:
    assert pell(M,p*p) == (1,0)
    z = pell(2*R,p*p)[1]
    if p == 4259:
        assert (2*(500*z**4+180*z*z)+73) % (p*p) == p*4017
    g,u,row = 457**2 % p,1,[]
    while True:
        f = rhs(z,len(row),p)
        row.append(0 if f == 0 else
                   1 if pow(f,(p-1)//2,p) == 1 else -1)
        u = u*g % p
        if u == 1:
            break
    rows[p] = row
assert rows[11][2] == 0 and pow(457,10,121) == 1
assert rhs(pell(2*R,121)[1],2,121) == 99
rows[11][2] = -1

G = lcm(*(gcd(len(a),len(b)) for a,b in combinations(rows.values(),2)))
assert G == 2650725
shared = []
for row in rows.values():
    d = gcd(G,len(row))
    m = {j%d for j,t in enumerate(row) if t >= 0}
    assert m
    if d > 1:
        shared.append((d,m))
shared.sort(key=lambda q: len(q[1])/q[0])
sep = [b for b in range(G) if all(b%d in m for d,m in shared)]
assert len(sep) == 762

def log_bounds(x):
    t = (x-1)/(x+1)
    n = 155
    f = 2*sum(t**(2*j+1)/Q(2*j+1) for j in range(n))
    return f, f+2*t**(2*n+1)/((2*n+1)*(1-t*t))

u,v = log_bounds(Q(2))
s,t = log_bounds(Q(457,256))
lo,hi = 8*u+s,8*v+t
W = 2*10**7

def jacobi(a,n):
    a %= n
    sign = 1
    while a:
        while not a%2:
            a //= 2
            if n%8 in (3,5):
                sign = -sign
        if a%4 == n%4 == 3:
            sign = -sign
        a,n = n%a,a
    return sign if n == 1 else 0

N = (104425,209307,208393)
assert N == ((457**2+1)//2,457**2+457+1,457**2-457+1)
want = {12:1,14:1,20:1,33:2,36:1,40:1}
remaining = []
tested = 0
for k in range(41):
    ell = 2*(R+M*k)
    a0,a1 = ceil((ell-W)/hi),floor((ell+W)/lo)
    assert (a0,a1) == (ceil((ell-W)/lo),floor((ell+W)/hi))
    hits = 0
    for j in range(a0//G,a1//G+1):
        for b in sep:
            a = j*G+b
            if not a0 <= a <= a1:
                continue
            tested += 1
            signs = [rows[p][a%len(rows[p])] for p in P]
            if min(signs) < 0:
                continue
            hits += 1
            if 0 in signs:
                assert k == 14
                assert [p for p,s in zip(P,signs) if s == 0] == [467]
                q = 467**2
                assert rhs(pell(ell,q)[1],a,q) == 467*304
                continue
            symbols = []
            if a % 2:
                z = pell(ell,N[0])[1]
                symbols.append(jacobi(2869-1700*z*z,N[0]))
            if not a % 3:
                for q in N[1:]:
                    z = pell(ell,q)[1]
                    symbols.append(jacobi(3481+1700*z*z,q))
            if -1 not in symbols:
                remaining.append((k,a))
    assert hits == want.get(k,0)

assert tested == 76965
assert remaining == [(40, int(
    "144049176345512854333982424611219654669311940541759027848109182001543"
    "32721789448111147688246557610572608254555226122676"))]
print("PASS: k=0..39 excluded, one unresolved candidate at k=40")
