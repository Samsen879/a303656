# python3 -I -B -S code/gaussian_chords.py
"""Confluent rotations over inert residue fields and primitive lifting."""
from collections import Counter
from itertools import product,combinations
from pathlib import Path
from math import gcd,lcm,comb,log
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import fk
from tangent_form import slope
from power_chord import vp
from chord_jet import local,index
C=Counter()
def rot(w,u):
    x,y=w;r,s=u
    return (x*r-y*s,x*s+y*r)
def det(x,y):
    return x[0]*y[1]-x[1]*y[0]
def hermite(w,n,t):
    x,y=w
    # H(U,V)=sum a_i U^(n-i) V^i at w+j e_axis, independent tangent.
    if y:
        return [[comb(n-i,j)*x**(n-i-j)*y**i if n-i>=j else 0
                 for i in range(n+1)] for j in range(t)]
    return [[x**(n-i)*int(i==j) for i in range(n+1)] for j in range(t)]
def proj():
    for p in (7,11,19,31):
        slopes=[(1,i) for i in range(p)]+[(0,1)]
        for u in slopes:
            z=[tuple(x%p for x in rot(w,u)) for w in slopes]
            for i,j in combinations(range(len(z)),2):
                assert det(z[i],z[j])%p==det(slopes[i],slopes[j])*sum(x*x for x in u)%p!=0
                C['angles']+=1
            for shapes in ([1,1,1],[3,2,1],[1,4,3,2],[p+1,1,2]):
                n=sum(shapes)-1
                W=sum([hermite(w,n,t) for w,t in zip(z,shapes)],[])
                assert index(W,p,8)==0
                C['Hermite']+=1
    for p in (5,13,17,29):
        u=next((1,r) for r in range(p) if (1+r*r)%p==0)
        assert det(rot((1,0),u),rot((0,1),u))%p==0
        C['splitFailure']+=1
