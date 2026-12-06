from fractions import Fraction as F
from itertools import combinations_with_replacement as cw

C,U,W=20186395111860173428050,696150,156026934144900
K=C-U*(127*103*131*151+1)//2
B,D=18981,19315
assert all(x%2==0 for x in (C,K,U,W))
assert C-K-U>=2 and 2*(U+W)<C-1 and C-U-W>=16
assert 4*128**2<5**16
gap=38647
assert 4*84**2*2**(2*B)+4*129**2*2**(2*D)<2**gap
assert 8*4*84**2*2**(2*B)<2**gap
assert 84*2**B<2**(gap-1)
assert 2*4*28**2*2**(2*B)<2**39000
assert 16*84**2<2**17 and B+9<D
assert 60000<340000<U//2

def logbounds(n):
    x=F(n-1,n+1)
    lo=sum(2*x**(2*j+1)/(2*j+1) for j in range(128))
    return lo,lo+2*x**257/(257*(1-x*x))

_,u2=logbounds(2)
l3,u3=logbounds(3)
l5,u5=logbounds(5)
assert (3*K//2)*l3-C*u5>(10**21+3)*u2
assert (3*K//2)*l3>(C+U//2)*u5
assert (C//2)*l3>((U+W)//2)*u5
assert (C//2)*u3+((U+W)//2)*u5<(C//2)*l5

es=((0,0),(C//2,0),(0,C//2),((K+U)//2,0),
    (0,U//2),(K//2,0),(0,(U+W)//2))
terms=[]
for row in cw(range(7),8):
    a,b=(sum(es[i][j] for i in row) for j in (0,1))
    terms.append((a*l3+b*l5,a*u3+b*u5))
terms.sort()
assert len(terms)==3003
assert min(y[0]-x[1] for x,y in zip(terms,terms[1:]))>gap*u2

def dot(a,b):
    return sum(x*y for x,y in zip(a,b))

c,u,v=12,(-3,3),(2,0)
Ds=((-24,-12),(-24,12),(12,24))
for i in (1,2):
    d=tuple(x-y for x,y in zip(Ds[i],Ds[0]))
    assert (2*dot(u,d),2*dot(v,d))==((c*c,0) if i==1 else (0,c*c))
    assert dot(Ds[i],Ds[i])==dot(Ds[0],Ds[0])

def check(h2):
    X0,Y,Y1=3,5,5
    labels=(3**2+5**2,1+5**2,h2)
    T=Y+Y1
    a,b=(labels[0]-h for h in labels[1:])
    shifted=Y*Y*(X0-3)
    assert shifted==0
    coords=[(F(T*(u[0]*a+v[0]*b+d[0])+shifted,c*T),
             F(T*(u[1]*a+v[1]*b+d[1]),c*T)) for d in Ds]
    ns=[h+dot(z,z) for h,z in zip(labels,coords)]
    assert ns[0]==ns[1]==ns[2] and labels[0]<ns[0]<=2*labels[0]
    return coords,ns[0]

z,n=check(3**2+1)
assert z==[(0,1),(0,3),(3,4)] and n==35
assert check(1+1)[1]==F(331,9)
print("PASS cubic",len(terms),gap,n,check(1+1)[1])
