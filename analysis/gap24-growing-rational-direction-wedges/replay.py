from fractions import Fraction as F
from itertools import product
from math import gcd
M=216*13**2
n=M; X=27*n**300; H=9*n**200; s=n**3
def det(x,y): return x[0]*y[1]-x[1]*y[0]
def dot(x,y): return sum(a*b for a,b in zip(x,y))
def comb(c,x,d,y): return tuple(c*a+d*b for a,b in zip(x,y))
charts=(((1,2),(s,2*s+1),4),((2,3),(2*s+1,3*s+2),2))
for (v,u,scale),(alpha,seed),sgn in product(charts,((73,(2403,1437)),(181,(63,33))),(-1,1)):
    assert det(v,u)==1 and F(1,3)<=F(*u)<=F(2,3)
    r0=(5,3)
    assert det(seed,r0)==24
    t0,w0=det(r0,u)%M,det(v,r0)%M
    ell,bs=det(seed,u)%M,det(v,seed)%M
    t=n**108+(t0-n**108)%M
    w=n**132+(w0-n**132)%M
    while gcd(t,w)>1: w+=M
    r=comb(t,v,w,u)
    Q=dot(r,r)
    assert gcd(*r)==1 and det(r,u)==t
    R2=dot(u,u); lam=F(dot(v,u),R2)
    assert abs(lam)<=F(1,2)
    assert Q==R2*(w+lam*t)**2+F(t*t,R2)
    assert (24-w*ell+t*bs)%M==0
    D=(24-w*ell+t*bs)//M
    y=(-D*pow(t,-1,w))%w
    b0=bs+M*y
    base=sgn*scale*n**147
    b=base+(b0-base)%(M*w)
    assert (24+t*b)%w==0
    ell_actual=(24+t*b)//w
    A=comb(ell_actual,v,b,u)
    assert det(A,r)==24 and (ell_actual-ell)%M==0
    lhs=(-F(24*dot(v,r),Q)-b0)/(M*w)
    rhs=F(24*dot(u,r),M*t*Q)-F(ell,M*t)-F(D*pow(w,-1,t),t)
    assert (lhs-rhs).denominator==1
    f=(A[0]-r[1])**2+(A[1]+r[0])**2
    assert f%4==0 and f%13==0 and f%169!=0 and (f+96)%13!=0
    m=f//4
    assert m%216==alpha and X<=3*(m-H) and m<=X
    z=b*Q+24*dot(v,r)
    def sq(level): return w*w*(Q*(4*level+48-Q)-24**2)
    assert sgn*z>0 and z*z==sq(m)
    assert sq(m-H)<z*z<sq(m+H)
B,L,R,Y,W=F(9,20),F(9,25),F(1,100),F(1,2),F(1,6)
K=B-(2*R+L+Y)/3
T=K+Y-B
costs=(W+L-R,B-R+L-K,B-R+(L-T)/2,3*L/2+T/2)
assert max(costs)+2*R==F(199,300)
assert 2*R+L-R-B==-F(2,25)
assert (B-R+L-K)+2*(3*L/2+T/2)==4*L+Y-R
print("Eight genuine rational-direction endpoint and reciprocity fixtures passed.")
print("The growing-direction budget, pair balance and angular measure matched exactly.")

