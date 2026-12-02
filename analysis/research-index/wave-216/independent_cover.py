"""Compute extension norms and Gaussian gcds independently."""
from fractions import Fraction
from math import gcd,isqrt
from sympy import Symbol,expand,factorint

x,z,T=Symbol("x"),Symbol("z"),Symbol("T")
W=100*z**4+36*z*z+5
assert expand((x*x+44)**2+1100-625*W).subs(x**2,1+250*z*z).expand()==0
assert expand((10*z*z+1)**2+4*(4*z*z+1)-W)==0
assert expand(250*T*T*(1+4*(T-T**-1)**2/1000))==T**4+248*T*T+1
values=(44**2+100*11,45**2+100*11)
assert values==(3036,3125)
classes=[int(n) for n in (values[0],values[1],values[0]*values[1])]
for n in classes:
    assert isqrt(n)**2!=n and isqrt(10*n)**2!=10*n
    print("norm squarefree class", n, factorint(n))
assert {i*i%5 for i in range(5)}=={0,1,4}
assert (4*3**2+1)%5==2

def norm(a):
    return a[0]**2+a[1]**2

def remainder(a,b):
    x,y=a
    u,v=b
    n=norm(b)
    c=round(Fraction(x*u+y*v,n))
    d=round(Fraction(y*u-x*v,n))
    return x-c*u+d*v,y-c*v-d*u

def gaussian_gcd(a,b):
    while norm(b):
        a,b=b,remainder(a,b)
    return a

count=0
for c in range(1,26):
    for a in range(46):
        for b in range(a,46):
            if gcd(a,b,c)!=1: continue
            H,r=divmod(a*a+b*b,c*c)
            if r or not H: continue
            assert norm(gaussian_gcd((a,b),(H,0)))==H
            count+=1
assert count>500
print("primitive rational Gaussian controls",count)
