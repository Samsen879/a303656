from collections import defaultdict
from decimal import Decimal, localcontext
from fractions import Fraction as F
from hashlib import sha256
from math import gcd, isqrt, prod
from runpy import run_path

v = run_path("base_plane_verify.py")
R, M, pell = (v[x] for x in ("R", "M", "pell"))

def digest(obj):
    return sha256(repr(obj).encode()).hexdigest()

def W(z):
    return 100*z**4 + 36*z*z + 5

def prime_powers(n):
    out = {}
    for d in range(2, isqrt(n)+1):
        if n % d == 0:
            q = 1
            while n % d == 0:
                n //= d
                q *= d
            out[d] = q
        if n == 1:
            break
    if n > 1:
        out[n] = n
    return out

def orbit(p):
    base = (u,z) = pell(2*R,p)
    g,h = pell(2*M,p)
    roots = []
    for k in range(p+1):
        if W(z) % p == 0:
            roots.append(k)
        u,z = (u*g+250*z*h)%p, (u*h+z*g)%p
        if (u,z) == base:
            return k+1, roots
    raise AssertionError(p)

def join(x,m,y,n):
    d = gcd(m,n)
    if (y-x) % d:
        return None
    q = n//d
    j = ((y-x)//d)*pow(m//d,-1,q)%q if q > 1 else 0
    return x+m*j, m*q

active, powers = {}, {}
panel = [p for p in range(3,65001,4)
         if all(p%d for d in range(2,isqrt(p)+1))]
for p in panel:
    T,S = orbit(p)
    if not S:
        continue
    q = p*p
    g,h = pell(2*M*T,q)
    assert (g%p,h%p) == (1,0) and (g,h) != (1,0)
    lifts = []
    for k in S:
        u,z = pell(2*(R+M*k),q)
        assert W(z)%p == 0
        D = (400*z**3+72*z)*(((g-1)*z+u*h)//p)%p
        a = (k-T*(W(z)%q//p)*pow(D,-1,p))%(T*p)
        assert W(pell(2*(R+M*a),q)[1])%q == 0
        lifts.append(a%p)
    active[p] = T,S,lifts
    for l,d in prime_powers(T).items():
        powers[l] = max(powers.get(l,1),d)

assert (len(panel),len(active),sum(len(S) for _,S,_ in active.values()),
        len(powers)) == (3257,103,221,102)
assert digest(sorted(active.items())) == (
    "24f8fbebc48ace5bfd5039f3df403ef8ddb58f1c1a8ad6ce81b346d8da756f3a")
assert sorted((p,powers[p]) for p in active if p in powers) == [
    (839,839),(25799,25799)]

scopes, factors = {}, {}
for p,(T,S,H) in active.items():
    assert gcd(T,p) == 1
    shared = p in powers
    scopes[p] = set(prime_powers(T)) | ({p} if shared else set())
    beta = F(p,p+1)
    row = [(0,1,F(1))] + [(s,T,-F(1) if shared else -beta) for s in S]
    if shared:
        row += [(*join(s,T,h,p),beta) for s,h in zip(S,H)]
    factors[p] = row

left, ledger = set(powers), []
tries = rejects = 0
while left:
    C = {min(left)}
    while True:
        merged = C | set().union(*(S for S in scopes.values() if S&C))
        if merged == C:
            break
        C = merged
    left -= C
    P = sorted(p for p in active if scopes[p]&C)
    terms, peak = {(0,1):F(1)}, 1
    for p in P:
        nxt = defaultdict(F)
        for (a,m),c in terms.items():
            for b,n,d in factors[p]:
                tries += 1
                r = join(a,m,b,n)
                if r is None:
                    rejects += 1
                else:
                    nxt[r] += c*d
        terms = {r:c for r,c in nxt.items() if c}
        peak = max(peak,len(terms))
    value = sum(c/m for (_,m),c in terms.items())
    assert 0 < value <= 1
    ledger.append((sorted(C),P,str(value),len(terms),peak))

assert (len(ledger),tries,rejects,max(r[4] for r in ledger)) == (92,423,50,19)
assert digest(ledger) == (
    "d39bd76fadb0601c1f4878d1b3135ff60dc9cab5b4496f2ae8f6cf79c8c27435")
density = prod(F(r[2]) for r in ledger)
assert sha256(str(density).encode()).hexdigest() == (
    "6eeef50ff9767ee43d0ac9e911db802ef0e0e5654505314015ccd7198b25274f")
print(density)
with localcontext() as ctx:
    ctx.prec = 32
    print(Decimal(density.numerator)/Decimal(density.denominator))
