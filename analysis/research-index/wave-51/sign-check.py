from fractions import Fraction as F
from itertools import combinations_with_replacement
from math import comb


def log_interval(p,q):
    x=F(p-q,p+q)
    pieces=72
    lo=sum(2*x**(2*j+1)/(2*j+1) for j in range(pieces))
    hi=lo+2*x**(2*pieces+1)/((2*pieces+1)*(1-x*x))
    scale=10**62
    return lo*scale//1,-(-hi*scale//1)


def add(*parts):
    return sum(a for a,_ in parts),sum(b for _,b in parts)


def mul(n,u):
    return n*u[0],n*u[1]


L2=log_interval(2,1)
L3=add(L2,log_interval(3,2))
L5=add(mul(2,L2),log_interval(5,4))
C=20186395111860173428050
U=696150
W=156026934144900
K=C-U*((127*103*131*151+1)//2)
assert all(x%2==0 for x in (C,U,W,K))
Y,X0,X1,X2,z,w=(mul(n//2,t) for n,t in
               ((C,L5),(C,L3),(K+U,L3),(K,L3),(U,L5),(U+W,L5)))
for low,high in zip((Y,X0,X1,X2,w,z),(X0,X1,X2,w,z,(0,0))):
    assert low[0]>high[1]
bank=((0,0),Y,X0,X1,X2,z,w)
literals=sorted(add(*(bank[i] for i in token))
                for token in combinations_with_replacement(range(7),8))
assert len(literals)==comb(14,6)==3003
assert min(z[0]-y[1] for y,z in zip(literals,literals[1:]))>38647*L2[1]
M=4*84**2*2**37962
A=(4+129**2)*M
assert 12*A<2**38020 and 8*M<2**38647
for left,right in ((Y,add(w,mul(8,L2))),
                   (add(X0,X2),add(mul(2,X1),mul(4,L2))),
                   (mul(2,X0),add(Y,w)),
                   (mul(4,X2),add(mul(38028,L2),mul(2,X0),w,Y))):
    assert left[0]>right[1]
print("independently directed: 3003 separated literals and four widened comparisons")

# Sparse polynomials in (Y,X0,X1,X2,z,w), exact coefficient identity.
zero=(0,)*6
def variable(j):
    return {tuple(int(i==j) for i in range(6)):1}
def combine(A,B,sign=1):
    out=dict(A)
    for a,b in B.items():
        out[a]=out.get(a,0)+sign*b
    return {e:v for e,v in out.items() if v}
def multiply(A,B):
    out={}
    for a,c in A.items():
        for b,d in B.items():
            e=tuple(x+y for x,y in zip(a,b))
            out[e]=out.get(e,0)+c*d
    return {e:v for e,v in out.items() if v}
def square(A):
    return multiply(A,A)
def negative(A):
    return {e:-v for e,v in A.items()}
q0,x0,x1,x2,l1,l2=(variable(j) for j in range(6))
p=square(x2)
def gaussian_norm(r,i):
    return combine(square(r),square(i))
anchor=gaussian_norm(multiply(p,q0),multiply(p,x0))
for hiX,hiL in ((x1,l1),(x2,l2)):
    h=gaussian_norm(hiX,hiL)
    N=gaussian_norm(multiply(p,hiL),multiply(p,hiX))
    D=combine(gaussian_norm(q0,x0),h,-1)
    assert combine(N,anchor,-1)==multiply(negative(square(p)),D)

# Positive control: D=2p^2, early difference correct but anchor requires -6.
Q=(1,1)
def norm(z):
    return sum(x*x for x in z)
p=1
A1=(-p,p)
A2=(0,0)
assert norm(A1)-norm(A2)==norm(Q)*(1*1-0*0)
assert sum(a*b for a,b in zip(Q,A1))==sum(a*b for a,b in zip(Q,A2))==0
assert norm(A1)-norm(Q)*(2**2-0**2)==-6
print("formal negative norm identity and positive early-only control with anchor norm -6")
