from itertools import product
from math import isqrt

H,N=2312,610802
assert H==3**7+5**3 and N==H+69**2+777**2

def powers(b):
    x=1
    while x<H:
        yield x
        x*=b

S=sorted({a+b for a,b in product(powers(3),powers(5)) if a+b<H})
assert len(S)==37 and S[0]==2

limit=N-S[0]
prime=bytearray(b"\1")*(limit+1)
prime[:2]=b"\0\0"
for p in range(2,isqrt(limit)+1):
    if prime[p]:
        prime[p*p::p]=b"\0"*((limit-p*p)//p+1)

# Multiples rq modulo pq, 1<=r<p, have valuation exactly v_p(q).
bad=bytearray(limit+1)
for p in range(3,limit+1,4):
    if not prime[p]:
        continue
    q=p
    while q<=limit:
        step=p*q
        for r in range(1,min(p-1,limit//q)+1):
            start=r*q
            bad[start::step]=b"\1"*((limit-start)//step+1)
        q*=p*p

B=int.from_bytes(bad,"little")
C=int.from_bytes(b"\1"*(N-H+1),"little") & ~B
for h in S:
    C &= B >> (8*(H-h))
ns=[]
while C:
    b=C&-C
    ns.append(H+(b.bit_length()-1)//8)
    C^=b
assert ns==[
    123313,149233,198481,219457,250345,265825,266572,297301,440941,
    484681,487084,521749,524716,545077,552637,577237,578476,591841,
    598405,610802]

def val(n,p):
    assert n
    v=0
    while n%p==0:
        n//=p
        v+=1
    return v

def support(n):
    out=set()
    for p in range(2,isqrt(n)+1):
        if p*p>n:
            break
        e=0
        while n%p==0:
            n//=p
            e+=1
        if p%4==3 and e%2:
            out.add(p)
    if n%4==3:
        out.add(n)
    return out

def residual(n):
    return {h:support(n-h) for h in S
            if ((n-h)>>val(n-h,2))%4!=3 and val(n-h,3)%2==0}

def packing(R,hs):
    F=[R[h] for h in hs]
    assert all(F)
    assert len(set.union(*F))==sum(map(len,F))

default=(8,32,128,152,248)
exceptions={
    219457:(8,28,32,128,152),265825:(8,28,32,128,152),
    266572:(2,8,10,26,248),487084:(2,8,26,152,248),
    524716:(2,8,26,34,152),578476:(2,8,10,26,152)}
for n in ns[:-1]:
    packing(residual(n),exceptions.get(n,default))

R=residual(N)
assert R=={10:{7,839},34:{59,647},82:{11,347},106:{23,3319},
           126:{11,13879},152:{23,59},206:{7,2423},368:{11,3083},
           1354:{7,10883}}
packing(R,(10,34,82,106))
assert all(P&{7,11,23,59} for P in R.values())
assert all(support(N-h) for h in S)

def rejects(p,e,r):
    r%=p**e
    if not r:
        return False
    v=val(r,p)
    return (v+2<=e and (r>>v)%4==3) if p==2 else v%2==1

rows=[(2,10,498),(3,4,62),(7,2,17),(11,2,115),(23,2,336),(59,2,1627)]
assert all(N%p**e==a and not rejects(p,e,a-H) for p,e,a in rows)
assert all(any(rejects(p,e,a-h) for p,e,a in rows) for h in S)
print("prefix survivors / earlier obstructions",len(ns),len(ns)-1)
print("least witness",N,"coordinates",(69,777),"reserve count",4)

