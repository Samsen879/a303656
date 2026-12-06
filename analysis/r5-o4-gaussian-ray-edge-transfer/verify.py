from fractions import Fraction as F
from math import isqrt

def mul(A,B):
    a,b,c,d=A
    e,f,g,h=B
    return a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h

def det(A):
    a,b,c,d=A
    return a*d-b*c

def adj(A):
    a,b,c,d=A
    return d,-b,-c,a

def div(A,n):
    assert all(x%n==0 for x in A)
    return tuple(x//n for x in A)

def U(x): return 1,x,0,1
def L(x): return 1,0,x,1
def mod(A,n): return tuple(x%n for x in A)

I = (1,0,0,1)
K = 1080
a,b = -129599,155520
p = a*a+b*b
assert p == 40982371201
assert all(p%d for d in range(2,isqrt(p)+1))
assert (a-1)%(24*K)==b%(24*K)==0
x = K*pow(K,-1,p)
J = mul(mul(U(x),L(-x)),U(x))
W = mul(J,(p,0,0,1))
assert det(W)==p and mod(W,K)==I
assert mod(W,p)==(0,1,0,0)
W2 = div(mul(W,W),p)
assert det(W2)==1 and mod(W2,K)==I and W2[2]%p==0

def slope(x,y):
    return y*pow(x,-1,p)%p if x%p else p

anchors = [I] + [(u,h,0,24//u) for u in range(1,25)
                 if 24%u==0 for h in range(24//u)]
for Z,alpha,m,(u,w,c,d) in (
    (97406569,73,97416721,(3735,9136,612,9851)),
    (94989637,181,95014261,(494,9735,941,9702)),
):
    assert Z<m<=Z+215444 and m%216==alpha
    assert u*u+w*w==m and c*c+d*d==m+24
    A = (c+u,d+w,w-d,c-u)
    assert det(A)==24
    anchors.append(A)

r = a*pow(b,-1,p)%p
assert (r*r+1)%p==0
for A in anchors:
    two,reverse = set(),set()
    for sign in (-1,1):
        R = a,-sign*b,sign*b,a
        B = div(mul(mul(A,R),adj(A)),det(A))
        assert det(B)==p and mod(B,K)==I
        u,v,w,z=B
        ell = slope(-v,u) if u%p or v%p else slope(-z,w)
        im = slope(u,w) if u%p or w%p else slope(v,z)
        assert ell==slope(A[0]+A[1]*sign*r,A[2]+A[3]*sign*r)
        g = J if ell==p else L(x*ell)
        gamma = div(mul(mul(W,adj(g)),adj(B)),p)
        assert det(gamma)==1 and mod(gamma,K)==I
        gi = adj(gamma)
        assert slope(gi[0],gi[2])==im and ell!=im
        two.add(ell)
        reverse.add(im)
    assert len(two)==2 and two==reverse

assert 37==6**2+1 and 37<K*K and isqrt(37)**2!=37
for theta in (F(-1,3),F(0),F(2,7)):
    assert F(1,2*(p+1))*4*(1-theta)**2/(1-theta**2) == (
        F(2,p+1)*(1-theta)/(1+theta))
print("ray prime",p,"and",len(anchors),"anchors verified")
