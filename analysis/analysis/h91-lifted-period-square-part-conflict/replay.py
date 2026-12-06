from hashlib import sha256
from math import gcd, isqrt, prod
from pathlib import Path
from runpy import run_path
from sys import argv

path = Path(argv[1])
assert sha256(path.read_bytes()).hexdigest() == (
    "5a1e64ef53410a871eaf9620fff63d2d1a570e44048910364d309854cf57fa70")
ns = run_path(str(path))
pell,mul,W,E,S = (ns[k] for k in ("pell","mul","W","E","S"))

p,q = 65267,20493839
D,F = 32633,10246919
assert F == 157*p and gcd(D,F) == 1
assert all(all(a%d for d in range(2,isqrt(a)+1))
           for a in (p,q,D,157))

def square_roots(a,p):
    assert p%4 == 3
    a %= p
    z = pow(a,(p+1)//4,p)
    return {z,-z%p} if z*z%p == a else set()

def orbit_roots(p,d,factors):
    assert d == prod(factors) and pell(2*S*d,p) == (1,0)
    assert all(pell(2*S*(d//r),p) != (1,0) for r in factors)
    x,z = pell(2*E,p)
    start_inv = x,-z%p
    step = pell(2*S,p)

    width = isqrt(d)+1
    baby, state = {}, (1,0)
    for j in range(width):
        baby[state] = j
        state = mul(state,step,p)
    jump = state[0],-state[1]%p

    out = set()
    for r in square_roots(-11,p):
        x = (-89+20*r)%p
        for z in square_roots((x*x-1)*pow(250,-1,p),p):
            state = mul((x,z),start_inv,p)
            for i in range(width):
                if state in baby:
                    out.add((i*width+baby[state])%d)
                    break
                state = mul(state,jump,p)
    assert all(W(pell(E+S*t,p)[1])%p == 0 for t in out)
    return sorted(out)

rp = orbit_roots(p,D,(D,))
rq = orbit_roots(q,F,(157,p))
assert rp == [8118,24010] and rq == [2925984,4478217]

def read(t,p,e):
    return W(pell(E+S*t,p**e)[1])%p**e

def lifts(p,d,base):
    out = []
    for e in (1,2,3):
        assert pell(S*d*p**(e-1),p**e) == (1,0)
    for r in base:
        a,b = read(r,p,2),read(r+d,p,2)
        assert a%p == b%p == 0
        slope = (b-a)//p%p
        j = -(a//p)*pow(slope,-1,p)%p
        t = r+d*j
        top = read(t,p,3)
        assert top and top%p**2 == 0
        out.append((r,slope,t,top//p**2))
    return out

P,Q = lifts(p,D,rp),lifts(q,F,rq)
assert P == [(8118,37887,1485919140,48059),
             (24010,27380,846165067,38608)]
assert Q == [(2925984,1365385,146563283902348,13841146),
             (4478217,19128454,47066490977344,7402311)]
a = {t%p for _,_,t,_ in P}
b = {t%p for t in rq}
assert a == {43679,50618} and b == {40061,54236}
assert a.isdisjoint(b)

witnesses = []
for r in rp:
    for s in rq:
        t = r+D*((s-r)*pow(D,-1,F)%F)
        v,z = read(t,p,2),read(t,q,2)
        assert v%p == z%q == 0 and v
        witnesses.append((t,v//p,z//q))
assert witnesses == [
    (316468772380,36335,15029761),
    (144875419039,33766,8212133),
    (29975164059,33766,20252603),
    (192769518445,36335,20480411),
]
assert D*F == 334387707727 and p*q == 1337571390013
print("disjoint projections",sorted(a),sorted(b))
print("excluded classes modulo",D*F,[t for t,_,_ in witnesses])
print("forbidden divisor of m",p*q)
