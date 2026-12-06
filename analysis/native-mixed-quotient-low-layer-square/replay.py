from fractions import Fraction as F
from itertools import combinations_with_replacement as cw
from math import isqrt

C,U,W=20186395111860173428050,696150,156026934144900
K=C-U*(127*103*131*151+1)//2
a,b=U//2,(U+W)//2
B,gap=18981,38647
M=4*84**2*2**(2*B)
assert all(n%2==0 for n in (C,K,U,W))
assert C-K-U>=2 and C-U-W>=16 and b-a>=3
assert 4*128**2<5**16
assert 8*M<2**gap and (4+129**2)*M<2**gap
assert 100*M*M<2**a
assert 84*2**B<2**(gap-1)
assert 60000<340000<a

def logs(n):
    x=F(n-1,n+1)
    s=sum(2*x**(2*j+1)/(2*j+1) for j in range(128))
    return s,s+2*x**257/(257*(1-x*x))

_,u2=logs(2)
l3,u3=logs(3)
l5,u5=logs(5)
assert (C//2)*l3>b*u5
assert (3*K//2)*l3>(C+b)*u5
assert (C//2)*u3+3*b*u5+(2*B+22)*u2<(C//2)*l5

es=((0,0),(C//2,0),(0,C//2),((K+U)//2,0),
    (0,a),(K//2,0),(0,b))
terms=[]
for row in cw(range(7),8):
    x,y=(sum(es[i][j] for i in row) for j in (0,1))
    terms.append((x*l3+y*l5,x*u3+y*u5))
terms.sort()
assert len(terms)==3003
assert min(y[0]-x[1] for x,y in zip(terms,terms[1:]))>gap*u2

def dot(x,y):
    return sum(a*b for a,b in zip(x,y))

c0=30
u,v=(-75,75),(50,0)
D=((-31,72),(-31,78),(-22,81))
for i in (1,2):
    d=tuple(x-y for x,y in zip(D[i],D[0]))
    assert (2*dot(u,d),2*dot(v,d))==((c0*c0,0) if i==1 else (0,c0*c0))
    assert dot(D[i],D[i])-dot(D[0],D[0])==c0*c0
assert u!=(0,0)  # Nonzero X1^2 Y1 coefficient modulo T.

def check(h2):
    Y=Y1=5
    T=Y+Y1
    hs=(3**2+5**2,1+5**2,h2)
    c=c0*Y1
    A,B=(hs[0]-h-T*T for h in hs[1:])
    fs=[tuple(Y1*(x*A+y*B+z*T*T) for x,y,z in zip(u,v,w)) for w in D]
    zs=[tuple(F(x,c*T) for x in w) for w in fs]
    ns=[h+dot(z,z) for h,z in zip(hs,zs)]
    assert ns[0]==ns[1]==ns[2] and hs[0]<ns[0]<=2*hs[0]
    return zs,ns[0]

z,n=check(3**2+1)
assert z==[(0,1),(0,3),(3,4)] and n==35
assert check(1+1)[1]==F(331,9)

y=5**9
for m in range(1,6):
    for t in range(-8,9):
        for lam in range(-8,1):
            val=m*m*y*y+t*y+lam
            if val==isqrt(val)**2:
                assert t==lam==0 and isqrt(val)==m*y

print("PASS layer",len(terms),gap,n,check(1+1)[1])
