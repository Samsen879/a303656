#!/usr/bin/env python3
"""Here: OPENBLAS_NUM_THREADS=1 python3 -I -B code/vary_witness.py"""
from itertools import combinations
from random import Random
from collections import Counter
import sympy as m
X,Y=m.symbols("X Y")
cnt=Counter()
def verify(q,c,b):
    assert all(c) and not sum(c) and len(set(q))==len(q)
    n=len(c)
    N=m.Matrix([c])
    L=m.Matrix.hstack(*N.nullspace()).T
    R=m.Matrix([[1]*n+[0]*n]).col_join((-L).row_join(L))
    assert R.rank()==n
    Q=q+[(x-b[0],y-b[1]) for x,y in q]
    J=list(range(2*n))
    w=[0,0]
    F=0
    for A in combinations(J,n):
        K=[i for i in J if i not in A]
        z=R[:,A].det()*R[:,K].det()
        if not z:continue
        cnt["terms"]+=1
        h=[sum(Q[i][k] for i in K) for k in range(2)]
        F+=(-1)**(sum(A)+n*(n-1)//2)*z*X**h[0]*Y**h[1]
        for k in range(2):w[k]=max(w[k],abs(h[k]-sum(Q[i][k] for i in A)))
    dd=[max(t)-min(t) for t in zip(*q)]
    assert w==[(n-2)*abs(b[k])+2*dd[k] for k in range(2)]
    l=X**(-b[0])*Y**(-b[1])
    D=[X**x*Y**y for x,y in q]
    H=sum(a*u for a,u in zip(c,D))
    G=l*(l-1)**(n-2)*m.prod(D)*H*sum(a/u for a,u in zip(c,D))
    ratio=m.cancel(F/G)
    assert ratio.is_Rational and ratio!=0
    cnt["matrices"]+=1
    return R
def test(d,s,q,c,b):
    R=verify(q,c,b)
    n=len(q)
    a=[(x+y*s)%d for x,y in q]
    h=(b[0]+s*b[1])%d
    assert len(set(a))>=3 and h
    P=m.cyclotomic_poly(d,X)
    assert m.rem(sum(a0*X**i for a0,i in zip(c,a)),P,X)==0
    def twist(k):return m.diag(*(X**((k*i)%d) for i in a+[j-h for j in a]))
    S=m.Matrix.hstack(*R.nullspace())
    # Work over Q[X]/Phi_d. A nonzero minor certifies each lower bound.
    def rank(A):
        A=A.applyfunc(lambda z:m.rem(z,P,X,domain=m.QQ))
        r=0
        for j in range(A.cols):
            t=next((i for i in range(r,n) if A[i,j]!=0),None)
            if t is None:continue
            A.row_swap(r,t)
            for i in range(r+1,n):
                for k in reversed(range(j,A.cols)):
                    A[i,k]=m.rem(A[r,j]*A[i,k]-A[i,j]*A[r,k],P,X,domain=m.QQ)
            r+=1
        return r
    A=R*twist(1)*S
    assert rank(A)==n-2
    assert rank(A.row_join(R*twist(2)*S))==n
    v=m.Matrix([[1]*n+[-X**h]*n])
    assert all(m.rem(z,P,X,domain=m.QQ)==0 for z in v*S)
    assert all(m.rem(z,P,X,domain=m.QQ)==0 for z in v*twist(1)*S)
    cnt["two twists"]+=1
def main():
    r=Random(1214)
    for n in range(2,7):
        for j in range(4):
            q=r.sample([(i,k) for i in range(5) for k in range(5)],n)
            b=r.choice([(1,0),(-2,1),(0,4),(1,-5)])
            c=[r.randint(1,4) for i in range(n-1)]
            verify(q,c+[-sum(c)],b)
    for d,s in [(3,1),(9,4),(15,2),(45,17)]:
        t=d//3
        q=[(i*t,0) for i in range(3)]+[(i*t,1) for i in range(3)]
        test(d,s,q,[1]*3+[-1]*3,(1,0))
    print(dict(cnt))
if __name__=="__main__":main()
