from itertools import product
from math import isqrt

H,N = 2312,123313
assert H == 3**7+5**3 and N == H+124**2+325**2

def powers(b):
    x = 1
    while x < H:
        yield x
        x *= b

S = sorted({a+b for a,b in product(powers(3),powers(5)) if a+b<H})
assert len(S)==37 and S[0]==2

limit = N-S[0]
prime = bytearray(b"\1")*(limit+1)
prime[:2] = b"\0\0"
for p in range(2,isqrt(limit)+1):
    if prime[p]:
        start = p*p
        prime[start::p] = b"\0"*((limit-start)//p+1)

bad = bytearray(limit+1)
for p in range(3,limit+1,4):
    if not prime[p]:
        continue
    q = p
    while q <= limit:
        step = p*q
        for r in range(1,min(p-1,limit//q)+1):
            start = r*q
            bad[start::step] = b"\1"*((limit-start)//step+1)
        q *= p*p

B = int.from_bytes(bad,"little")
cand = int.from_bytes(b"\1"*(N-H+1),"little") & ~B
for h in S:
    cand &= B >> (8*(H-h))
assert cand == 1 << (8*(N-H))

def support(n):
    out = set()
    for p in range(2,isqrt(n)+1):
        if p*p>n:
            break
        e = 0
        while n%p==0:
            n//=p
            e+=1
        if p%4==3 and e%2:
            out.add(p)
    if n%4==3:
        out.add(n)
    return out

obs = [min(support(N-h)) for h in S]
assert all(prime[p] and p%4==3 for p in obs)

head2 = {h for h in S if (N-h)%4==3}
head3 = {h for h in S if 3 in support(N-h)}
res = {h:support(N-h) for h in S if h not in head2|head3}
assert res == {8:{7,271},32:{43,47},128:{71,347},
               152:{79,1559},248:{151,163},368:{67,367},2192:{7,11}}
six = [res[h] for h in (8,32,128,152,248,368)]
assert len(set.union(*six))==sum(map(len,six))
assert all(P&{7,43,67,71,79,151} for P in res.values())

rows = [(2,2,1),(3,4,31),(7,2,29),(43,2,1279),(67,2,2110),
        (71,2,2329),(79,2,4734),(151,2,9308)]

def rejects(p,e,r):
    r %= p**e
    if not r:
        return False
    v = 0
    while r%p==0:
        r//=p
        v+=1
    return (v+2<=e and r%4==3) if p==2 else v%2==1

assert all(N%p**e==a and not rejects(p,e,a-H) for p,e,a in rows)
assert all(any(rejects(p,e,a-h) for p,e,a in rows) for h in S)
print("least witness",N,"coordinates",(124,325),"reserves",len(six))

