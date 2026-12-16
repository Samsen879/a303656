# python3 -I -B -S code/heavy_points.py
"""Saturated deletion, absence of charged jets and localized rank two."""
from fractions import Fraction as Q
from itertools import combinations,product
from math import comb,prod,gcd,lcm,log,ceil,sqrt
from pathlib import Path
from collections import Counter,defaultdict
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import fk,fac
from puncture import vp,jet,elim
C=Counter()
J=[(0,0),(1,0),(0,1)]
def rows(T,i):
    return [jet(z,i,*a) for z,d in T for a in d]
def betas(T,G,p,e,i):
    U=[jet(w,i,0,0) for w in G]
    assert elim(rows(T,i),p,U) is not None
    return [min([e]+[vp(x,p) for x in v]) for v in U]
def contact(z,w,p,e):
    return min(e,vp(z[0]-w[0],p),vp(z[1]-w[1],p))
def deletions():
    for p in (3,5,7,11):
        G=[(x,y,1) for x in (1,2) for y in (1,2)]
        for e in (1,2,3):
            for z in [(1,1,1),(1+p,1,1),(1+p**3,2,1),(1+p**2,2+p,1),(p,1,1)]:
                for l in (2,3):
                    K=[((2+p,2,1),J[:1]),((2,2+p,1),J[:2])]
                    V=K+[(z,J[:l])]; U=K+[(z,J[:1])]
                    H=betas(V,G,p,e,7); B=betas(K,G,p,e,7); F=betas(U,G,p,e,7)
                    for x,y,j,w in zip(H,B,F,G):
                        a=contact(z,w,p,e)
                        assert x>=j>=y and x-y<=l*a
                        if a in (0,e):assert x==j
                        if e==1:assert x==j
                        C["remove"]+=1; C["extra"]+=x>j
                    if e==1:C['reduced']+=1
def mul(A,B):
    return tuple(x*y for x,y in zip(A,B))
def matrix(A,B,C):
    # Powers of the scalars have been encoded by their prime coordinates.
    return [[x,y,z] for x,y,z in zip(A,B,C)]
def independent(M):
    for a,b,c in combinations(M,3):
        if sum(a[i]*(b[(i+1)%3]*c[(i+2)%3]-b[(i+2)%3]*c[(i+1)%3]) for i in range(3)):
            return True
    return False
def enc(B):
    return tuple(fac(z).get(l,0) for z in B for l in (2,3,5,7,11,13,17,19,23,29,31))
def isfree(A,B):
    M=list(zip(enc(A),enc(B)))
    return any(a*d-b*c for (a,b),(c,d) in combinations(M,2))
def rank():
    A=(9,25)
    for p in fk.primes_upto(1200):
        if p<=5 or p%4!=3:continue
        d=lcm(*fk.periods(p))
        if max(fac(d),default=1)>5:continue
        Gamma={tuple(pow(z,j,p) for z in A):j for j in range(d)}
        Bs=[B for B in product(range(1,32),repeat=2)
            if isfree(A,B) and tuple(z%p for z in B) in Gamma][:18]
        for b,c in combinations(Bs,2):
            x,y=Gamma[tuple(z%p for z in b)],Gamma[tuple(z%p for z in c)]
            if independent(matrix(enc(A),enc(b),enc(c))):
                # Exact modular row collapse. Take the whole short triple box.
                rows={tuple(q**i*r**j*s**k for q,r,s in zip(A,b,c))
                      for i,j,k in product(range(3),repeat=3)}
                assert len(rows)==27
                images={(u%p,v%p) for u,v in rows}
                expected={tuple(pow(z,i+x*j+y*k,p) for z in A)
                          for i,j,k in product(range(3),repeat=3)}
                assert images==expected
                C['independent']+=1;C['overlaps']+=len(images)<27
            else:
                E=matrix(enc(A),enc(b),enc(c))
                r,s=next((r,s) for r,s in combinations(E,2) if r[0]*s[1]!=r[1]*s[0])
                i,j,k=[r[l]*s[m]-r[m]*s[l] for l,m in [(1,2),(2,0),(0,1)]]
                assert k and (i+x*j+y*k)%d==0
                C['relation']+=1
        for v,u in product(range(-3,4),repeat=2):
            if gcd(u,v)!=1:continue
            f=pow(9,v,p)*pow(25,u,p)%p
            order=next(m for m in range(1,d+1) if pow(f,m,p)==1)
            for B in Bs:
                n=Gamma[tuple(z%p for z in B)]
                for i,j in [(0,1),(-n%order,1),(n%order,-1)]:
                    if (i+n*j)%order==0:
                        assert all((pow(a,i,p)*pow(b,j,p))**(d//order)%p==1 for a,b in zip(A,B))
                        C['projection']+=1
def lower():
    # Integral examples: Vandermonde across two sets of conjugates.
    from math import isqrt
    for n in range(2,20):
        for q in (19,23,29):
            if q<=n+1:continue
            for a in (2,3,5):
                # x^n=a, x^n=a^q, the first Eisenstein, powers preserve degree.
                v=(n**(2*n)*a**((n-1)*(q+1))*(a**q-a)**(2*n))
                assert v%q**(2*n)==0
                assert v<=(2*n)**(2*n)*a**(2*(2*n-1)*(q+1))
                C['norm']+=1
    for k in (10**8,10**10,10**20):
        r=198*log(2)+126*log(k)
        assert 35*r<.001*k
        assert .84*k+log(1000)+r<.85*k
        assert .85*k+2*r<.86*k
        assert .85*k+log(1000)+3*log(k)+r<.86*k
        assert .99*k>20*r
        C["margins"]+=5
deletions();rank();lower()
print(dict(C))

def quad():
    from math import isqrt
    for d in [3,5,9,15,25,27,45,75,81,125,135,225]:
        # Use primitive representatives with first coordinate 1 where possible.
        U=[i for i in range(d) if gcd(i,d)==1]
        P=set()
        for x in range(d):
            if gcd(x,d)==1:continue
            for y in range(d):
                if gcd(x,y,d)==1:
                    P.add(min((a*x%d,a*y%d) for a in U))
        P.update((1,y) for y in range(d))
        assert len(P)==d*prod(1+Q(1,p) for p in fac(d))
        for a,b,c in product(range(-2,3),repeat=3):
            if a==b==c==0: continue
            h=b*b-4*a*c
            roots=[(x,y) for x,y in P if (a*x*x+b*x*y+c*y*y)%d==0]
            if h:
                assert len(roots)**2<=16*abs(h)
                C["nonsquare"]+=1
            else:
                for u,v,t in product(range(-2,3),repeat=3):
                    if gcd(u,v)==1 and (t*u*u,2*t*u*v,t*v*v)==(a,b,c):break
                else:raise AssertionError()
                assert all((d//gcd(d,u*x+v*y))**2<=d*abs(t) for x,y in roots)
                C["square"]+=1
quad()
print({k:C[k] for k in ['nonsquare','square']})
