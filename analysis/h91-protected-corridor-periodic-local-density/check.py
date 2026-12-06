from hashlib import sha256
from itertools import combinations
from math import gcd, lcm, prod
from pathlib import Path
from runpy import run_path
import sys

old, trace = sys.argv[1:]
for path, digest in [
    (old, "17cc0683829590fd8f9afe92e7ec4e6ba2f9ed12a6315cdd18be67e2da082e06"),
    (trace, "ad67432f1dee4ed1bbe1188cfd202386528b22a8ee8adc5fe6e9f21f4c0fbbfd"),
]:
    assert sha256(Path(path).read_bytes()).hexdigest() == digest
v = run_path(old, run_name="__main__")
w = run_path(trace)
R, M, pell = (v[k] for k in ("R", "M", "power"))
assert (R, M) == (w["R"], w["M"])
P = sorted({3,7,11,19,23,31} | {row[2] for row in v["ROWS"]})
assert len(P) == 30

def rhs(a, z, q):
    x = 17*pow(457, 2*a, q) % q
    return (11*x*x+(100*z*z+18)*x-4) % q

orders, signs, Z = {}, {}, {}
for p in P:
    q = p*p
    assert pell(M, q) == (1,0)
    Z[p] = z = pell(2*R, q)[1]
    if p == 4259:
        assert (2*(500*z**4+180*z*z)+73) % q == p*4017
    g, u = 457**2 % p, 1
    row = []
    while True:
        x = 17*u % p
        f = (11*x*x+(100*z*z+18)*x-4) % p
        row.append(0 if f == 0 else
                   1 if pow(f,(p-1)//2,p) == 1 else -1)
        u = u*g % p
        if u == 1:
            break
    signs[p], orders[p] = row, len(row)

L = lcm(*orders.values())
G = lcm(*(gcd(a,b) for a,b in combinations(orders.values(),2)))
assert (L,G) == (1593506301264414461837034206336377125,2650725)
assert signs[11][2] == 0 and pow(457,10,121) == 1
assert rhs(2,Z[11],121) == 99
signs[11][2] = -1
assert signs[463][1] == -1

for p in P:
    if 0 in signs[p]:
        assert L % p and pow(457,2*L,p*p) != 1
        assert ((100*Z[p]**2+18)**2+176) % p

d = {p:gcd(orders[p],G) for p in P}
counts = {}
for p in P:
    u, n = [0]*d[p], [0]*d[p]
    for a, status in enumerate(signs[p]):
        u[a%d[p]] += status == 1
        n[a%d[p]] += status >= 0
    counts[p] = u,n

core = sorted((p for p in P if d[p] > 1),
              key=lambda p:sum(n > 0 for n in counts[p][1])/d[p])
solo = [p for p in P if d[p] == 1]
cu, cn = (prod(counts[p][i][0] for p in solo) for i in (0,1))
sep, total_u, total_n = [], 0, 0
digest = sha256()
for b in range(G):
    u = n = 1
    for p in core:
        j = b%d[p]
        n *= counts[p][1][j]
        if not n:
            break
        u *= counts[p][0][j]
    if n:
        u, n = cu*u, cn*n
        sep.append(b)
        total_u += u
        total_n += n
        digest.update(f"{b},{u},{n}\n".encode())

assert (len(sep),total_u,total_n) == (
    762,19462206170743116844641177600,20105793858728392314724224000)
assert digest.hexdigest() == (
    "78fd30333a0b4f740d7d5b0d04d6e1da1a727b18c38f936cd9b93dda432ae8be")

def status(a, p):
    return signs[p][a % orders[p]]

first = {}
for block in range(1+711277146//G):
    for b in sep:
        a = block*G+b
        if a:
            s = min(status(a,p) for p in P)
            if s >= 0:
                first.setdefault(s,a)
    if len(first) == 2:
        break
assert first == {1:19118646,0:711277146}

a = first[0]
assert [p for p in P if status(a,p) == 0] == [479]
p = 479
assert rhs(a,Z[p],p*p) == 10538
q = p**3
z = pell(2*R,q)[1]
lifted = a+152347*L
assert rhs(lifted,z,q) == p*p
assert all(status(lifted,s) == 1 for s in P if s != p)
print("PASS: 30 protected primes, e73, exact CRT counts and zero lift")
from fractions import Fraction
from itertools import combinations
from math import gcd, isqrt, lcm, prod

L = lcm(*orders.values())
G = lcm(*(gcd(u,v) for u,v in combinations(orders.values(),2)))
assert (L,G) == (1593506301264414461837034206336377125,2650725)

def ok(p,a):
    return signs[p][a % orders[p]] >= 0

assert not ok(7,2)
assert not any(all(ok(p,a) for p in (31,151,331,431,463))
               for a in range(1,165,3))

z = pell(2*R,4259**2)[1]
assert pell(M,4259**2) == (1,0)
assert (2*(500*z**4+180*z*z)+73) % 4259**2 == 4259*4017
assert 104425 == 25*4177 and 209307 == 3*7*9967

def mul(a,b,p):
    x,y = a
    z,w = b
    return (x*z+250*y*w)%p, (x*w+y*z)%p

new = []
for p,t,d,want in [
    (4177,2089,2,[1049,1055]),
    (9967,89,3,[55,41,61]),
    (208393,3593,3,[1804,1799,1763]),
]:
    assert all(p % j for j in range(2,isqrt(p)+1))
    assert pow(457,2*d,p) == 1 and pow(457,2,p) != 1
    step = pell(2*M,p)
    start = state = pell(2*R,p)
    count = [0]*d
    for k in range(t):
        y,z = state
        for a in range(d):
            x = 17*pow(457,2*a,p) % p
            f = (11*x*x+(100*z*z+18)*x-4) % p
            assert f
            good = pow(f,(p-1)//2,p) == 1
            if k == a == 0:
                assert good
            count[a] += good
        state = mul(state,step,p)
        assert (state == start) == (k == t-1)
    assert count == want
    new.append(count)

# Local integer weights for unit and genuinely liftable zero phases.
cache, den = {}, 1
for p in P:
    d = gcd(orders[p],G)
    zero = 0 in signs[p]
    w = 2*(p+1) if zero else 1
    if zero:
        assert L % p and pow(457,2*L,p*p) != 1
        z = pell(2*R,p)[1]
        assert ((100*z*z+18)**2+176) % p
    den *= w
    row = [0]*d
    for a,s in enumerate(signs[p]):
        row[a%d] += w if s == 1 else int(s == 0)
    cache[p] = row

core = sorted((p for p in P if len(cache[p]) > 1),
              key=lambda p: sum(x != 0 for x in cache[p])/len(cache[p]))
solo = prod(cache[p][0] for p in P if len(cache[p]) == 1)
weighted = 0
for a in range(0,G,3):
    acc = 1
    for p in core:
        row = cache[p]
        acc *= row[a % len(row)]
        if not acc:
            break
    weighted += solo*acc

rho = Fraction(weighted,L*den)
assert rho == Fraction(2908380545141242252436957,
                       238121379488325754507766320062630)
periods = (2089,89,3593)
assert all(gcd(u,v)==1 for u,v in combinations(periods,2))
rho *= Fraction(sum(new[0])*new[1][0]*new[2][0],2*prod(periods))
assert rho == Fraction(30357513260873758721370820696408,
                       15906845163008550228559145021856468640239)
assert 19118646 % 6 == 0
assert all(signs[p][19118646 % orders[p]] == 1 for p in P)
print(rho)
