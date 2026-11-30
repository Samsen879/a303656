from collections import Counter
from math import isqrt

def factors(n):
    p = 2
    while p*p <= n:
        e = 0
        while n % p == 0:
            n //= p
            e += 1
        if e:
            yield p,e
        p += 1
    if n > 1:
        yield n,1

for Z in (256,1024,4096):
    X = 432*Z
    B = bytearray(X//2+1)
    for i in range(isqrt(X//2)+1):
        for j in range(i,isqrt(X//2-i*i)+1):
            B[i*i+j*j] = 1
    P = bytearray(b'\1')*len(B)
    P[0] = P[1] = 0
    for p in range(2,isqrt(len(B)-1)+1):
        if P[p]:
            P[p*p::p] = bytes(len(P[p*p::p]))

    for s,t in ((152,3368),(3152,2130272)):
        if t > 2*X:
            continue
        assert s % 16 == t % 16
        a = 220 if s % 16 else 4
        r,h = ((a-t)//4)%108,(t-s)//4
        lo,hi = max(0,(X-t)//4),(2*X-t)//4
        direct,switched = Counter(),Counter()
        hits = 0
        for n in range(X+a,2*X+1,432):
            u = (n-t)//4
            if u > 0 and B[u] and B[u+h]:
                assert lo < u <= hi and u%108 == r
                hits += 1
                for p,e in factors(u):
                    if p%4 == 1 and X < p**4 <= X**3:
                        direct[p] += 1
        for p in range(5,hi+1,4):
            if P[p] and X < p**4 <= X**3:
                first = lo//p+1
                first += (r*pow(p,-1,108)-first)%108
                for k in range(first,hi//p+1,108):
                    if B[k] and B[p*k+h]:
                        switched[p] += 1
        assert direct == switched
        print(X,(s,t),(lo,hi),hits,sum(switched.values()))
