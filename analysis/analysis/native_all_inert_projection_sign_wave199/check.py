from collections import Counter
from fractions import Fraction as F
from math import gcd, isqrt, lcm, prod

def prime(n):
    return n > 1 and all(n % d for d in range(2, isqrt(n)+1))

def cycle(a, q):
    if q == 1:
        return [0]
    values = [1]
    x = a % q
    while x != 1:
        values.append(x)
        x = x*a % q
    return values

def block(ps, h=None):
    total = F(0)
    for mask in range(1 << len(ps)):
        q = prod(p for k, p in enumerate(ps) if mask >> k & 1)
        a = cycle(pow(3, 1176, q), q)
        b = cycle(pow(5, 10584, q), q)
        hist = []
        for d0 in (8, 3536):
            counts = Counter()
            for i in range(len(a) if h is None else lcm(len(a), 3)):
                root = (pow(3, 1176*i, 19) + pow(5, d0, 19)) % 19
                w = 1 if h is None or root == h else 20
                for y in b:
                    counts[(a[i % len(a)] + pow(5, d0, q)*y) % q] += w
            hist.append(counts)
        collision = sum(n*hist[1][x] for x, n in hist[0].items())
        total += F(collision, q*sum(hist[0].values())*sum(hist[1].values()))
    return total

groups = [(19,127,163), (11,31,71,271), (23,67), (43,), (47,),
          (59,), (79,), (83,), (103,), (107,)]
for a, step in ((3,1176), (5,10584)):
    periods = [len(cycle(pow(a,step,prod(g)),prod(g))) for g in groups]
    assert all(gcd(x,y) == 1 for i,x in enumerate(periods) for y in periods[:i])
assert block((43,)) == F(44,43)
assert block(groups[0]) == F(97519820,95576517)

B = prod(F(p*p-1,p*p) for p in range(11,4001,4) if prime(p))*F(15999,16000)
common = prod(block(g) for g in groups[1:])
assert B*common*block(groups[0])-1 > F(4785,100000)
for h in range(19):
    correction = block((127,163),h)
    expected = {5:F(2829349004,2818668861), 11:F(943083224,939556287),
                15:F(2829349004,2818668861)}
    assert correction == expected.get(h,F(15131020,15091029))
    lower = B*F(361,360)*common*correction-1
    assert lower > F(3255,100000)
    if h == 11:
        assert lower > F(3369,100000)

def crt(x,m,y,p):
    return x+m*((y-x)*pow(m,-1,p) % p)

s,t = 3**2352+5**8, 3**3528+5**3536
assert s % 43 == t % 43
for r in (71,179):
    for live in (s,t):
        inv = pow(7*43,-1,216)
        u,v = crt(inv,216,1,7), crt((54 if r == 71 else 0)*inv,216,0,7)
        M = 1512
        for p,residue in ((19,11),(163,0),(271,0)):
            w = (residue-live)*pow(49*43**2,-1,p) % p
            a,b = next((a,b) for a in range(p) for b in range(p)
                       if (a*a+b*b-w) % p == 0)
            u,v,M = crt(u,M,a,p),crt(v,M,b,p),M*p
        u,v = crt(u,M,1,43)+43*M*(s+t),crt(v,M,0,43)
        n = live+49*43**2*(u*u+v*v)
        assert n > max(s,t) and (n-live)//49 == (43*u)**2+(43*v)**2
        assert (n%216,n%343,n%19,n%163,n%271) == (r,341,11,0,0)
        assert (n-live)//(49*43**2) % 43 == 1
        Q = 49*M
        k = next(k for k in range(1,43) if (s+43*k-t) % 43**2)
        bad = n+Q*((s+43*k-n)*pow(Q,-1,43**2) % 43**2)
        assert bad % Q == n % Q
        assert all((bad-z)%43 == 0 and (bad-z)%43**2 for z in (s,t))
print("positive projection bounds and native norm/veto controls passed")