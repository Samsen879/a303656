from fractions import Fraction as F
from math import gcd,isqrt,prod
from itertools import product
M=216*13**2
def prime(p):return p>=2 and all(p%i for i in range(2,isqrt(p)+1))
def eg(a,b):
    if not b:return 1,0
    v,u=eg(b,a%b)
    return u,v-(a//b)*u
p=[12049]+[p for p in range(17,230) if prime(p)]
assert all(prime(r) for r in p) and len(p)==len(set(p))
q=prod(p)
assert q%M==1
lo,hi=0,q
while hi-lo>1:
    mid=(lo+hi)//2
    if 4*mid**12<=q:lo=mid
    else:hi=mid
n=lo; X=27*n**30; H=9*n**20
c0=1+M*((7*q-1)*pow(M,-1,25)%25)
base=(3*q+4)//5
c=base+(c0-base)%(25*M)
while gcd(c,q)>1:c+=25*M
Q=c*c+q*q
assert 2*c>=q and 4*c<=3*q and Q%25==0 and gcd(Q,M)>1 and gcd(c,Q)==1
u,v=eg(c,q)
assert u*c+v*q==1
for (alpha,a0,b0),sgn in product(((73,223,199),(181,61,37)),(-1,1)):
    bs=b0+M*((-24*pow(c,-1,q)-b0)*pow(M,-1,q)%q)
    base=sgn*7*n**15
    b=base+(bs-base)%(M*q)
    a=(24+b*c)//q
    assert a*q-b*c==24 and (a-a0)%M==0 and (b-b0)%M==0
    D=a*c+b*q
    Dstar=(u*(Q*a0-24*q)+v*(Q*b0+24*c))%(M*Q)
    assert (D-Dstar)%(M*Q)==0 and (D+24*q*pow(c,-1,Q))%Q==0
    f=(a-q)**2+(b+c)**2
    assert f%4==0 and f%13==0 and f%169!=0 and (f+96)%13!=0
    m=f//4
    def sq(z):return Q*(4*z+48-Q)-24**2
    assert sgn*D>0 and D*D==sq(m)
    assert m%216==alpha and X<=3*(m-H) and m<=X and sq(m-H)<D*D<sq(m+H)
def gram(beta,Fh):
    return max(beta,5*beta/2-(Fh+F(1,2))/2,3*beta-F(1,2)-max(0,Fh+beta-F(1,2))/4)
assert gram(F(2,5),F(1,4))==F(53,80)
assert F(2,3)-gram(F(39,100),F(39,100)-F(1,6))==F(1,40)
print("Four original squarefree-q, composite-Q endpoint fixtures passed.")
print("The full MQ/address congruence and both exact RMS exponent controls passed.")

