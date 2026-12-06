from json import load
from sys import stdin
values=load(stdin)
g,H,N,A,C,E,Q,M33=(int(values[k],16) for k in ("g","H","N","A","C","E","Q","M33"))

from functools import lru_cache
from hashlib import sha256
from math import gcd, isqrt

d, D = 16416, 279072
L, U = 616035366399731492266849, 629284043240904691815553
a,b = g*Q,13*H*E
assert N == E*Q and Q%M33 == 0 and gcd(M33,Q//M33) == 1
mods = (3,11,23,37,61)
sq = {r:{x*x%r for x in range(r)} for r in mods}
prime_mask=bytearray(b"\1")*630541
prime_mask[:2]=b"\0\0"
for p in range(2,isqrt(len(prime_mask)-1)+1):
    if prime_mask[p]:
        prime_mask[p*p::p]=bytes((len(prime_mask)-1-p*p)//p+1)
small_primes=[p for p in range(2,len(prime_mask)) if prime_mask[p]]

def support(n):
    for p in small_primes:
        if p*p>n:
            break
        if n%p==0:
            yield p
            while n%p==0:
                n//=p
    if n>1:
        yield n

def count(a,m,lo,hi):
    return (hi-a)//m-(lo-1-a)//m

def mobius_count(t,n,r,lo,hi):
    divisors=[(1,1)]
    for p in sorted((set(support(t))|set(support(n)))-{2,17}):
        divisors.extend((d*p,-sign) for d,sign in tuple(divisors))
    return sum(sign*count(r+34*((-r*pow(34,-1,d))%d),34*d,lo,hi)
               for d,sign in divisors)

budgets={}

@lru_cache(None)
def mask(w,t,r):
    out = set()
    for j in range(r):
        l,m = (t-j)%r,(t+j)%r
        p,q = (1+w*l)%r,(1+w*m)%r
        if not all((l,m,p,q)):
            continue
        u = p*q%r
        v = (a-b*u*u)%r
        if r == 3 or all((K*u*u-v*v)%r in sq[r] for K in (C,C+52*A)):
            out.add(j)
    return out

def rows(left,audit=False):
    result = []
    right = tuple(r for r in mods if r not in left)
    for c in (169,171,175):
        raw_count=good_count=0
        w,h = d*c,d*c//2
        p0 = 1+w*266663
        S = (U//p0-p0)//(2*w)
        tlo = max(266664,(isqrt(L+w*w-1)+w-1)//w)
        thi = (isqrt(U+(w*S)**2)-1)//w
        root = -pow(w,-1,17)%17
        for t in range(tlo+(root-tlo)%17,thi+1,17):
            n, m = 1+h*t,(1+w*t)**2
            physical_lo = (isqrt(m-U-1)+w)//w if m>U else 1
            lo = max(3,physical_lo)
            hi = min(S,t-266663,isqrt(m-L)//w)
            if lo > hi:
                continue
            gates = {r:mask(w%r,t%r,r) for r in mods}
            for role in (8,9):
                r = (17-2*role)*pow(2*w,-1,17)%17
                r += 17*((1-t-r)%2)
                if audit:
                    raw_add=count(r,34,lo,hi)
                    good_add=mobius_count(t,n,r,lo,hi)
                    raw_count+=raw_add
                    good_count+=good_add
                    if (c,t)==(175,274265):
                        assert (raw_add,good_add)==(223,168)
                        assert (count(r,34,physical_lo,hi),
                                mobius_count(t,n,r,physical_lo,hi))==(
                                (223,168) if role==8 else (224,169))
                classes, step = [r],34
                for v in left:
                    inv = pow(step,-1,v)
                    classes = [x+step*((y-x)*inv%v)
                               for x in classes for y in gates[v]]
                    step *= v
                assert step > S
                for x in classes:
                    J = lo+(x-lo)%step
                    if J>hi or any(J%r not in gates[r] for r in right):
                        continue
                    if gcd(J,t*n) != 1:
                        continue
                    lp,lq = t-J,t+J
                    p,q = 1+w*lp,1+w*lq
                    u = p*q
                    assert L <= u <= U and u%D == 131329 and E*u%32 == 1
                    assert (p%17,q%17) == (role,17-role)
                    result.append((c,t,J,role,p,q,lp,lq,n-h*J,n+h*J,u))
        if audit:
            budgets[c]=(raw_count,good_count)
    return sorted(result)

def prime(n):
    return n>1 and all(n%r for r in range(2,isqrt(n)+1))

def digest(rs):
    return sha256(("\n".join(sorted(",".join(map(str,r)) for r in rs))
                   +"\n").encode()).hexdigest()

raw = rows((3,11,23),True)
assert raw == rows((37,61)) and len(raw) == 772
assert budgets=={169:(192078,143916),171:(153308,114196),175:(82056,65063)}
order = [r for r in raw if prime(r[6]) and prime(r[7])]
assert len(order) == 89
assert digest(order) == (
    "ccd3f6ceaf73e6430453f05cd7c1b5096dbf04c3450b9d82075999a827496ea6"
)
for rs in (raw,order):
    P = Qp = 1
    for r in rs:
        P,Qp = P*r[4]%M33,Qp*r[5]%M33
    assert gcd(P,M33) == gcd(Qp,M33) == 1
assert (P%2**64,Qp%2**64) == (5918772499482297569,14077211682189757473)
case=next(row for row in order if row[4:6]==(760809648673,826608916513))
_,_,_,role,p,q,lp,lq,half_p,half_q,u=case
assert role==8 and lp==271027 and lq==294467
lam,mu=295116233,317194519
assert all(prime(v) for v in (p,q,lp,lq,lam,mu))
assert half_p==1289*lam and half_q==1303*mu and gcd(half_p,half_q)==1
assert (q+1)%(2*lp) and (p+1)%(2*lq)
W=d
for r in small_primes:
    if r>12000:
        break
    f=r
    while f*r<=129187362:
        f*=r
    W*=f
assert pow(2,W,p)!=1 and pow(2,W*lp,p)==1
assert pow(2,W,q)!=1 and pow(2,W*lq,q)==1
assert gcd(u,M33)==1 and N%(E*u)==5032337134980516403007413650416676401878212959923438663220
for m,signs in ((lam,(-1,-1)),(mu,(-1,1))):
    shift=(a-b*u*u)%m
    reads=[pow((C0*u*u-shift*shift)%m,(m-1)//2,m) for C0 in (C,C+52*A)]
    assert tuple(-1 if v==m-1 else v for v in reads)==signs
other=next(row for row in order if row[4:6]==(768684732193,804190274785))
assert other[3]==9 and other[4]%7==other[5]%5==0
print("Möbius sums on the original closed role classes: 427442 addresses, 323175 coprime.")
print("PASS: two grouped CRT covers agree (772 rows); exact double-order primality keeps 89, both authentic stock products units.")
