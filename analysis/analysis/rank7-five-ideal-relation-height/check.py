from hashlib import sha256
from itertools import combinations, product
from math import gcd, isqrt

P = (3, 5, 13, 79, 179)
C, rem = divmod(3**540+5**270+7986363-3**113-5**200, 441*39929)
assert rem == 0 and C.bit_length() == 832
assert sha256(str(C).encode()).hexdigest() == (
    "1d7133d0279c32a30104a1fa3bc341bd1ac849c382fde9819570c0aa9845d7d2"
)
assert gcd(C, 2*3*5*13*79*179) == 1

def least(C, a, r):
    b, rem = divmod(r*r+C, a)
    assert rem == 0
    while True:
        k = (2*r+a)//(2*a)
        r -= k*a
        b -= 2*k*r+k*k*a
        assert a*b-r*r == C
        if a <= b:
            assert 2*abs(r) <= a
            return a
        a, r, b = b, -r, a

def anchor(C, c):
    N = C-c*c
    r = c*pow(2, (N-1)//4, N) % N
    assert N > 1 and gcd(N, 2*C) == 1 and (r*r+C)%N == 0
    return N, r

def rows(C, primes, L, power=1, scale=1):
    out = []
    assert L > scale
    for p in primes:
        r = next(r for r in range(p) if (r*r+C)%p == 0)
        inverse = pow(2*r, -1, p)
        d = p
        while scale*d**power < L:
            k, rem = divmod(r*r+C, d)
            assert rem == 0
            r += (-k*inverse % p)*d
            d *= p
        assert scale*(d//p)**power < L <= scale*d**power
        assert (r*r+C)%d == 0
        out.append(((d,r),(d,-r)))
    return out

def bound(C, N, r, choices):
    best = None
    for choice in choices:
        m, s = N, r
        for d, t in choice:
            s += m*((t-s)*pow(m,-1,d)%d)
            m *= d
        v = (m//N)*least(C, m, s)
        best = v if best is None else min(v,best)
    assert best is not None
    return best

N, r = anchor(C,2370)
assert all(N%p for p in P)
L = least(C,N,r)
bits = [L.bit_length()]
for _ in range(24):
    A = 60*(L.bit_length()-1)//137
    floor = min(
        bound(C,N,r,(choice for subset in combinations(rows(C,P,1<<A,j),j)
                     for choice in product(*subset)))
        for j in range(1,6)
    )
    if floor <= L:
        break
    L = floor
    bits.append(L.bit_length())
assert bits == [416,591,668,704,720,726]
assert L == int(
    "289751085675891278600600549383026505550620663639593618228413388527822427481740002987166886968807965341663029707824623205160900465806702891683316284030519180267441986565582516401053458543656828510757002383974980869557210"
)
print("anchor bound bit lengths", bits)
print("anchor lower bound", L)

def class_count(C, primes):
    cap = ((C-1)**32).bit_length()-1
    dp = [1]*(cap+1)
    for p in primes:
        w = (p**64).bit_length()
        new = dp[:]
        for n in range(w,cap+1):
            new[n] += new[n-w]+dp[n-w]
        dp = new
    return dp[cap]

assert class_count(C,P) == 5117348549
print("five-ideal index lower bound", class_count(C,P))

def points(C,m,r,S):
    out = set()
    for y in range(isqrt(m*S//C)+1):
        v = m*S-C*y*y
        t = isqrt(v)
        if t*t == v and gcd(t,y)==1:
            out |= {(x,y) for x in (t,-t) if (x-r*y)%m == 0}
    return out

def control(C,c,p,e):
    N,r = anchor(C,c)
    S = p**e
    pts = points(C,N,r,S)
    assert len(pts)==1
    x,y = next(iter(pts))
    assert gcd(y,S)==1
    t = x*pow(y,-1,S)%S
    assert bound(C,N,r,(((S,t),),)) == S
    assert bound(C,N,r,(((S,-t),),)) > S
    assert points(C,N,r,S)=={(x,y)}
    return N,x,y,t

assert control(425,2,3,2) == (421,58,1,4)
assert control(129,10,5,1) == (29,4,1,4)
print("controls 425 and 129 verified")
assert 425==13**2+16**2 and 129%9==3
