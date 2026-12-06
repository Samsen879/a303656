from fractions import Fraction as F
from math import gcd,isqrt,lcm,prod
from itertools import product
from functools import lru_cache

X,J,B,Z=2**18,432,220,2**15
p,q=127,2467
m=p*q
S=(7,11,19,23,43)
def prime(n):
    return n>1 and all(n%d for d in range(2,isqrt(n)+1))
def divs(ps):
    return [prod(r for r,b in zip(ps,row) if b)
            for row in product((0,1),repeat=len(ps))]
targets=list(range(B+J*((X-B)//J+1),2*X+1,J))
other=range(4+J*((X-4)//J+1),2*X+1,J)
N=len(targets)

norm=bytearray(2*X+1)
for a in range(isqrt(2*X)+1):
    for b in range(a,isqrt(2*X-a*a)+1):
        norm[a*a+b*b]=1
b1=norm[:]
for r in range(3,isqrt(2*X)+1,4):
    if prime(r):
        b1[r*r::r*r]=b"\0"*(2*X//(r*r))

for a,b,s,t in [(3,5,3+5,3**9+5**5),(7,13,7+1,7**3+13**4)]:
    h=(t-s)//4
    assert 0<s<t<X and (B-s)%16==(B-t)%16==4 and gcd(J*h,m)==1
    bad=tuple(r for r in S if h%r==0)
    E=tuple(r for r in S if h%r!=0)
    cs=sorted(c for c in divs(E) if c<=300)
    collision=prod(F(r,r-2) for r in bad)
    assert prod(1-F(2,r) for r in E)==collision*prod(1-F(2,r) for r in S)
    print("h",a,b,h,bad,collision,cs)
    assert all(not norm[n-s] and not norm[n-t] for n in other)
    print("Boolean",sum(norm[n-s]*norm[n-t] for n in targets),
          sum(b1[n-s]*b1[n-t] for n in targets))

    P=[r for r in range(7,Z+1,4) if prime(r) and gcd(r,J*h)==1]
    def visit(i,d,w):
        yield d,w
        for j in range(i,len(P)):
            r=P[j]
            if d*r>Z:
                break
            yield from visit(j+1,d*r,w*F(2,r-2))
    g=list(visit(0,1,F(1)))
    V=sum(w for _,w in g)

    @lru_cache(None)
    def lam(d):
        if d>Z:
            return F(0)
        return prod(F(-r,r-2) for r in (p,q)+E if d%r==0)*sum(
            w for e,w in g if e<=Z//d and gcd(e,d)==1)/V

    pure=total=F(0)
    multi,live=[],[]
    for c in cs:
        ps=(p,q)+tuple(r for r in E if c%r==0)
        Q=c*m
        ds=divs(ps)
        W=sum(lam(d)*lam(e) for d in ds for e in ds if lcm(d,e)==Q)
        hits=[]
        for row in product((0,1),repeat=len(ps)):
            x,J0=B,J
            for r,i in zip(ps,row):
                x+=J0*((((s,t)[i]-x)*pow(J0,-1,r))%r)
                J0*=r
            real=[n for n in targets if
                  all((n-(s,t)[i])%r==0 for r,i in zip(ps,row))]
            assert len(real)==(2*X-x)//J0-(X-x)//J0
            if real:
                assert row[0]!=row[1]
                hits.extend(real)
        assert not hits or hits==[345388]
        if hits:
            live.append(c)
        nr=1<<(len(ps)-2)
        pure-=W*F(2*N*nr,Q)
        total+=W*(len(hits)-F(4*N*nr,Q))
        if len(ps)>3 and W:
            multi.append((c,W*10**9//1))
    assert multi
    print("weighted",pure*10**9//1,total*10**9//1,multi,"live",live)

