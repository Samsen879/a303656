from math import gcd, isqrt, prod
from functools import lru_cache
from itertools import product
from sys import argv

H, M = 634, 1016064
B = M-1

def prime(p):
    return p > 1 and all(p % d for d in range(2, isqrt(p)+1))

def powers(b):
    out = [1]
    while out[-1]*b < H:
        out.append(out[-1]*b)
    return out

labels = [a+b for a,b in product(powers(3), powers(5)) if a+b < H]
S = sorted(set(labels))
assert H in {a+b for a,b in product(powers(3), powers(5))}
assert (len(labels), len(S), labels.count(28)) == (26,25,2)
FULL = (1 << len(S))-1

def mask(values):
    return sum(1 << S.index(h) for h in values)

def legal(r,p,e):
    r %= p**e
    if r == 0:
        return True
    v = 0
    while r % p == 0:
        r //= p
        v += 1
    return (e-v == 1 or r % 4 == 1) if p == 2 else v % 2 == 0

def hit(a,p,e):
    return sum(1 << i for i,h in enumerate(S) if not legal(a-h,p,e))

@lru_cache(None)
def rows(p,cap):
    best = {}
    for e in range(2,cap.bit_length(),1 if p == 2 else 2):
        q = p**e
        if q > cap:
            break
        if p == 2:
            A = {(h+3*(q//4)) % q for h in S}
        else:
            m = q//p
            digits = {h % m: set() for h in S}
            for h in S+[H]:
                j,r = divmod(h % q,m)
                if r in digits:
                    digits[r].add(j)
            A = set()
            for r,D in digits.items():
                A.update(r+m*j for j in D)
                free = next((j for j in range(p) if j not in D),None)
                if free is not None:
                    A.add(r+m*free)
        for a in sorted(A):
            if legal(a-H,p,e):
                s = hit(a,p,e)
                if s:
                    best.setdefault(s,(q,a))
    return tuple((s,q,a) for s,(q,a) in best.items()
                 if not any(t != s and t & s == s and c <= q
                            for t,(c,_) in best.items()))

def pareto(T):
    U = {}
    for a,m in sorted(T.items(), key=lambda z:(z[1],-z[0].bit_count())):
        if not any(a&b == a for b in U):
            U[a] = m
    return U

def env(head,cap,F,compact=False):
    states = {0:1}
    tested = 0
    for p in head:
        options = {}
        for s,q,_ in rows(p,cap):
            t = s & F
            if t:
                options[t] = min(q,options.get(t,cap+1))
        if compact:
            options = pareto(options)
        nxt = states.copy()
        for s,m in states.items():
            for t,q in options.items():
                tested += 1
                z = m*q
                if z <= cap:
                    nxt[s|t] = min(z,nxt.get(s|t,cap+1))
        states = pareto(nxt) if compact else nxt
    return states,tested

def literal(p,cap,F):
    options = {}
    q,e = p,1
    while q <= cap:
        for a in range(q):
            if legal(a-H,p,e):
                t = hit(a,p,e)&F
                if t:
                    options.setdefault(t,q)
        q,e = q*p,e+1
    return pareto(options)

def gaps(D):
    out = [h for i,h in enumerate(S) if D >> i & 1]
    return gcd(*(h-out[0] for h in out[1:]))

P = [2,3,7,11,19,23]
assert P == [2]+[p for p in range(3,31,4) if prime(p)]
assert [p for p in range(31,44,4) if prime(p)] == [31,43]
assert 31**2*43**2 > M
cores = [
    (31,(2,6,26,34,52,82,126),333,77,39,922),
    (23,(4,6,10,26,106,126,128,248),512,132,58,1257),
    (19,(4,6,26,34,106,126,128,248),611,148,69,941),
    (11,(2,6,10,26,32,34,86,106,126,128,626),885,309,105,741),
]
for p0,core,nf,ns,nc,nt in cores:
    F = mask(core)
    head = [p for p in P if p < p0]
    cap = M//p0**2
    T,tries = env(head,cap,F,True)
    assert (len(T),tries) == (nc,nt)
    if '--compare' in argv:
        full,_ = env(head,cap,FULL)
        projected,_ = env(head,cap,F)
        assert (len(full),len(projected)) == (nf,ns)
        assert T == pareto(projected)
    if '--literal' in argv:
        for p in head:
            options = {}
            for a,q,_ in rows(p,cap):
                b = a&F
                if b:
                    options[b] = min(q,options.get(b,cap+1))
            assert pareto(options) == literal(p,cap,F)
    G = {gaps(F^A) for A in T}
    assert min(G) > 0
    if p0 == 31:
        divisors = {p for g in G for p in range(3,g+1,4)
                    if g%p == 0 and prime(p)}
        assert divisors == {3,7,19,23}
    else:
        assert all(g % p0 for g in G)
    print("reserve",p0,cap,nc,tries)

n = 2776010
assert n == H+540**2+1576**2
certificate = [(2,8,202),(3,4,59),(7,2,13)]
assert prod(p**e for p,e,a in certificate) == M
A = 0
for p,e,a in certificate:
    assert n % p**e == a and legal(a-H,p,e)
    A |= hit(a,p,e)
assert A == FULL

F = mask((6,8,10,26,126))
T,tries = env([2,3],M,F,True)
assert (len(T),tries) == (17,31) and F not in T
T,tries = env([2,3],M//49,FULL,True)
assert (len(T),tries) == (296,917)
assert [(m,FULL^A) for A,m in T.items()
        if gaps(FULL^A)%7 == 0] == [(20736,mask((6,34)))]
print("p7 reserve",20736,(6,34))

UNIT = mask((2,4,10,26,32,34,82,86,106,128,152,248,626))
DOUBLE = mask((6,126))
dyads = rows(2,B)+((0,1,0),)

def measure(primes):
    data = [rows(p,B) for p in primes]
    peak, tries, kept = 1,0,0
    for A,q,_ in dyads:
        R,cap = FULL^A,B//q
        def weight(s):
            return (s&R&UNIT).bit_count()+2*(s&R&DOUBLE).bit_count()
        want = weight(R)
        T = {0:1}
        for options in data:
            price = {}
            for s,m,_ in options:
                w = weight(s)
                if w and m <= cap:
                    price[w] = min(m,price.get(w,cap+1))
            nxt = T.copy()
            for v,c in T.items():
                for w,m in price.items():
                    tries += 1
                    z = c*m
                    if z <= cap:
                        kept += 1
                        j = min(want,v+w)
                        nxt[j] = min(z,nxt.get(j,cap+1))
            T = nxt
            peak = max(peak,len(T))
        assert want not in T
    return len(primes),sum(map(len,data)),len(dyads),peak,tries,kept

short = measure([3,7])
assert short == (2,23,54,12,803,764)
if "--literal" in argv:
    print("literal head checks passed")
print("primes, row masks, dyadic branches, peak, tested, affordable")
print("short",short)
if "--compare" in argv:
    raw = measure([p for p in range(3,isqrt(B)+1,4) if prime(p)])
    assert raw == (87,2070,54,14,15656,4381)
    print("raw  ",raw)
print("optimum",M,n)
