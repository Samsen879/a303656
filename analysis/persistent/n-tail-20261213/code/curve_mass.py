#!/usr/bin/env python3
"""Here: python3 -I -B -S code/curve_mass.py"""
from math import comb,gcd
from collections import Counter
from fractions import Fraction as F
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from rms_window import log,G
from jet_index import tri
from hankel_box import det

def n(t):
    return (t+1)*(t+2)//2 if t>=0 else 0

def params():
    C=Counter()
    for d in range(1,61):
        for m in range(d+1):
            for u in range(17):
                g=F(u,16)
                e=abs(d*g-m)
                if not e:continue
                r=-(-8*d*d//e)
                assert 8*d<=r<=9*d*d/e
                if m>d*g:
                    N=n(r)
                    R=N-n(r-d)-1
                    assert R>=d*r-F(d*d,2)
                    assert (1-g)-(d-m)*F(r,R)>=F(15*e,16*d)
                    assert F(16,15)*9*9<100
                    C['upper']+=1
                else:
                    t=int(r*(g-e/(4*d)))
                    J=n(r-1)-n(t)
                    D=n(r-m-1)-n(t-d)-J
                    assert r>t>=5*d and D>=r*e/2
                    assert F(J,D)<r/e
                    assert 6*r/e<100*d**3/e**2*r*e/(4*d)
                    assert 7*d*r/e<100*d**3/e**2
                    C['lower']+=1
    return C

def euclidean():
    # Exact finite polynomial substitution, on curves c X^d=b Y^m.
    C=Counter()
    for d in range(2,14):
        for m in range(1,d):
            if gcd(d,m)>1:continue
            for z in (2,5,9,50,500):
                for i,j in ((1,1),(2,1),(1,2),(3,5),(z**(d-m),1)):
                    U=i*z**m;V=j*z**d
                    if U>V:continue
                    c,b=j**m,i**d
                    assert c*U**d==b*V**m
                    H=log(V)
                    X=H*m-d*log(gcd(U,V))
                    assert X*X<100*d**3*(log(c+b)+log(2*d)+1)*H
                    C['curves']+=1
                    C['positive']+=int(X.l>0)
                    C['negative']+=int(X.h<0)
                    # G=Y-V. After X=Z,Y=WZ remove Z^m from f.
                    # Resultant with WZ-V has numerator c V^(d-m)-b W^d.
                    v=gcd(U,V);w,t=V//v,U//v
                    assert c*V**(d-m)*t**d==b*w**d
                    assert (c*V**(d-m))%w==0
                    if z==5 and d<=8:
                        B=d-m;matrix=[[0]*(B+1) for _ in range(B+1)]
                        matrix[0][0]=-b*w**m
                        matrix[0][B]=c*t**m
                        for k in range(B):
                            matrix[k+1][k]=-V*t
                            matrix[k+1][k+1]=w
                        assert det(matrix)==0
                        C['Sylvester']+=1
    return C

def truncated():
    # f=X^d-Y^m, U=z^m,V=z^d. Q is an actual integral coefficient table.
    # Truncate f*Q below r, then verify degree, divisibility and image rank.
    C=Counter()
    for d,m in [(2,1),(3,1),(3,2),(4,3),(5,2),(5,3)]:
        for r in range(d+2,d+9):
            T=tri(r-m-1);cols=[]
            for i,j in T:
                v={(i,j+m):-1}
                if i+j+d<r:v[i+d,j]=1
                cols.append(v)
            # The lowest total terms are distinct.
            assert len({min(c,key=sum) for c in cols})==n(r-m-1)
            for t in range(1,r):
                rows={};pivs={}
                for i,col in enumerate(cols):
                    for u,a in col.items():
                        if sum(u)>t:rows.setdefault(u,{})[i]=a
                for row in rows.values():
                    while row:
                        j=min(row)
                        if j not in pivs:
                            pivs[j]={x:F(z,row[j]) for x,z in row.items()}
                            break
                        y=pivs[j]
                        base=row[j]
                        for x,z in y.items():
                            row[x]=row.get(x,0)-z*base
                            if not row[x]:del row[x]
                assert len(pivs)<=n(r-1)-n(t)
                C["rank"]+=1
            for i,col in enumerate(cols):
                for z in (2,5,13):
                    U=z**m;V=z**d;q=gcd(U,V)
                    val=sum(c*U**a*V**b for (a,b),c in col.items())
                    assert val%q**r==0
                    C['truncation']+=1
                    C['nonzero']+=int(val!=0)
    return C
if __name__=='__main__':
    print(params(),euclidean(),truncated())