def trial(p,d,jobs,n,g=1):
    # Centers over (9^d,25^d)^(a/b) rotated by w, including all b² twists.
    # They are exact characteristic-zero equations modulo p^E.
    # A jet at every g-torsion point becomes one row per residue pair.
    B=n+sum(b*m for w,parts in jobs for a,b,m in parts)
    I=[(i,t-i) for t in range(B+1) for i in range(t+1)]
    E=110
    Q=p**E
    x,y=pow(9,d,Q),pow(25,d,Q)
    e=min(vp(x-1,p),vp(y-1,p))
    V=[];weights=[]
    for (r,s),parts in jobs:
        for a,b,m in parts:
            assert b%g==0 and b%p and gcd(a,b)==1
            X=pow(pow(x,r,Q)*pow(y,-s,Q),a,Q)
            Y=pow(pow(x,s,Q)*pow(y,r,Q),a,Q)
            assert min(vp(X-1,p),vp(Y-1,p))==e+vp(a,p)
            for k in range(m):
                for j in range(k+1):
                    for h,t in product(range(b),repeat=2):
                        V.append([comb(i,j)*comb(l,k-j)*pow(X,i//b,Q)*pow(Y,l//b,Q)%Q
                                  if i%b==h and l%b==t else 0 for i,l in I])
        for j in range(n+1):
            weights.append(sum(max(m-j,0)*(e+vp(a,p)) for a,b,m in parts))
    weights.sort(reverse=True);debit=weights[n]
    Z=[]
    for k in range(n+1):
        for j in range(k+1):
            for h,t in product(range(g),repeat=2):
                W=[comb(i,j)*comb(l,k-j) if i%g==h and l%g==t else 0 for i,l in I]
                (V if k<n else Z).append(W)
    out,prec=local(V,Z,p,E)
    assert prec>debit
    mn=min(vp(x,p) if x else prec for W in out for x in W)
    assert mn>=debit
    C['systems']+=1;C['positive']+=debit>0;C['sharp']+=mn==debit
    # Work with Q=(9^d,25^d), so the local exponent is measured from Q.
    swap,t=slope(9**d,25**d,p,e,9)
    chords=[]
    for w,parts in jobs:
        x0,y0=rot(w,(t,1) if swap else (1,t))
        for j in range(n,n+4):
            for k in range(j+1):
                vs=sorted((e+vp(a,p) for a,b,m in parts for _ in range(max(0,m-k))),reverse=True)
                amount=sum(vs[j-max(n,k):])
                if not amount:continue
                for u,v in product(range(g),repeat=2):
                    for h in range(k+1):
                        row=[(comb(j,k)*comb(k,h)*i**h*l**(k-h)*(x0*i+y0*l)**(j-k))%Q
                             if i%g==u and l%g==v else 0 for i,l in I]
                        chords.append((row,amount,j))
    data,prec=local(V,[row for row,b,j in chords],p,E)
    for row,(unused,b,j) in zip(data,chords):
        assert prec>b and all(x%p**b==0 for x in row)
        C['Euler']+=1;C['above']+=j>n
    C['rows']+=len(Z)
    C['repeated']+=any(m>1 for w,V in jobs for a,b,m in V)
    C['residue']+=g>1
    C['firstHigher']+=vp(x-1,p)>vp(y-1,p)
def samples():
    U,V,W=(1,0),(0,1),(1,1)
    for p in (7,11,19,31,43,59):
        d=lcm(*fk.periods(p))
        for n in (0,1,2,3):
            for jobs in ([(U,[(1,1,2)]),(V,[(1,1,2)])],
                         [(U,[(1,1,1),(p,1,1)]),(V,[(2,1,1)]),(W,[(1,2,1)])],
                         [(U,[(2,3,1)]),(W,[(1,1,2),(1,2,1)])]):
                trial(p,d,jobs,n)
        for n in (0,1,2):
            trial(p,d,[(U,[(1,2,1)]),(V,[(3,2,1)]),(W,[(1,2,1)])],n,2)
    # A cube on a line makes the simple count insufficient at n=1,2.
    for p in (7,11):
        for n in (1,2):
            trial(p,lcm(*fk.periods(p))*p,[(U,[(1,1,3)])],n)
def losses():
    # Exact Cauchy test for all unit rotations and the least n+1 costs.
    for A in range(1,11):
        for B in range(1,12):
            A0=sum(b*b*m*m for b in range(1,B+1) for m in [1+A//b] for a in range(1,b+1) if gcd(a,b)==1)
            S=sum((1+A//b) for b in range(1,B+1) for a in range(1,b+1) if gcd(a,b)==1)
            assert S*S*B<=A0*sum(B//b+1 for b in range(1,B+1))
            C['size']+=1
def energy():
    # H is given as a product of distinct rational directions with weights.
    for p in (7,11,19):
        slopes=[(1,i) for i in range(4)]
        for v in [(1,2),(3,1),(1,5)]:
            w0=[rot(w,v) for w in slopes]
            for a in product((1,2,3),repeat=4):
                u=[w0[0],(w0[0][0]+p,w0[0][1]),w0[1],(w0[1][0]+p*p,w0[1][1]+p*p)]
                if not all(det(x,y) for x,y in combinations(u,2)):continue
                u=[(x//gcd(x,y),y//gcd(x,y)) for x,y in u]
                d=sum(a);m=max(a)
                costs=sum(a[i]*a[j]*vp(abs(det(u[i],u[j])),p)
                          for i,j in combinations(range(4),2))
                H=sum(k*log(max(abs(x),abs(y))) for (x,y),k in zip(u,a))
                assert costs*log(p)<=(d-1)*H+d*(d-1)/2*log(2)+1e-6
                paid=0;lower=0
                for z in w0:
                    t=[vp(abs(det(x,z)),p) if det(x,z) else 50 for x in u]
                    data=sorted([r for r,k in zip(t,a) for _ in range(k)],reverse=True)
                    E=sum(a[i]*a[j]*min(t[i],t[j])
                          for i,j in combinations(range(4),2))
                    paid+=E
                    lo=m*sum(sum(data[j:]) for j in range(m,d+1,m))
                    assert lo<=E
                    lower+=lo
                    for j in range(d+1):
                        assert sum(data[j:])==max(sum(min(q,r) for r in data)-q*j for q in set(data+[0]))
                        C['Newton']+=1
                assert lower<=paid<=costs
                C['pairs']+=1;C['charged']+=lower>0
    for m in range(1,11):
        for r in range(1,28):
            a=[m]*(r//m)+[r%m]
            assert r*r-sum(x*x for x in a)==2*m*sum(r-j for j in range(m,r+1,m))
            C['threshold']+=1
energy()
proj()
samples()
losses()
print(sorted(C.items()))
