from math import gcd, isqrt

def lift(n, p, e, r):
    assert e >= 1 and r % p and (n-r*r) % p == 0
    m, inv = p, pow(2*r, -1, p)
    for _ in range(1, e):
        r += m*((n-r*r)//m*inv % p)
        m *= p
    assert (n-r*r) % m == 0
    return r

def rootmod(n, p):
    return next(x for x in range(1,p) if (n-x*x) % p == 0)

def crt(a, m, b, q):
    return a+m*((b-a)*pow(m,-1,q) % q)

def directions(n, p):
    sq = {x*x % p for x in range(1,p)}
    return [s for s in range(p) if (1+s*s)*n % p in sq] + (
        ['vertical'] if n % p in sq else [])

N = 3**540 + 5**270 + 7986363 - 3**113 - 5**200
S = 39929
C, rem = divmod(N, 441*S)
assert rem == 0 and C.bit_length() == 832 and gcd(C,105*S) == 1
assert S == 100**2+173**2 and all(S%d for d in range(2,isqrt(S)+1))
n = S*C
assert [n%p for p in (3,5,7)] == [1,1,1]
assert directions(n,3) == [0,'vertical']
assert directions(n,7) == [0,1,6,'vertical']
assert 8*3**19*7**3 == 3189245465448

expected = [
    (2350267731442,43), (2350267731442,40),
    (5603474930387623890535668535,71),
    (5603474930387623890535668536,12),
]
row = 0
for h in (81,70):
    F = 5**h
    M = F*F
    r = lift(n,5,2*h,1)
    for z in (r,M-r):
        a, rem = divmod(n-z*z,M)
        assert rem == 0
        def A(t):
            return a-2*z*t-M*t*t

        W = (isqrt(n)-z)//M
        assert (z+M*W)**2 <= n < (z+M*(W+1))**2
        steps = [t for t in range(315)
                 if (z+M*t)%9 in (3,6)
                 and (z+M*t)%7 == 0 and A(t)%5 in (1,4)]
        assert len(steps) == 4
        bad = -z*pow(M,-1,S) % S
        def count(t,d):
            return max(0,(W-t)//d+1)

        hits = sum(count(t,315)-count(crt(t,315,bad,S),315*S)
                   for t in steps)
        t = next(t for t in steps if t%S != bad)
        assert (hits,t) == expected[row]
        row += 1
        x, A0 = z+M*t, A(t)
        assert 0 <= t <= W and A0 > 0 and isqrt(A0)**2 != A0
        assert x%3 == 0 and x%9 and x%7 == 0 and x%S

        for sign in (1,-1):
            y,m = 0,1
            for p,e in ((3,40),(5,8),(7,8),(S,2)):
                v = (rootmod(A0,p) if p != S else
                     sign*173*x*pow(100*F,-1,S) % S)
                q = p**e
                y = crt(y,m,lift(A0,p,e,v),q)
                m *= q
            Y = F*y
            assert (y*y-A0)%m == 0 and Y%7 and Y%3 and y%5
            u,v = 100*x+sign*173*Y, 100*Y-sign*173*x
            assert u%S == v%S == 0
            assert ((u//S)**2+(v//S)**2-C)%S == 0

            if h == 81 and z%5 == 1 and sign == 1:
                # 同一剩余类，另造实际可表示的邻近目标。
                near = isqrt(A0)
                y += m*((near-y)//m)
                assert 0 < y <= near < y+m
                Y = F*y
                npos = x*x+Y*Y
                assert 0 < n-npos <= 2*near*m*M and (n-npos)%m == 0
                assert (100*Y-173*x)%S == (100*x+173*Y)%S == 0
                assert npos%S == 0 and npos%(S*S) and Y%3 and Y%7 and y%5

        print(h,z%5,hits,t)
