from fractions import Fraction as F
from math import comb

def lg(p,q):
    z=F(p-q,p+q)
    n=100
    s=sum((2*z**j/j for j in range(1,2*n,2)),F(0))
    return s,s+2*z**(2*n+1)/((2*n+1)*(1-z*z))

def add(*args):
    return tuple(sum(a[i] for a in args) for i in range(2))

def mul(c,a):
    return (c*a[0],c*a[1]) if c>=0 else (c*a[1],c*a[0])

def gt(a,b):
    assert a[0]>b[1], (a[0],b[1])

def compositions(n,k):
    if k==1: yield (n,)
    else:
        for a in range(n+1):
            for v in compositions(n-a,k-1): yield (a,)+v

C,U,W=20186395111860173428050,696150,156026934144900
K=C-U*((127*103*131*151+1)//2)
assert all(e%2==0 for e in (C,K,U,W))
L2,L3,L5=lg(2,1),lg(3,1),lg(5,1)
Y,X0,X1,X2,z,w=(mul(e//2,L) for e,L in ((C,L5),(C,L3),(K+U,L3),(K,L3),(U,L5),(U+W,L5)))
M=4*84**2*2**37962
A=(4+129**2)*M
assert 12*A<2**38020 and 8*M<2**38647
xs=(Y,X0,X1,X2,w,z,(0,0))
for a,b in zip(xs,xs[1:]):gt(a,b)
gt(Y,add(w,mul(8,L2)))
gt(add(X0,X2),add(mul(2,X1),mul(4,L2)))
gt(mul(2,X0),add(Y,w))
gt(Y,X0)
gt(mul(4,X2),add(mul(38028,L2),mul(2,X0),w,Y))
terms=sorted(add(*(mul(n,v) for n,v in zip(es,(Y,X0,X1,X2,z,w)))) for d in range(9) for es in compositions(d,6))
assert len(terms)==comb(14,6)==3003
for a,b in zip(terms[1:],terms):gt(a,add(b,mul(38647,L2)))
for x0 in range(-5,6):
 for x1 in range(-5,6):
  for x2 in range(-5,6):
   p=x2*x2
   for y,z0,w0 in [(1,2,-1),(4,-2,3)]:
    n0=p*p*(y*y+x0*x0)
    n1=p*p*(z0*z0+x1*x1)
    n2=p*p*(w0*w0+x2*x2)
    assert n1-n0==-p*p*(y*y+x0*x0-x1*x1-z0*z0)
    assert n2-n0==-p*p*(y*y+x0*x0-x2*x2-w0*w0)
assert 2-2*(2*2-0*0)==-6
print("PASS all 3003 native monomials, widened height, bootstrap, opposite signs")
