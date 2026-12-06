from hashlib import sha256
from math import gcd, isqrt, lcm, prod
from pathlib import Path
from runpy import run_path

path = Path("verify_nine.py")
assert sha256(path.read_bytes()).hexdigest() == (
    "17cc0683829590fd8f9afe92e7ec4e6ba2f9ed12a6315cdd18be67e2da082e06"
)
v = run_path(str(path))
R, M, pell = (v[k] for k in ("R", "M", "power"))

b, a0 = 457, 100376691
P = sorted({3,7,11,19,23,31} | {row[2] for row in v["ROWS"]})
orders = []
for p in P:
    g = b*b % p
    u, order = g, 1
    while u != 1:
        u = u*g % p
        order += 1
    orders.append(order)
    assert pell(M,p*p) == (1,0)
    z = pell(2*R,p*p)[1]
    x = 17*pow(b,2*a0,p) % p
    f = (11*x*x+(100*z*z+18)*x-4) % p
    assert pow(f,(p-1)//2,p) == 1
    if p == 4259:
        assert (2*(500*z**4+180*z*z)+73) % (p*p) == p*4017

L = lcm(*orders)
assert len(P) == 30 and L == 1593506301264414461837034206336377125
assert gcd(a0,2*L) == 3 and a0//3 == 33458897

K = 15783986038211813
for n,sg,factors,z0,f0 in [
    ((b-1)//8,1,[(3,1),(19,1)],0,4),
    ((b+1)//2,1,[(229,1)],0,46),
    (b*b+b+1,1,[(3,1),(7,1),(9967,1)],10836,17614),
    (b*b-b+1,1,[(208393,1)],71171,78916),
    ((b*b+1)//2,-1,[(5,2),(4177,1)],59408,81294),
    (b**4-b*b+1,-1,[(13,1),(3355207381,1)],28536461447,40398808485),
]:
    assert n == prod(p**e for p,e in factors)
    assert pow(b,6,n) == sg % n
    assert pell(2*M*K,n) == (1,0)
    z = pell(2*R,n)[1]
    x = 17*sg
    f = (11*x*x+(100*z*z+18)*x-4) % n
    assert (z,f) == (z0,f0)
    for p,e in factors:
        assert all(p%d for d in range(2,isqrt(p)+1))
        assert pow(f,(p-1)//2,p) == 1

assert pell(2*R,4)[1] % 2 == 0 and pell(2*M,4) == (1,0)
print("PASS: protected rows, e73, and all six short cyclotomic factors")
