from json import load
from sys import stdin
values=load(stdin)
g,H,N,A,C,E,Q,M33=(int(values[k],16) for k in ("g","H","N","A","C","E","Q","M33"))
# Evaluate both fixed radicands at the unit product residue.
delta=(C-(g*Q-13*H*E)**2,C+52*A-(g*Q-13*H*E)**2)

from hashlib import sha256
from math import gcd, isqrt

d, D = 16416, 279072
L, U = 616035366399731492266849, 629284043240904691815553
a, b = g*Q, 13*H*E
assert N == E*Q and Q%M33 == 0 and gcd(M33,Q//M33) == 1

limit = 630521
sieve = bytearray(limit+1)
primes = []
for r in range(2,limit+1):
    if not sieve[r]:
        primes.append(r)
        for j in range(r*r,limit+1,r):
            sieve[j] = 1

def factors(n):
    assert isqrt(n) <= limit
    for r in primes:
        if r*r > n:
            break
        if n%r == 0:
            e = 0
            while n%r == 0:
                n //= r
                e += 1
            yield r,e
    if n > 1:
        yield n,1

def squares(m):
    return {x*x%m for x in range(m//2+1)}

fixed = {}
small = {r:squares(r) for r in (11,23,37,61)}
table, lines = [], []
px = qx = 1
for c in (169,171,175):
    w = d*c
    p0 = 1+w*266663
    S = (U//p0-p0)//(2*w)
    lo = max(266664,(isqrt(L+w*w-1)+w-1)//w)
    hi = (isqrt(U+(w*S)**2)-1)//w
    root = -pow(w,-1,17)%17
    root += 17*(root%2)
    centers = roles = at_s = physical = passes = 0
    for t in range(lo+(root-lo)%34,hi+1,34):
        centers += 1
        n = 1+w*t//2
        divisors = [1]
        for r,k in factors(n):
            if r <= 12000:
                old = divisors[:]
                divisors += [v*r**j for j in range(1,k+1)
                             for v in old if v*r**j <= S]
        for s in divisors:
            sign = 2*w*s%17
            if sign not in (1,16):
                continue
            roles += 1
            if s not in fixed:
                sq = squares(s)
                fixed[s] = all(x%s in sq for x in delta)
            if not fixed[s]:
                continue
            at_s += 1
            lp,lq = t-s,t+s
            p,q = 1+w*lp,1+w*lq
            u = p*q
            if lp < 266663 or not L <= u <= U:
                continue
            physical += 1
            role = 8 if sign == 1 else 9
            lam,mu = n//s-w//2,n//s+w//2
            assert (p%17,q%17) == (role,17-role)
            assert u%D == 131329 and E*u%32 == 1
            assert p+1 == 2*s*lam and q+1 == 2*s*mu
            assert min(lam,mu) > max(12000,lq)
            px,qx = px*p%M33,qx*q%M33
            lines.append(",".join(map(str,(c,t,s,role,p,q,lp,lq,lam,mu,u))))
            passes += all(
                u%r and all((K*u*u-(a-b*u*u)**2)%r in sq
                            for K in (C,C+52*A))
                for r,sq in small.items()
            )
            if (c,s) == (171,9697):
                assert t == 280180 and n == 11*9697*3686723
                assert (p,q,lq) == (759282566689,813724162273,7*41411)
                assert q == 11*20011*3696713 and N%(E*u)
    table.append((centers,roles,at_s,physical,passes))

assert table == [(109,29,18,16,0),(102,39,19,17,0),(91,10,1,1,0)]
assert gcd(px,M33) == gcd(qx,M33) == 1
assert (px%2**64,qx%2**64) == (5950500523648387393,8279547801544652609)
assert sha256(("\n".join(lines)+"\n").encode()).hexdigest() == (
    "d810675e3d56ea4ec30ab6a8962e6ca10ab710fb950503d5e673d883276737a5"
)
print("PASS: 302 exact midpoint factorizations, 34 actual-height projections, zero original square-mask survivors and both stock products coprime.")
