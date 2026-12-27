# OPENBLAS_NUM_THREADS=1 python3 -I -B code/strip_width.py
"""Narrow supports of genuine circular kernels and time slices."""
from collections import Counter,defaultdict
from math import lcm,gcd,prod,comb,log
from itertools import product
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import fk,fac
from sympy import Matrix,Poly,gcd as pgcd,symbols
X,Y=symbols('X Y')
count=Counter()

def phi(n):
    return prod((p-1)*p**(e-1) for p,e in fac(n).items())

def system(R,panel,M,L):
    ij=list(product(range(R+1),repeat=2))
    z=[9**i*25**j for i,j in ij]
    layers=[]
    groups=defaultdict(list)
    for p in panel:
        d=lcm(fk.order(9,p),fk.order(25,p))
        assert d%2 and all(pow(a,d,p)==1 for a in (9,25))
        table=sorted((pow(9,k,p),pow(25,k,p)) for k in range(d))
        # canonical discrete exponents, unique up to simultaneous multiplication by a unit
        g=next(g for g in range(1,p) if pow(g,d,p)==1 and all(pow(g,d//r,p)!=1 for r in fac(d)))
        ind={pow(g,i,p):i for i in range(d)}
        u,v=ind[9%p],ind[25%p]
        assert len(table)==d and gcd(d,u,v)==1
        pair=min((k*u%d,k*v%d) for k in range(d) if gcd(k,d)==1)
        groups[(d,*pair)].append(p)
    for d,u,v in groups:
        b=defaultdict(list)
        for j,(s,t) in enumerate(ij):b[(s*u+t*v)%d].append(j)
        layers.extend(b.values())
    I=len(ij)
    mat=Matrix([[comb(t,k)*a**t if i in cl else 0
                 for i,a in enumerate(z) for k in range(L+1)]
                for t in range(M) for cl in layers])
    V=mat.nullspace()
    if not V:return
    count['systems']+=1
    def check_band(c):
        P=Poly({ij[j]:c[j] for j in range(I) if c[j]},X,Y,domain='ZZ')
        B=Poly(1,X,Y,domain='ZZ')
        for F,e in P.factor_list()[1]:
            if F in (Poly(X,X,Y),Poly(Y,X,Y)):continue
            F2=Poly(F.as_expr().subs({X:X**2,Y:Y**2}),X,Y,domain='ZZ')
            if pgcd(F,F2).total_degree()>0:
                B*=F**e
        val=abs(int(B.eval({X:9,Y:25})))
        assert 0<val<=(2*9*25)**R
        killed=1
        remain=0
        for (d,u,v),ps in groups.items():
            # Each matched prime must divide B(A) if its orbit lies on B.
            if all(val%p==0 for p in ps):
                killed*=prod(ps)
            else:
                remain+=phi(d)
        assert val%killed==0
        support=[z[i] for i in range(I) if c[i]]
        assert 25**remain*min(support)**(4*R)<=max(support)**(4*R)
        count['bands']+=1
        count['non-binomial needed']+=int(bool(remain))
        count['invariant used']+=int(killed>1)
    r=min(len(layers),I)
    E2=(2*I*r)**2*len(groups)**r
    tests=V[:4]+[sum(((-2)**t*v for t,v in enumerate(V)),Matrix.zeros(mat.cols,1))]
    for v in tests:
        if not any(v):continue
        v=[int(c) for c in v*lcm(*(int(y.q) for y in v))]
        P=[[sum(v[i*(L+1)+k]*comb(t,k) for k in range(L+1)) for i in range(I)] for t in range(M)]
        B=[max(map(abs,w)) for w in zip(*P)]
        C=[max(abs(c)*a**t for c,a in zip(row,z)) for t,row in enumerate(P)]
        for i,a in enumerate(z):
            bad=sum(b*3**(2*M)<a**t*B[i] for t,b in enumerate(C))
            assert bad<=L
            count['bad bounds']+=1
        intervals=[]
        for t,row in enumerate(P):
            if not C[t]:continue
            check_band(row)
            mask=[i for i in range(I) if E2*(row[i]*z[i]**t)**2>=C[t]**2]
            G=Matrix([[int(i in cl) for i in mask] for cl in layers])
            U=G.nullspace()
            assert U
            w=U[-1]
            w=[int(c) for c in w*lcm(*(int(y.q) for y in w))]
            c=[0]*I
            for i,ci in zip(mask,w):c[i]=ci
            check_band(c)
            intervals.append((min(log(z[i]) for i in mask),max(log(z[i]) for i in mask)))
        assert len(intervals)>=M-L
        width=min(b-a for a,b in intervals)
        span=log(max(z))
        for delta in (width/8,width/4,width/3):
            step=(3*M+0.5*log(E2))/delta
            assert (M-L)*(width-2*delta)<=span*(2*L+1+2*int(step))
            count['interval tests']+=1

for panel in ((7,), (11,), (7,11), (7,19),(11,31),(7,11,19)):
    for R in (2,3,4):
        for M,L in ((1,0),(3,1),(4,2),(6,1)):
            if R==4 and M>=4: continue
            system(R,panel,M,L)
print(dict(count))
