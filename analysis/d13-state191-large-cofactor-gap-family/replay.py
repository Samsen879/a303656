from json import load
from sys import stdin
values=load(stdin)
g,H,N,A,C,E,Q,M33=(int(values[k],16) for k in ("g","H","N","A","C","E","Q","M33"))
delta=(C-(g*Q-13*H*E)**2,C+52*A-(g*Q-13*H*E)**2)

from hashlib import sha256
from math import gcd, isqrt

d, L, U = 16416, 616035366399731492266849, 629284043240904691815553
assert N == E*Q and Q % M33 == 0 and gcd(M33,Q//M33) == 1
a, b = g*Q, 13*H*E

limit = 630540
sieve = bytearray(limit+1)
primes = []
for p in range(2,limit+1):
    if not sieve[p]:
        primes.append(p)
        for k in range(p*p,limit+1,p):
            sieve[k] = 1

def squares(m):
    return {x*x%m for x in range(m//2+1)}

small = {m:squares(m) for m in (11,23,37,61)}
fixed, rows, table = {}, [], []
P = Qp = 1
for c in (169,171,175):
    w, h = d*c, d*c//2
    p0 = 1+w*266663
    S = (U//p0-p0)//(2*w)
    lo = max(266664,(isqrt(L+w*w-1)+w-1)//w)
    hi = (isqrt(U+(w*S)**2)-1)//w
    residue = -pow(w,-1,17)%17
    ts = list(range(lo+(residue-lo)%17,hi+1,17))
    ns = [1+h*t for t in ts]
    left = ns[:]
    fs = [[] for _ in ns]
    step = 17*h
    for r in primes:
        if r*r > ns[-1]:
            break
        if step%r == 0:
            assert ns[0]%r
            continue
        start = -ns[0]*pow(step,-1,r)%r
        for i in range(start,len(ns),r):
            k = 0
            while left[i]%r == 0:
                left[i] //= r
                k += 1
            assert k
            fs[i].append((r,k))
    counts = [len(ts),0,0,0,0,0]
    for t,n,rem,factors in zip(ts,ns,left,fs):
        if rem > 1:
            factors.append((rem,1))
        spans = [1]
        for r,k in factors:
            if r <= 12000:
                old = spans[:]
                spans += [v*r**j for j in range(1,k+1)
                          for v in old if v*r**j <= S]
        m = (1+w*t)**2
        if m < L:
            continue
        rlo = (isqrt(m-U-1)+w)//w if m > U else 1
        rhi = min(S,t-266663,isqrt(m-L)//w)
        for s in spans:
            if 34*s <= S:
                continue
            for role in (8,9):
                r = (17-2*role)*pow(2*w,-1,17)%17
                r += 17*((1-t-r)%2)
                gap0 = r+34*(-r*pow(34,-1,s)%s)
                gap = rlo+(gap0-rlo)%(34*s)
                if gap > rhi or gap < 3*s:
                    continue
                counts[1] += 1
                if s not in fixed:
                    sq = squares(s)
                    fixed[s] = all(x%s in sq for x in delta)
                if not fixed[s]:
                    continue
                counts[2] += 1
                J = gap//s
                lp,lq = t-gap,t+gap
                p,q = 1+w*lp,1+w*lq
                u = p*q
                v,z = n//s-h*J,n//s+h*J
                gt,gn = gcd(J,t),gcd(J,n//s)
                assert (p+1,q+1) == (2*s*v,2*s*z)
                assert L <= u <= U and u%279072 == 131329 and E*u%32 == 1
                P,Qp = P*p%M33,Qp*q%M33
                rows.append(",".join(map(str,(c,t,s,J,role,p,q,lp,lq,
                                              v,z,u,gt,gn))))
                if gt == gn == 1:
                    counts[3 if role == 8 else 4] += 1
                    counts[5] += all(
                        u%r and all((K*u*u-(a-b*u*u)**2)%r in sq
                                    for K in (C,C+52*A))
                        for r,sq in small.items()
                    )
    table.append(counts)

assert table == [[219,65,15,5,5,0],[204,71,17,5,7,0],[182,30,5,2,3,0]]
assert gcd(P,M33) == gcd(Qp,M33) == 1
assert sha256(("\n".join(sorted(rows))+"\n").encode()).hexdigest() == (
    "5a00caeeae1227332199bdeec403085305a3df05e7ebe9fab9a39711c6d9e67a"
)
print("PASS: 605 exact midpoint factorizations, 37 original square-compatible height projections, both products units.")
