from fractions import Fraction as Q
from itertools import product

def balanced_root5(E, g):
    roots = [x for x in range(1, 5) if (x*x-E)%5 == 0]
    if not roots:
        return None
    x,m = roots[0],5
    while m < g:
        m = min(m*m,g)
        x = (x-(x*x-E)*pow(2*x,-1,m))%m
        assert (x*x-E)%m == 0
    return min(x,g-x)

def test(s,d,T,g,Nmax,rs,mu,marks):
    A = 1+s*s
    assert s%2==0 and T%2==1
    C = (T-A)//2
    E,R = C*C-A*d,A*Nmax
    assert 4*R<g*g and all(r*r*g*g>R for r in rs)
    lens = [r for r in rs if (E+r*r*g*g)**2<=4*r*r*g*g*R]
    w = balanced_root5(E*pow(mu,-2,g)%g,g)
    hits = []
    if w is None or (mu*w)**2>R:
        return lens,w,hits
    for r,sp,su in product(lens,(-1,1),(-1,1)):
        p,u = sp*r*g,su*mu*w
        v,rem = divmod(u*u-E-p*p,2*p)
        if rem or v%mu or not 0<u*u+v*v<=R:
            continue
        k,e1 = divmod(u+s*p-C,A)
        V,e2 = divmod(v+s*u,A)
        if e1 or e2 or V%5==0:
            continue
        q,Y,X = p+2*V,p+V-k*s,u-s*V-k
        N = (X+k)**2+V*V
        assert d+k*T+k*(k-1)*A==p*q
        assert X*X+Y*Y==d+N and A*N==u*u+v*v
        assert (X+1)**2+(Y+s)**2-X*X-Y*Y==T
        if all(N%m==a for m,a in marks):
            hits.append((p,q,k,X,Y,V,N))
    return lens,w,hits

H,h1,h2 = 3**7+5**7,3**3+5**5,3**2+5**2
d,T = (H-h1)//2,(h1-h2)//2
g = 125
Nmax = g*g*d//(16*T*T)
good = test(4,d,T,g,Nmax,(2,12),1,())
bad = test(4,d,T,g,1,(2,12),1,())
assert Nmax==15 and good==([2],9,[(250,254,14,-13,196,2,5)])
assert H+2*good[2][0][-1]==80322
assert bad==([2],9,[])

rs = (2,12,14,22,46,104)
assert Q(511,4000)<Q(13,100)
assert all(a*a+Q(26,100)*a<b*b-Q(26,100)*b
           for a,b in zip(rs,rs[1:]))
print(good,bad)
