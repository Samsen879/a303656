from hashlib import sha256
from math import gcd, lcm, prod
from pathlib import Path
from runpy import run_path
from sympy import Symbol, cyclotomic_poly, factorint, isprime, primerange, resultant

root = Path(__file__).resolve().parent
for name, digest in [
    ("verify_nine.py", "17cc0683829590fd8f9afe92e7ec4e6ba2f9ed12a6315cdd18be67e2da082e06"),
    ("verify_frozen.py", "ad67432f1dee4ed1bbe1188cfd202386528b22a8ee8adc5fe6e9f21f4c0fbbfd"),
]:
    path = root / name
    assert sha256(path.read_bytes()).hexdigest() == digest
    src = run_path(str(path))

pell, R, M, K, T = (src[k] for k in ("powring", "R", "M", "K", "T"))
E, S = 2*(R+M*K), 2*M*T
assert gcd(E,S) == 600836544
B = S//gcd(E,S)

def W(z):
    return 100*z**4+36*z*z+5

def order(p):
    n = p - (1 if pow(10,(p-1)//2,p) == 1 else -1)
    assert pell(n,p) == (1,0)
    for q in map(int, factorint(n)):
        while n%q == 0 and pell(n//q,p) == (1,0):
            n //= q
    return n

def project(n):
    n0 = n
    while gcd(n0,B) > 1:
        n0 //= gcd(n0,B)
    nb = n//n0
    e = (E%nb)*n0*pow(n0,-1,nb)%n if nb > 1 else 0
    return e,nb//gcd(E,nb)

def phase(n,e):
    g = gcd(S,n)
    assert (e-E)%g == 0
    return ((e-E)//g)*pow(S//g,-1,n//g)%(n//g)

x = Symbol("x")
F = x**8+356*x**6+49286*x**4+356*x**2+1
roots = {
    1: [], 3: [113,433], 5: [5,5,96455561],
    9: [2341,51133009229],
    11: [23,1950323,6434808697139549],
    13: [181,2887,14221,291115267,6575828141],
    15: [179,719,2671,2971,5818081],
}
assert [d for d in range(1,17)
        if all(B%int(p) == 0 for p in factorint(d))] == list(roots)
for d, primes in roots.items():
    assert abs(resultant(F,cyclotomic_poly(d,x),x)) == (
        50000 if d == 1 else prod(primes)**2)
    assert all(isprime(p) for p in primes)
    for p in primes:
        if p%4 == 3 and p not in (3,11):
            assert project(order(p))[1] != d

rows = []
L = 1
for p in map(int, primerange(3,65001)):
    if p%4 != 3 or p == 11 or pow(-11,(p-1)//2,p) != 1:
        continue
    n = order(p)
    e,d = project(n)
    rows.append((p,n,e,d,W(pell(e,p)[1])%p))
    L = lcm(L,n)

t = phase(L,project(L)[0])
assert (len(rows),sum(r[3] == 1 for r in rows)) == (1636,757)
assert (L.bit_length(),t.bit_length()) == (6260,5589)
assert all(v and W(pell(E+S*t,p)[1])%p == v for p,n,e,d,v in rows)
blob = "".join(",".join(map(str,r))+"\n" for r in rows)
assert sha256(blob.encode()).hexdigest() == (
    "b02a49cc6e393a0d1d0ac39a8faa11e0d5ea3f55429b49f840fbb5e7ec848867")

assert W(pell(E+205*S,1439**2)[1])%(1439**2) == 276*1439
assert phase(719,0) == 331 and project(824) == (272,103)
assert pell(E,11)[1] == 0 and pell(S,11) == (1,0)
for i,p,c in src["rows"]:
    z = pell(E+S*t,p*p)[1]
    assert ((10*i-4)*z*z+i*i+i-1)%(p*p) == p*c
z = pell(E+S*t,4259**2)[1]
assert (2*(500*z**4+180*z*z)+73)%4259**2 == 4259*4017
print("Small residual orders excluded; common frozen phase verified.")
