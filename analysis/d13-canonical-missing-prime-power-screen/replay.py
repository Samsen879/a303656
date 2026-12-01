from collections import Counter
from math import gcd, isqrt, prod

def basis(Q, T, H):
    assert Q > 0 and T > 0 and H >= 1
    tops = []
    for p in range(2, H+1):
        if any(p%d == 0 for d in range(2, isqrt(p)+1)):
            continue
        t = p
        while t*p <= H:
            t *= p
        tops.append((p,t))
    L = prod(t for p,t in tops)
    a,r = divmod(Q%(T*L),T)
    if r:
        return None
    c = gcd(a,L)
    out = []
    for p,t in tops:
        q = p
        while q <= t and c%q == 0:
            q *= p
        if q <= t:
            out.append(q)
    return sorted(out)

def projection(A, S, p, i):
    m = p*p
    assert gcd(26*A*S,p) == 1
    E = (20748,45220,13260,184756,15708,20020,12540)
    powers = [pow(3,e,m) for e in E]
    targets = set()
    for u in range(m):
        z = [(u*u-c)%m for c in powers]
        if all(t and (t%p==0)==bool((i&j).bit_count()%2)
               for j,t in enumerate(z,1)):
            targets.add(26*u%m)
    squares = {a*a%m for a in range(1,m) if a%p}
    pairs = [(a,pow(a,-1,m)) for a in squares]
    full = set()
    for v in range(1,m):
        if v%p == 0:
            continue
        l = (169+(S*pow(v,-1,m))**2)%m
        r = (169*v*v+A*A)%m
        if any((l*a+r*z)%m in targets for a,z in pairs):
            full.add(v)
    base = {v%p for v in full}
    assert len(full) == p*len(base)
    return base

b,K = 92378,22610
B,C = 3**b,3**K
A,S = (B-C)//2,(B+C)//2
Q = 169*A*S
assert A%32==16 and S%2==1 and Q%13**3==0 and Q%13**4
assert Q%5==0 and Q%25
m,cut = 2*3**(K+1),3**(K-1)
V = isqrt(2*B*B+25)
rmax = isqrt(169*(V*V-B*B))
r0 = 3*rmax//5+41
r1 = r0+8192*m-1
assert 0 < r0 < r1 < rmax
tabs = [(p,(A%p)*(S%p)%p,pow(169,-1,p),projection(A%p**2,S%p**2,p,i))
        for p,i in ((29,3),(53,5))]
assert [len(U) for _,_,_,U in tabs] == [16,36]
roots = {r:isqrt(r*r+4*Q) for r in (r0,r1)}

def F(r):
    return (r+roots[abs(r)])//2

counts, hit, sole = [], set(), Counter()
for sign in (-1,1):
    for x in (False,True):
        T = m*(2197 if x else 1)
        qs = basis(Q,T,127)
        assert qs is not None and 5 not in qs and 25 in qs
        t,u = (r0,r1) if (sign==1)==x else (-r1,-r0)
        lo,hi = F(t),F(u)
        lo += lo*(lo-t)<Q
        raw = keep = 0
        for j in range(-(-lo//T),hi//T+1):
            if j%8 not in (1,3,4,5,7) or j%13==0 or j%cut==0:
                continue
            for p,AS,inv169,U in tabs:
                z = (T%p)*(j%p)%p
                if not z:
                    break
                v = z*inv169 if x else AS*pow(z,-1,p)
                if v%p not in U:
                    break
            else:
                raw += 1
                bad = [q for q in qs if j%q==0]
                keep += not bad
                hit.update(bad)
                if len(bad)==1:
                    sole.update(bad)
        counts.append((raw,keep))

assert counts == [(1346,880),(0,0),(428,283),(2,0)]
assert len(hit)==18 and hit==set(sole) and sole[25]==42
assert basis(30,8,127) is None
print(counts, sorted(sole.items()))
