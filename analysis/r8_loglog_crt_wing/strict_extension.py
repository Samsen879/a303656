"""Exact logarithm interval and ordered prime check for a native wider-wing row."""
from fractions import Fraction as Q
from math import isqrt

def logunit(y,n=40):
    assert 1<=y<=2
    z=(y-1)/(y+1)
    lo=sum(2*z**(2*j+1)/(2*j+1) for j in range(n))
    return lo,lo+2*z**(2*n+1)/((2*n+1)*(1-z*z))

L2=logunit(Q(2))
def log_interval(x):
    y=Q(x)
    k=0
    while y>=2:
        k+=1
        y/=2
    a,b=logunit(y)
    return a+k*L2[0], b+k*L2[1]

def prime(x):
    return x>=2 and all(x%d for d in range(2,isqrt(x)+1))
def exact_order(g,p,e,orders):
    assert all(prime(q) for q in orders)
    r=e
    for q in orders:
        while r%q==0:r//=q
    return r==1 and pow(g,e,p)==1 and all(pow(g,e//q,p)!=1 for q in orders)

ell,p=4099,69920743
assert prime(ell) and prime(p) and p%4==3
a,b=34960371,11653457
assert p-1==2*a and a==3*2843*ell and b==2843*ell
assert exact_order(9,p,a,(3,2843,ell))
assert exact_order(pow(5,18,p),p,b,(2843,ell))
A0,A1=log_interval(ell)
ll,_=log_interval(A0)
assert ell*ell*A1/2 < p < ell*ell*(A0+ll-2)/2
print("PASS strict new native row:",p,"largest order-prime",ell,"orders",a,b)
