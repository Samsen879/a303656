from itertools import combinations
from math import gcd, isqrt, prod

C = (20748,45220,13260,184756,15708,20020,12540)
P = (73,1181,29,5501,53,956353,5301533)
M = prod(p*p for p in P)

def prime(p):
    return p > 1 and all(p%d for d in range(2,isqrt(p)+1))

k,T = 8732953510580026147810689787569370037240378698023,2*M
for p in range(3,101400,4):
    if not prime(p):
        continue
    a = [pow(3,c//2,p) for c in C]
    roots = {v for t in a for v in (t,-t%p)}
    s = next(s for s in range(15) if (a[3]+2*s*s)%p not in roots)
    k += T*((s-k)*pow(T,-1,p)%p)
    T *= p
assert (T.bit_length(),k.bit_length(),k>>(73200-64),k%2**64) == (
    73201,73200,11018518487015651349,17396238690116892453)

b = 3**46189
A = [3**(c//2) for c in C]
U = b*b+2*k*k
H,n = 25+b**4,25+U*U
assert H<n<2*H and n-H == (2*k*b)**2+(2*k*k)**2
assert U%3 == 2 and U%64 == 27
D = [prod(p for i,p in enumerate(P,1) if (i&j).bit_count()%2)
     for j in range(1,8)]
R = [U*U-a*a for a in A]
for r,d in zip(R,D):
    assert r%16 == 8
    for p in P:
        assert r%(p*p) and (r%p==0)==(d%p==0)

p = 86975743
assert p>10**7 and p%4==3 and prime(p)
assert (U-A[1])%(p*p)==86697693*p and (U+A[1])%p
assert R[1]%(p*p)==11241147*p

F = [r//(8*d) for r,d in zip(R,D)]
assert all(8*d*f==r for f,d,r in zip(F,D,R))
assert {gcd(x,y) for x,y in combinations(F,2)} == {5,65,85,81185}
S = (5,13,17,1249)
assert all(prime(q) and q%4==1 for q in S)

packets, odd = [], set()
for a in A:
    for sign in (-1,1):
        v = U+sign*a
        for q in (2,3,*P,*S):
            e = 0
            while v%q==0:
                v //= q
                e += 1
            if q in S and e%2:
                odd.add(q)
        packets.append(v)
assert odd == set(S)
assert all(gcd(x,y)==1 for x,y in combinations(packets,2))

found = {0:(4729,), 1:(821,), 2:(p,), 3:(2557,41221),
         8:(32569,), 11:(36877,)}
known = [q for qs in found.values() for q in qs]
assert len(known)==len(set(known))==7
assert not set(known)&set((2,3,*P,*S))
for i,v in enumerate(packets):
    for q in found.get(i,()):
        assert prime(q) and v%q==0 and v%(q*q)!=0
        v //= q
    if i==6:
        assert v==k*k
    else:
        assert isqrt(v)**2!=v
assert len(S)+len(known)+13 == 24
print("PASS: #1549 label 2 has v_86975743=1; at least 24 external odd primes")
