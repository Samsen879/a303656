from fractions import Fraction as F
from math import isqrt, lcm

def req(ok):
    if not ok:
        raise ArithmeticError("invalid norm certificate")

def nonsquare(d):
    return d>0 and (isqrt(d.numerator)**2!=d.numerator or isqrt(d.denominator)**2!=d.denominator)

def forward(A,m,D,W,R,S):
    A,m,D,W,R,S=map(F,(A,m,D,W,R,S))
    req(nonsquare(D) and m and A*A+4*D==m*m*W and R*R-D*S*S==W)
    q=m*R-A
    req(q!=0)
    x,y=(A*R-m*W)/q,2*D*S/q
    req(x*x+y*y==W)
    return x,y

def backward(A,m,D,W,x,y):
    A,m,D,W,x,y=map(F,(A,m,D,W,x,y))
    req(nonsquare(D) and m and A*A+4*D==m*m*W and x*x+y*y==W)
    q=A-m*x
    req(q!=0)
    R,S=(m*W-A*x)/q,2*y/q
    req(R*R-D*S*S==W)
    return R,S

def norm(z):
    return z[0]*z[0]+z[1]*z[1]

def conj(z):
    return z[0],-z[1]

def mul(z,w):
    return z[0]*w[0]-z[1]*w[1],z[0]*w[1]+z[1]*w[0]

def gaussian_gcd(z,w):
    while w!=(0,0):
        a,b=mul(z,conj(w))
        q=(round(F(a,norm(w))),round(F(b,norm(w))))
        x,y=mul(q,w)
        r=z[0]-x,z[1]-y
        req(norm(r)<norm(w))
        z,w=w,r
    return z

def clear(x,y,W):
    x,y=F(x),F(y)
    req(type(W) is int and W>=0 and x*x+y*y==W)
    if not W:
        return 0,0
    d=lcm(x.denominator,y.denominator)
    alpha=int(d*x),int(d*y)
    g=gaussian_gcd(alpha,(d,0))
    n=mul(alpha,mul(conj(g),conj(g)))
    den=d*norm(g)
    req(all(i%den==0 for i in n))
    z=tuple(i//den for i in n)
    req(norm(z)==W)
    return z

for A,m,D,W,R,S in [(9,5,11,5,4,1),(1,1,3,13,4,1),(3,7,10,1,1,0)]:
    A,m,D,W,R,S=map(F,(A,m,D,W,R,S))
    x,y=forward(A,m,D,W,R,S)
    req(backward(A,m,D,W,x,y)==(R,S))
    req(norm(clear(x,y,int(W)))==W)

req(norm(clear(F(3,5),F(4,5),1))==1)
req(clear(F(0),F(0),0)==(0,0))
req(norm(mul((1,2),clear(F(1),F(2),5)))==25)
for k in range(-20,21):
    c,s=F(1-k*k,1+k*k), F(2*k,1+k*k)
    x,y=c-2*s,s+2*c
    R,S=backward(9,5,11,5,x,y)
    req(forward(9,5,11,5,R,S)==(x,y))
    req(norm(clear(x,y,5))==5)
try:
    forward(*map(F,(1,1,3,13,5,1)))
except ArithmeticError:
    pass
else:
    raise AssertionError("false norm witness accepted")
print("PASS exact inverse norms, Gaussian gcd, distinct model and negative control")
