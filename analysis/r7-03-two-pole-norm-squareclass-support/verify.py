from fractions import Fraction as F
from math import gcd
def mul(a,b):return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]
def norm(a):return a[0]**2+a[1]**2
def inverse(a):return F(a[0])/norm(a),-F(a[1])/norm(a)
def valuation(a,p):
    a=F(a)
    assert a
    b,c,r=a.numerator,a.denominator,0
    while b%p==0:b//=p;r+=1
    while c%p==0:c//=p;r-=1
    return r
def expr(t):
    x=mul(t,t)
    y=inverse(x)
    return -(x[0]+y[0]),-(x[1]+y[1])
for n in (1,2,3,4,5,8):
    for p,t,depth in [(5,(5**n,0),2*n),(3,(3**n,0),2*n)]:
        c,y=expr(t)
        assert y==0 and valuation(c,p)==-2*n and valuation(norm(t),p)==depth
    q=(F(1),F(0)); w=mul((2,1),inverse((2,-1)))
    for j in range(n):q=mul(q,w)
    c,y=expr(q)
    assert y==0 and norm(q)==1 and valuation(c,5)==-2*n
assert expr((2,1))[1]!=0
print("PASS: same and opposite split directions, inert depths, and unequal pole mismatch.")
