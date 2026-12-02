from fractions import Fraction as F
from hashlib import sha256
from math import isqrt
from runpy import run_path
from sys import argv

f = run_path(argv[1])
E,S,BASE,pell = (f[k] for k in ("E","S","BASE","pell"))
assert sha256(repr((E,S,BASE)).encode("ascii")).hexdigest() == (
    "9b254a4e3e28856666a9993ff6d4da89c555ead21e78852a1a4f4af3fe936d31")
N = 14080**2 + 11*14240**2
assert N == 2428800000 and isqrt(N)**2 != N

def V(x):
    return x*x+178*x+1

def P(x):
    return V(x)**2+17600*x*x

def Q(k,x):
    return 17600*x*x-2*k*V(x)-k*k

for s in (F(0),F(3,2),F(141)):
    x = 1+(28000-200*s)/(s*s-17560)
    y = 100+s*(x-1)
    assert x and y*y==Q(20,x)
    assert (V(x)+20)**2+y*y==P(x)
    T,D,J = V(x)/(20*x),2*x,y/20
    assert J*J==11*D*D-T*D-1

charts = [(a-180,isqrt(50000-a*a)) for a in range(-223,224)
          if a*a+isqrt(50000-a*a)**2==50000]
assert charts == [
    (-400,40),(-380,100),(-344,152),(-332,164),
    (-280,200),(-220,220),(-140,220),(-80,200),
    (-28,164),(-16,152),(20,100),(40,40),
]
for k,b in charts:
    assert Q(k,1)==b*b
    a,c,d = 17600-2*k,-356*k,-2*k-k*k
    assert a and c*c-4*a*d

for k,_ in charts:
    p,r,point = (79,31,(9,51)) if k==-140 else (53,12,(19,33))
    assert all(p%d for d in range(2,isqrt(p)+1))
    assert (r*r-250)%p==0
    assert pell(2*S,p)==(1,0) and pell(2*E,p)==point
    x,y = point
    values = tuple(Q(k,(x+sign*r*y)%p)%p for sign in (1,-1))
    assert any(pow(z,(p-1)//2,p)==p-1 for z in values)
    print(k,p,values)
print("degree-two cover control and all 12 integer anchors checked")