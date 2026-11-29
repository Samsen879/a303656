from verify_nine import R,M
from math import gcd,isqrt
from fractions import Fraction
from itertools import product

def mul(a,b,q):
    # First row of the matrix of multiplication by a+b sqrt(250).
    return ((a[0]*b[0]+250*a[1]*b[1])%q,(a[1]*b[0]+a[0]*b[1])%q)
def power(a,n,q):
    b=(1,0)
    while n:
        if n&1:
            b=mul(b,a,q)
        a=mul(a,a,q)
        n//=2
    return b
beta=(39480499,2496966)
def target(y,w,q):
    z=2*y*w%q
    return (500*z**4+180*z*z+9)%q

p,d=10374487,76283
q=p*p
assert p%4==3 and all(p%j for j in range(2,isqrt(p)+1))
assert gcd(p*d,79*41)==1
start=power(beta,R,q)
step=power(beta,M,q)
assert power(step,d,q)!=(1,0) and power(step,p*d,q)==(1,0)
state=tuple(x%p for x in start)
hits=[]
for k in range(d):
    assert k==0 or state!=tuple(x%p for x in start)
    if target(*state,p)==0:
        hits.append(k)
    state=mul(state,step,p)
assert state==tuple(x%p for x in start) and hits==[47]
v0,v1=[target(*power(beta,R+k*M,q),q) for k in (47,47+d)]
assert power(beta,R+47*M,q)==(35853179299281,98835624915181)
assert v0==p*4951186 and (v1-v0)//p%p==2628955
assert -(v0//p)*pow(2628955,-1,p)%p==7403077
assert Fraction(39,3280)*(1-Fraction(p,d*(p+1)))==Fraction(30864081051063,2595782383381120)
print('Actual k=47 fails offset 9; exact third-prime gate passes replay')
