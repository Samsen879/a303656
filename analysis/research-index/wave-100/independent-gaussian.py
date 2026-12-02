from fractions import Fraction as F
from hashlib import sha256
from itertools import product
from math import gcd, isqrt, lcm

def multiply(x,y):
    return x[0]*y[0]-x[1]*y[1], x[0]*y[1]+x[1]*y[0]

def norm(z):
    return z[0]**2+z[1]**2

def conjugate(z):
    return z[0],-z[1]

def descent(w,C):
    d = lcm(*(a.denominator for a in w))
    z = tuple(int(d*a) for a in w)
    assert gcd(*z,d)==1 and norm(z)==C*d*d
    a,b = z,(d*d,0)
    while b!=(0,0):
        q = tuple(round(F(c,norm(b))) for c in multiply(a,conjugate(b)))
        v = multiply(q,b)
        a,b = b,tuple(x-y for x,y in zip(a,v))
        assert norm(b)<norm(a)
    assert norm(a)==d*d
    coords = tuple(F(c,norm(a)) for c in multiply(z,conjugate(a)))
    assert all(y.denominator==1 for y in coords) and norm(coords)==C
    return coords,d

def quartic_quotient(u,C,Y,B):
    X = Y*Y+u*u+1
    assert X*X-(C-u*u)*B*B==4*C
    w = multiply((X,u*B),conjugate((B,2)))
    return tuple(v/(B*B+4) for v in w)

w = quartic_quotient(4,45,F(19,5),F(132,25))
assert w==(F(1914,293),F(447,293))
coords,d = descent(w,45)
assert d==293 and sorted(map(abs,coords))==[3,6]
assert all(v%3==0 for v in coords)
n = 0
for x,y,s,t in product(range(-4,5),range(-4,5),range(1,8),range(-7,8)):
    if not (x or y):
        continue
    rot = tuple(F(k,s*s+t*t) for k in multiply((s,t),(s,t)))
    descent(multiply(rot,(x,y)),x*x+y*y)
    n += 1
print("Gaussian descent controls",n,"rational rotations, quotient denominator",d)

num = 3**540+5**270+7986363-3**113-5**200
assert num%(441*39929)==0
C = num//(441*39929)
u = 2370
M,a = C-u*u,u*u+1
assert C.bit_length()==832 and gcd(C,u*a)==1 and gcd(M,2*u*(u-1))==1
root = pow(2,(M-1)//4,M)
assert (root*root)%M == M-1
Y = (u-1)*root%M
X = (Y*Y+a)%M
assert X==2*u and (X*X-4*C)%M==0 and gcd(4*Y*X,M)==1
def right(Y):
    return F((Y*Y+a)**2-4*C,M)
def mod(r,q):
    return r.numerator*pow(r.denominator,-1,q)%q
assert mod(right(0),8)==mod(right(0),3)==mod(right(2),5)==1
assert right(C)>0 and M>0

def prime(p):
    return p>=2 and all(p%q for q in range(2,isqrt(p)+1))

def valuation(n,p):
    total = 0
    while n%p==0:
        total+=1
        n//=p
    return total

def smooth_control(p):
    squares = {x*x%p:x for x in range(p)}
    if M%p==0:
        assert ((Y*Y+a)**2-4*C)%p==0 and 4*Y*(Y*Y+a)%p
        return "M"
    f = a*a-4*C
    if C%p==0 and p%4==3:
        e = valuation(C,p)
        return ("inert-C",p,e,pow(-a%p,(p-1)//2,p)==1)
    for y in range(p):
        x = (y*y+a)%p
        b2 = (x*x-4*C)*pow(M,-1,p)%p
        if b2 in squares and (b2 or 4*y*x%p):
            break
    else:
        raise AssertionError(("missing smooth control",p))
    if C%p==0:
        assert p%4==1 and f*pow(M,-1,p)%p in squares
        return "split-C"
    return "singular-F" if f%p==0 else "smooth-genus-one"

# This finite panel is solely a local sanity check. General support is proved algebraically.
from collections import Counter
counts = Counter(smooth_control(p) for p in range(7,1000) if prime(p))
assert not any(isinstance(k,tuple) for k in counts)
assert C%3 and C%5 and C%2
assert 19**2+38**2==1805 and valuation(1805,19)==2 and pow(-17%19,9,19)==18
assert 21%3==0 and 21%9!=0
assert valuation(45,3)==2 and -17%3==1
print("Literal C SHA256",sha256(str(C).encode()).hexdigest(),"local finite spot checks",
      sorted(counts.items()))
