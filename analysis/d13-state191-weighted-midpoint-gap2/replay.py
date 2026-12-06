from json import load
from sys import stdin
values=load(stdin)
g,H,N,A,C,E,Q,M33=(int(values[k],16) for k in ("g","H","N","A","C","E","Q","M33"))
delta=(C-(g*Q-13*H*E)**2,C+52*A-(g*Q-13*H*E)**2)

from hashlib import sha256
from math import gcd, isqrt

D, d, J = 279072, 16416, 2
L, U = 616035366399731492266849, 629284043240904691815553
assert N == E*Q and Q%M33 == 0 and gcd(M33,Q//M33) == 1
a, b = g*Q, 13*H*E

limit = 630540
sieve = bytearray(limit+1)
primes = []
for r in range(2,limit+1):
    if not sieve[r]:
        primes.append(r)
        for i in range(r*r,limit+1,r):
            sieve[i] = 1

def factor(n):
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

fixed, lines, table = {}, [], []
small = {r:squares(r) for r in (11,23,37,61)}
px = qx = 1
unequal = 0
small_survivors = []

def unique_large(n):
    big = [(p,e) for p,e in factor(n) if p > 12000]
    return big[0][0] if len(big)==1 and big[0][1]==1 else None

for c in (169,171,175):
    w = d*c
    p0 = 1+w*266663
    cap = (U//p0-p0)//(2*w*J)
    lo = max(266663+J, (isqrt(L+(w*J)**2-1)+w-1)//w)
    hi = (isqrt(U+(w*J*cap)**2)-1)//w
    root = -pow(w,-1,17)%17
    root += 17*((1+J-root)%2)
    counts = [0,0,0,0,0,0]
    for t in range(lo+(root-lo)%34,hi+1,34):
        counts[0] += 1
        n = 1+w*t//2
        divs = [1]
        for r,e in factor(n):
            if r <= 12000:
                old = divs[:]
                divs += [v*r**k for k in range(1,e+1)
                         for v in old if v*r**k <= cap]
        for s in divs:
            sign = 2*w*J*s%17
            if sign not in (1,16):
                continue
            counts[1] += 1
            if s not in fixed:
                sq = squares(s)
                fixed[s] = all(x%s in sq for x in delta)
            if not fixed[s]:
                continue
            counts[2] += 1
            lp,lq = t-J*s,t+J*s
            p,q = 1+w*lp,1+w*lq
            u = p*q
            if lp < 266663 or not L <= u <= U:
                continue
            role = 8 if sign == 1 else 9
            left,right = n//s-w*J//2,n//s+w*J//2
            assert u%D == 131329 and E*u%32 == 1
            assert (p%17,q%17) == (role,17-role)
            assert (p+1,q+1) == (2*s*left,2*s*right)
            counts[3 if role == 8 else 4] += 1
            local = all(
                u%r and all((K*u*u-(a-b*u*u)**2)%r in sq
                            for K in (C,C+52*A))
                for r,sq in small.items()
            )
            counts[5] += local
            lam,mu=unique_large(left),unique_large(right)
            if lam and mu:
                aa,bb=left//lam,right//mu
                assert (p,q)==(2*s*aa*lam-1,2*s*bb*mu-1)
                unequal += aa!=bb and gcd(aa,bb)==1 and lam!=mu and bool((q+1)%(2*lp) and (p+1)%(2*lq))
                if local:
                    signs=tuple(tuple(pow((K*u*u-(a-b*u*u)**2)%r,(r-1)//2,r) for K in (C,C+52*A)) for r in (lam,mu))
                    small_survivors.append((aa,bb,lp,signs,(lam,mu)))
            px,qx = px*p%M33,qx*q%M33
            lines.append(",".join(map(str,(c,t,s,role,p,q,lp,lq,left,right,u))))
    table.append(counts)

assert table == [[110,45,25,18,2,0],[102,45,25,2,19,0],[91,105,95,4,86,2]]
assert gcd(px,M33) == gcd(qx,M33) == 1
assert (px%2**64,qx%2**64) == (190081948901582404,6617516895932454511)
assert sha256(("\n".join(lines)+"\n").encode()).hexdigest() == (
    "c43617e544f8bf867297b24933059bd60d469688f8edc026b8d9f7e6ea4d9a52"
)
assert unequal==89
assert [(aa,bb,lp) for aa,bb,lp,_,_ in small_survivors]==[(5711,10307,273957),(719,9396263,274263)]
for (aa,bb,lp,vals,(lam,mu)), signs in zip(small_survivors, ((-1,1,1,1),(1,1,-1,-1))):
    assert lp%3==0
    assert tuple(-1 if x==r-1 else x for v,r in zip(vals,(lam,mu)) for x in v)==signs
print("PASS: 303 midpoint factorizations, 131 original-height projections and unit stock products on both sides; two small-mask projections do not close the claim by themselves.")
