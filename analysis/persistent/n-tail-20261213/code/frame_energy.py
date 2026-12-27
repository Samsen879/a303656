#!/usr/bin/env python3
"""Here: OPENBLAS_NUM_THREADS=1 python3 -I -B code/frame_energy.py"""
from collections import Counter
from itertools import combinations
from math import gcd,prod
from random import Random
import sympy as m
rng=Random(998405)
cnt=Counter()
def phases(q,s,d):return [(x+s*y)%d for x,y in q]
def gram(R,q,s,d):
    n=R.rows
    assert R[:,:n]==m.eye(n)
    a=phases(q,s,d)
    def phi(t):return prod(-1 if t%(d0:=p**r) and t%(d0//p)==0 else
                           0 if t%d0 else p-1 for p,r in fac.items())*k
    fac=m.factorint(d)
    k=prod(p**(r-1) for p,r in fac.items())
    c=[phi(i) for i in range(d)]
    W=R[:,n:]
    G=m.Matrix(n,n,lambda i,j:sum(W[i,l]*W[j,l]*(c[(a[i]-a[j])%d]-
       c[(a[i]-a[l+n])%d]-c[(a[j]-a[l+n])%d]+c[0]) for l in range(n)))
    Z=G.nullspace()
    if not Z:return 0,0
    T=m.Matrix.hstack(*Z).T*R
    b=T.rows
    loc=[]
    for r in set(a):
        L=m.Matrix([T[:,j].T.tolist()[0] if a[j]==r else [0]*b for j in range(2*n)]).T
        loc.extend(L.rowspace())
    h=len(loc)
    assert m.Matrix.vstack(R,*loc).rank()<=n+h-(h*c[0]+d-1)//d
    cnt["positive"]+=1
    cnt["primitive only"]+=int(m.Matrix.vstack(R,*loc).rank()>n)
    cnt["dimension"]+=b
    return b,h
def check(R,R0,q,d,width=None):
    n=R.rows;I=range(2*n)
    P=R0.T*(R0*R0.T).inv()*R0
    assert all(P[i,j]==(m.Rational(1,2) if i==j else 0) for i in I for j in I if q[i]==q[j])
    Di=m.diag(*(m.Integer(9)**x*m.Integer(25)**y for x,y in q))
    if not m.Matrix.vstack(R,R*Di).det():return
    if width is None:
        B=[]
        for J in combinations(I,n):
            if 0 not in J:break
            K=[i for i in I if i not in J]
            if R[:,J].det() and R[:,K].det():B.append((J,K))
        assert B
        width=[max(abs(sum(q[j][r] for j in J)-sum(q[k][r] for k in K)) for J,K in B) for r in range(2)]
        cnt["exact common bases"]+=len(B)
    E=[sum(P[i,j]**2*abs(q[i][r]-q[j][r]) for i in I for j in I) for r in range(2)]
    assert all(w>=e for w,e in zip(width,E))
    cnt["width equality"]+=sum(w==e for w,e in zip(width,E))
    cnt["frames"]+=1
    cnt["repeated"]+=int(len(set(q))<2*n)
    H=0;J=0
    for s in range(d):
        b,h=gram(R0 if R[:,:n]!=m.eye(n) else R,q,s,d)
        if R[:,:n]!=m.eye(n):
            # R and R0 here differ by an invertible same-label block matrix.
            cnt["mixed tests"]+=1
        a=phases(q,s,d)
        e=sum(P[i,j]**2 for i in I for j in I if q[i]!=q[j] and a[i]==a[j])
        gap=m.Rational(m.totient(d),d)-m.Rational(1,2)
        assert gap>0 and e>=h*gap**2 and h>=b
        if h:cnt["nontrivial energy"]+=int(bool(e>0))
        if h:
            for f in m.divisors(d):
                if f in (1,d):continue
                beta=m.Rational(1,1)
                for r in m.factorint(f):
                    if (d//f)%r:beta*=m.Rational(r-1,r)
                ee=sum(P[i,j]**2 for i in I for j in I if q[i]!=q[j] and (a[i]-a[j])%f==0)
                assert ee>=b*(beta-m.Rational(1,2))**2
                cnt["submoduli"]+=1
        H+=b*gap**2
        J+=e
    coeff=max(m.Rational(sum((x+s*y)%d==0 for s in range(d)),abs(x)+abs(y)) for x,y in
              ((u-v,a-b) for u,a in q for v,b in q if (u,a)!=(v,b)))
    assert H<=J<=coeff*sum(E)<=coeff*sum(width)
def main():
    for n in range(2,6):
        for k in range(11):
            d=[3,5,9,15][(n+k)%4]
            q=[(rng.randrange(4),rng.randrange(5)) for _ in range(n)]
            q.extend([(x-5-rng.randrange(2),y-rng.randrange(2)) for x,y in q])
            if k%3==0:
                T=m.eye(n)
                for i in range(n):
                    for j in range(i+1,n):T[i,j]=rng.randrange(-2,3)
                # Diagonal column scaling followed by row normalization makes T tend to I.
                check(m.eye(n).row_join(T),m.eye(n).row_join(m.eye(n)),q,d)
            else:
                x=m.Matrix([rng.choice([1,2,-1,-2]) for j in range(n)])
                W=m.eye(n)-2*x*x.T/(x.dot(x))
                if k%3==1:q[1]=q[0]
                R=m.eye(n).row_join(W)
                A=m.eye(2*n)
                for i,j in combinations(range(2*n),2):
                    if q[i]==q[j]:A[i,j]=3
                check(R*A,R,q,d)
    for n in [3,4,5]:
        # Repeated labels across the two halves, mixed by a shear.
        q=[(k,k**2) for k in range(n)]+[(k+1,(k+1)**2) for k in range(n)]
        R=m.eye(n).row_join(m.eye(n));A=m.eye(2*n)
        for i in range(n-1):A[i+1,n+i]=1
        check(R*A,R,q,9)
    for d in [9,15]:
        k=m.totient(d)
        # Orthogonal reflection on constant and primitive frequency rows.
        def ram(a):
            return sum(r*m.mobius(d//r) for r in m.divisors(d) if a%r==0)
        P=m.Matrix(d,d,lambda i,j:m.Rational(1+ram(i-j),d))
        assert P*P==P
        R=m.eye(d).row_join(2*P-m.eye(d))
        q=[(j,c) for c in (0,1) for j in range(d)]
        # Using the all-subsets width bound in these two larger examples.
        check(R,R,q,d,[d*d,d])
    print(dict(cnt))
if __name__=="__main__":main()
