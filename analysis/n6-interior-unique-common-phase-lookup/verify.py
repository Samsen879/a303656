import json, sys
from collections import Counter, defaultdict
from fractions import Fraction
from hashlib import sha256
from itertools import product
from math import gcd, isqrt, prod
from pathlib import Path

sys.path.insert(0,"independent")
from rebuild import A,B,C,S,PRIMES,INERT,EXPONENTS,reconstructed
from plus_joint_certificate import square_roots
from plus_stock import stock
from plus_catalog_dual import run
from phase_quotient import psi,MOD,PERIOD

N,V = 22610,isqrt(2*B*B+25)
P,Q = PRIMES[-2:]
assert A%32==16 and S%128==25 and (A//C)%3 and (S//C)%3
assert all(all(p%d for d in range(2,isqrt(p)+1)) for p in PRIMES+INERT)
assert 4*(2*V-2*S)<17*A
assert PERIOD==1292 and all(pow(3,646,p)==p-1 for p in (P,Q))

data = {}
def capture(path,text):
    assert path.name=="plus-catalog-dual.json"
    assert sha256(text.encode()).hexdigest()==(
        "dcd12a7340518aba1ea33ddf031553cd541e6d129e36de57e5587c36cbda6947")
    data.update(json.loads(text))
    return len(text)

saved = Path.write_text
Path.write_text = capture
try:
    run()
finally:
    Path.write_text = saved
words = data["catalog"]
assert len(words)==8749
assert all(int(data["modulus"])%m==0
           for m in (128,*(p*p for p in PRIMES),*INERT))

def valuation(n,p):
    v = 0
    while n%p==0:
        n//=p
        v+=1
    return v,n

info = {p:valuation(A,p) for p in PRIMES+INERT}
assert all(info[p][0]==1 and S%p==p-1 and p%4==1 for p in (P,Q))

badrow = {}
for j,p in enumerate(PRIMES,1):
    bad = set()
    for i,e in enumerate(EXPONENTS,1):
        mark = (i&j).bit_count()%2
        r = pow(3,e,p*p)
        assert (r%p==1)==bool(mark)
        if mark:
            z = 1+p*((r-1)//p*pow(2,-1,p)%p)
            assert z*z%(p*p)==r
            bad.update((2*z%(p*p),-2*z%(p*p)))
    assert len(bad)==8
    badrow[p] = bad
inert = {p:{2*z%p for e in EXPONENTS for z in square_roots(pow(3,e,p),p)}
         for p in INERT}

def ok(p,t):
    return t%p in (2,p-2) and t%(p*p) not in badrow[p]

def trace(p,d,k,u):
    v,w = info[p]
    m = p**d
    return (pow(p,2*k,m)*pow(u,2,m)
            +pow(p,2*(v-k),m)*pow(w,2,m)*pow(u,-2,m))%m

trials = Counter()
def row_state(p,T):
    v,_ = info[p]
    if v>=2 and ok(p,T):
        return 1,1
    a0 = A%p
    for sig in (2,-2):
        c = (sig-T)%p
        squares = (c,) if v else {
            (c+z)*pow(2,-1,p)%p for z in square_roots(c*c-4*a0*a0,p)}
        for z in sorted(squares):
            if not z:
                continue
            for a in square_roots(z,p):
                critical = not v and (z*z-a0*a0)%p==0
                for t in range(1 if critical else 5):
                    u = a+p*t
                    trials[p]+=1
                    if ok(p,T+trace(p,2,0,u)):
                        return 0,u
                assert critical
    return None

def inert_state(p,T):
    v,_ = info[p]
    if v>=2 and T%p not in inert[p]:
        return 1,1
    bound = 4*len(inert[p])+1
    for u in range(1,min(p,bound+1)):
        if (T+trace(p,1,0,u))%p not in inert[p]:
            return 0,u
    assert p-1<bound
    return None

cache = {}
shelves = list(words)
counts = []
for p in PRIMES+INERT:
    d = 2 if p in PRIMES else 1
    m = p**d
    values = sorted({r["T_mod"]%m for r in words})
    test = row_state if d==2 else inert_state
    cache[p] = {T:test(p,T) for T in values}
    if p in (29,53) or (d==1 and p<100):
        image = {trace(p,d,0,u) for u in range(1,m) if u%p}
        if info[p][0]>=2:
            image.add(0)
        image = sorted(image)
        checks = 0
        for T in values:
            found = False
            for L in image:
                checks+=1
                good = ok(p,T+L) if d==2 else (T+L)%p not in inert[p]
                if good:
                    found = True
                    break
            assert found==(cache[p][T] is not None)
        print("NAIVE",p,len(values),len(image),checks,"lift probes",trials[p])
    shelves = [r for r in shelves if cache[p][r["T_mod"]%m] is not None]
    counts.append(len(shelves))
assert counts==[6806,5247,2239,1645]+[999]*9
assert {r["T_mod"]%128 for r in shelves}=={114}
assert (2*V-2*A)%128==66
assert sha256(b"".join(sorted(bytes(r["exponents"]) for r in shelves))).hexdigest()==(
    "034307c4b89e3e48552d8bb30d677e723a4bda8fb5aa11be8968fdee7747ba4c")
print("SIEVE",counts,flush=True)

pm = stock()
ii = [square_roots(-1,p)[0] for p in (P,Q)]
tables = {(s,t):defaultdict(int) for s,t in product((1,-1),repeat=2)}
roots_by_word = []
for j,r in enumerate(shelves):
    roots = []
    for p,i0 in zip((P,Q),ii):
        d = prod(pow(z,e,p) for (z,_),e in zip(pm,r["exponents"]))%p
        inv = pow(d,-1,p)
        vals = {i0*(d+sgn*inv)*u%p
                for u,sgn in product((1,-1),repeat=2)}-{0}
        assert vals and all((u*u+r["T_mod"])%p in (2,p-2) for u in vals)
        roots.append(vals)
    roots_by_word.append(roots)
    for (s,t),table in tables.items():
        for u,v in product(*roots):
            table[psi(pow(u,s,P),pow(v,t,Q))] |= 1<<j
assert all(len(t)==7992 and all(m.bit_count()==1 for m in t.values())
           for t in tables.values())
print("QUOTIENT",MOD,PERIOD,{k:len(tab) for k,tab in tables.items()},flush=True)

rec,(a0,b0,_,_) = next(reconstructed())
k0 = rec["phase"]
a0//=3**k0
b0//=3**(N-k0)
def seed(p):
    assert bool(a0%p)!=bool(b0%p)
    return (1,a0%p) if a0%p else (-1,b0*pow(3,N,p)%p)

s,x = seed(P)
t,y = seed(Q)
pred = tables[s,t].get(psi(pow(x,s,P),pow(y,t,Q)),0)
direct = 0
for k in range(PERIOD):
    u,v = x*pow(3,s*k,P)%P,y*pow(3,t*k,Q)%Q
    for j,(rs,ts) in enumerate(roots_by_word):
        if u in rs and v in ts:
            direct |= 1<<j
assert pred==direct==0
print("BODY",rec["tag"],(s,t),pred.bit_count(),PERIOD*len(roots_by_word))

ev = shelves[0]["exponents"]
d = prod(z**e for (z,_),e in zip(pm,ev))
word,radix = 0,1
for (_,cap),e in zip(pm,ev):
    word += radix*e
    radix *= cap+1
assert word==464788992
e,rest = divmod(S,d)
assert rest==0
T = d*d+e*e
assert 2*V-2*A-T>=80

def crt(a,m,b,n):
    assert gcd(m,n)==1
    return a+m*((b-a)*pow(m,-1,n)%n),m*n

x,m = crt(2,64,3,9)
for p in PRIMES+INERT:
    q = p*p if p in PRIMES else p
    k,u = cache[p][T%q]
    x,m = crt(x,m,p**k*u,p**k*q)
den = m+1
lower = isqrt(A*den*den)+1
a = Fraction(lower+(x-lower)%m,den)
b = A/a
assert a*b==A and (a-b)**2<4 and a.denominator!=1
U = (a*a+b*b+T)/2
assert B<U<=V

def mod(z,n):
    return z.numerator*pow(z.denominator,-1,n)%n

assert mod(U,64)==27 and mod(U,3)==2
for j,p in enumerate(PRIMES,1):
    for i,E in enumerate(EXPONENTS,1):
        v = (pow(mod(U,p*p),2,p*p)-pow(3,E,p*p))%(p*p)
        assert v and (v%p==0)==bool((i&j).bit_count()%2)
assert all((mod(U,p)**2-pow(3,E,p))%p for p in INERT for E in EXPONENTS)

x0,y0 = (b-a)/2,Fraction(e-d,2)
assert U==B+2*(x0*x0+y0*y0)
assert 4*((x0*(x0+a)-y0*(y0+d))**2+
          (x0*(y0+d)+y0*(x0+a))**2)==U*U-B*B
assert 4*(((x0+a)*x0-y0*(y0+d))**2+
          ((x0+a)*(y0+d)+y0*x0)**2)==U*U-C*C
assert sha256(format(a.numerator,"x").encode()).hexdigest()==(
    "be6b27af8cfd12e543492f23e274338a6126e5bc62aa21505a9e68eafa3288a0")
print("RATIONAL",word,"modulus",m,"remainder",x,
      "height floor",10000*(25+U*U)//(25+B*B))
