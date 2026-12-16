# python3 -I -B -S code/translation_cost.py
"""Check triangle basis widths, translated projective heights, nonsquare anchors."""
from collections import Counter
from itertools import combinations,product
from math import gcd,lcm,comb
from fractions import Fraction as Q
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from hankel_box import det
C=Counter()
def h(x):
    d=lcm(*(Q(v).denominator for v in x))
    y=[int(d*v) for v in x]
    return max(map(abs,y))//gcd(*y)
def triangle(D,jobs):
    E=[(i,r-i) for r in range(D+1) for i in range(r+1)]
    s=sum(m*(m+1)//2 for _,_,m in jobs)
    if s>=len(E):return
    A=[[x**i*y**j*comb(i,u)*comb(j,k-u) for i,j in E]
       for x,y,m in jobs for k in range(m) for u in range(k+1)]
    V={}
    for B in combinations(range(len(E)),s):
        b=det([[row[j] for j in B] for row in A])
        if b:V[B]=b
    if not V:return
    r=len(E)-s
    U=[sum(E[i][0] for i in B) for B in V]
    W=[sum(E[i][1] for i in B) for B in V]
    Z=[D*s-i-j for i,j in zip(U,W)]
    P=max(U)
    assert max(W)==max(Z)==P
    assert P==sum(max(sum(sum(E[j])<=n for j in B) for B in V) for n in range(D))
    assert 40*(3*P-D*s)>=9*D*min(s,r)
    assert 80*max(max(U)-min(U),max(W)-min(W))>=9*D*min(s,r)
    C['basis']+=1
    for a,b,c,d in [(1,0,0,1),(0,-1,-1,0),(-1,0,0,-1),(1,2,-2,1),(2,-1,3,2)]:
        A1=[a*i+c*j for i,j in zip(U,W)]
        A2=[b*i+d*j for i,j in zip(U,W)]
        w=[Q(9)**x*Q(25)**y for x,y in zip(A1,A2)]
        z=h(w)
        assert z==max(9**(x-min(A1))*25**(y-min(A2)) for x,y in zip(A1,A2))
        x=h(list(V.values()));y=h([u*v for u,v in zip(V.values(),w)])
        assert z<=x*x*y and y<=x*z
        assert x*y>=max(9**(max(A1)-min(A1)),25**(max(A2)-min(A2)))
        assert (x*y)**(160*max(map(abs,(a,b,c,d))))>=9**(9*D*min(s,r)*abs(a*d-b*c))
        assert z**(160*max(map(abs,(a,b,c,d))))>=9**(9*D*min(s,r)*abs(a*d-b*c))
        C['heights']+=1;C['needTwo']+=z>x*y

def endpoints():
    for D in range(1,501):
        for d in range(1,D+1):
            for c in (0,d):
                s=d*(d+1)//2+(D+1-d)*c;r=comb(D+2,2)-s
                v=(D+1-d)*(2*d*(d+1)+(D-3*d)*c)
                assert 40*v>=18*D*(s if 5*d<=2*D else r)
                C['ends']+=1

def skew():
    # Quotient by an arbitrary finite subgroup ker K. Check the size of
    # H*M(mu_b^2) independently by summing over torsion exponent vectors.
    for (u,v,w), (a,b,c,d) in product(((1,0,2),(2,1,3),(3,2,5),(6,3,1)),
               ((1,0,0,1),(1,2,-2,1),(1,3,0,9),(5,8,4,10),(0,1,7,-1))):
        G=u*w;r=gcd(u*a+v*c,u*b+v*d,w*c,w*d)
        J=G*abs(a*d-b*c)//r**2
        H=[(i,j) for i,j in product(range(G),repeat=2)
           if (u*i+v*j)%G==0 and w*j%G==0]
        assert len(H)==G
        for f in range(1,19):
            t=f//gcd(f,r)
            O={((f*i+G*(a*x+b*y))%(G*f),(f*j+G*(c*x+d*y))%(G*f))
               for i,j in H for x,y in product(range(f),repeat=2)}
            assert len(O)==G*t*t//gcd(t,J)
            C['skew']+=1

if __name__=='__main__':
    endpoints();skew()
    for D in range(1,5):
        for jobs in (((9,25,1),),((1,1,1),(2,3,1)),((2,3,2),),
                    ((1,-1,1),(-1,1,1),(2,1,1),(2,3,1)),
                    ((1,1,2),(2,-1,1)),((9,25,2),(3,2,2))):
            if D==4 and len(jobs)>1 and max(m for x,y,m in jobs)>1:continue
            triangle(D,jobs)
    assert C['needTwo']>0
    print(dict(C))
