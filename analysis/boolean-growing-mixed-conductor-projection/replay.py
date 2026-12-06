from collections import Counter
from fractions import Fraction as F
from math import isqrt, prod

X,s,t,a = 442368,32,368,4
u = [(n-t)//4 for n in range(X+a,2*X+1,432)]
Z,h,r = len(u),(t-s)//4,u[0]%108
lo,hi = X//4,X//2
b = bytearray(hi+1)
for x in range(isqrt(hi)+1):
    for y in range(x,isqrt(hi-x*x)+1):
        b[x*x+y*y] = 1

ledger = {}
for p in range(5,u[-1]+1,4):
    if not (X**2 < p**3 and p**4 <= X**3):
        continue
    if any(p%j==0 for j in range(2,isqrt(p)+1)):
        continue
    k = (u[0]-1)//p+1
    k += (r*pow(p,-1,108)-k)%108
    hit = [p*j+h for j in range(k,u[-1]//p+1,108) if b[j]]
    if hit:
        ledger[p] = hit

for primes in ((7,11),(7,11,19)):
    D = prod(primes)
    R = 108*D
    W = [v+h for v in u if lo<v+h<=hi]
    B = Counter(w%R for w in range(lo+1,hi+1) if b[w])
    copies = (hi-lo+R-1)//R
    base = sum(B[w%R] for w in W)
    projected,residual = {},{}
    for p,hit in ledger.items():
        inside = [w for w in hit if lo<w<=hi]
        count = Counter(w%R for w in inside)
        n = len(hit)
        direct = F(Z*sum(b[w] for w in inside)-n*sum(b[w] for w in W),Z)
        dot = Z*sum(v*B[j] for j,v in count.items())-n*base
        projected[p] = F(dot,copies*Z)
        residual[p] = sum(
            (int(w in inside)-F(n,Z))*(b[w]-F(B[w%R],copies))
            for w in W
        )
        assert projected[p]+residual[p] == direct
    p = min(projected)
    print(D,R,copies,len(ledger),p,projected[p],residual[p])
