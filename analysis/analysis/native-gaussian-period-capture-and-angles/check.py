import sys
from fractions import Fraction as Fr
from itertools import product
from math import gcd, isqrt, lcm, prod

b,c,T = 3**46189,3**11305,3**34884
A,B = (b*b-c*c)//2,(b*b+c*c)//2

def gaussian_quot(a,b,x,y):
    d=x*x+y*y
    u,v=a*x+b*y,b*x-a*y
    assert u%d==v%d==0
    return u//d,v//d

L1=gaussian_quot(13*(T+1),4*(T-1),104,-26)
L2=gaussian_quot(13*(T-1),4*(T+1),32,8)
N1,N2=(x*x+y*y for x,y in (L1,L2))
assert gcd(*L1)==gcd(*L2)==gcd(N1,N2)==1
assert gcd(N1*N2,2*3*185)==1
assert 26**2*17*N1==185*(T*T+1)+306*T
assert 8**2*17*N2==185*(T*T+1)-306*T

def saturate(n,d):
    captured=d
    n//=d
    while (f:=gcd(n,d))>1:
        n//=f
        captured*=f
    return captured

ps=(1093,353,3557)
orders=(7,88,889)
for p,k in zip(ps,orders):
    assert all(p%d for d in range(2,isqrt(p)+1))
    assert N2%p==0 and N2%(p*p)!=0 and N1%p
    assert pow(T,k,p)==1
    assert all(pow(T,j,p)!=1 for j in range(1,k))

if "--short" in sys.argv:
    k=lcm(*orders)
    assert k==78232
else:
    k=lcm(*range(1,890))
    assert k.bit_length()==1295
for n,want in ((N1,1),(N2,prod(ps))):
    d=gcd(n,pow(T,k,n)-1)
    assert saturate(n,d)==want
    print("clock",want,flush=True)
assert gcd(N1*N2,T**4-1)==gcd(N1*N2,A*B)==1

assert A%104==B%153==0
R=(B//153)**2+(A//104)**2
K=Fr(c*c,12000)
lo,hi=Fr(b*b,70000),Fr(b*b,14000)
assert 185**2*lo**2<R<185**2*hi**2
assert all(((185**2*G+R/G)/2)**2>2*b**4+25 for G in (lo,hi))
assert prod(ps)<K
assert K*K<lo and max(N1,N2)*K<lo and N1*N2/(K*K)>hi

qs=(17,97,193,577,769)
depth=(2,1,1,1,1)
for p,e in zip(qs,depth):
    assert all(p%d for d in range(2,isqrt(p)+1))
    assert B%p**e==0 and B%p**(e+1)
P0=prod(p**e for p,e in zip(qs,depth))
assert P0==2400651060097 and 7*P0<3**28

grid=set()
for z in range(2,28,4):
    for ee in product(*(range(e+1) for e in depth)):
        for take in product(*((0,1) if e else (0,) for e in ee)):
            x=3**z*prod(p**(e*i) for p,e,i in zip(qs,ee,take))
            y=prod(p**(e*(1-i)) for p,e,i in zip(qs,ee,take))
            assert gcd(x,y)==1
            r,s=abs(y*y-x*x)//2,x*y
            if s<3*r and r<3*s:
                grid.add((r,s))
assert len(grid)==135
assert sorted((r,s) for r,s in grid if A%r==0)==[(104,153)]

for k,gr,gs in ((3,104,459),(17,104,2601),(19,10883912,153)):
    x,y=1,0
    for j in range(k):
        x,y=153*x-104*y,104*x+153*y
    rr,ss=abs(y),abs(x)
    assert gcd(rr,A)==gr<rr and gcd(ss,B)==gs<ss
print("PASS: 135 seed states, only 104/153, no nontrivial power lift")
