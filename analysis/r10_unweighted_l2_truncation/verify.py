from math import isqrt
from fractions import Fraction as F
from collections import defaultdict

def replay(A,B,X=4096,H=7,Q=504):
    b=[False]*(2*X+1)
    for a in range(isqrt(2*X)+1):
        for z in range(isqrt(2*X-a*a)+1): b[a*a+z*z]=True
    def small(u):
        m=1
        z=u
        for p in range(2,isqrt(z)+1):
            if p*p>z: break
            if z%p: continue
            e=0
            while z%p==0: z//=p; e+=1
            if p%4==3:
                assert e%2==0
                m*=p**(e//2)
        assert z%4!=3
        return m<=H
    g=[False]*len(b);g[0]=True
    for u in range(1,len(b)):
        if b[u]:g[u]=small(u)
    def powers(a):
        p=1
        while p<=2*X:
            yield p
            p*=a
    shifts=[a+c for a in powers(A) for c in powers(B) if a+c<=2*X]
    def stream(on):
        return [sum(on[n-s] for s in shifts if n>=s) for n in range(X+1,2*X+1)]
    t,h=stream(b),stream(g)
    assert all(a>=c>=0 for a,c in zip(t,h))
    d=[a-c for a,c in zip(t,h)]
    def var(v,q):
        fibers=defaultdict(list)
        for n,x in enumerate(v,X+1): fibers[n%q].append(x)
        ss=sum((F(sum(f)**2,len(f)) for f in fibers.values()),F(0))
        return (sum(x*x for x in v)-ss)/X
    a,c=sum(x*x for x in d),sum(x*x-y*y for x,y in zip(t,h))
    assert a<=c and var(d,Q)<=F(a,X)
    assert var(h,Q)>var(t,Q)>0
    assert var(d,X)==0
    return a,c,var(t,Q),var(h,Q),var(d,Q)
assert replay(3,5)==(5538,74078,F(198823,49152),F(1237319,294912),F(73771,98304))
assert replay(7,13)==(1441,10665,F(38275,32768),F(44285,36864),F(22459,98304))
print("PASS: both actual two-square indicators; variance nonmonotonicity and unrestricted-modulus control")
