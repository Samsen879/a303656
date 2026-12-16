#!/usr/bin/env python3
"""Here: python3 -I -B -S code/jet_height.py"""
from itertools import product
from collections import Counter
from math import prod,gcd,lcm,comb
from fractions import Fraction as F
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from hankel_box import det
from jet_index import index,tri
from rms_window import log

def gram(W):return det([[sum(x*y for x,y in zip(u,v)) for v in W] for u in W])
def kernel(A):
    rows=[list(map(F,row)) for row in A]
    h=0;lead=[];free=[]
    for j in range(len(rows[0])):
        i=next((i for i in range(h,len(rows)) if rows[i][j]),None)
        if i is None:
            free.append(j);continue
        lead.append(j)
        rows[i],rows[h]=rows[h],rows[i]
        piv=rows[h][j];rows[h]=[x/piv for x in rows[h]]
        for i in range(len(rows)):
            if i!=h and rows[i][j]:
                rows[i]=[x-rows[i][j]*y for x,y in zip(rows[i],rows[h])]
        h+=1
    assert h==len(rows)
    out=[]
    for j in free:
        z=[0]*len(rows[0]);z[j]=1
        for i,l in enumerate(lead):z[l]=-rows[i][j]
        k=lcm(*(x.denominator for x in z));v=[int(x*k) for x in z]
        assert all(sum(x*y for x,y in zip(v,row))==0 for row in A)
        out.append(v)
    return out

def check(a,b,s,P,C):
    # P given in (X-1,Y-1)
    q=gcd(a-1,b-1)
    val=sum(t*(a-1)**i*(b-1)**j for (i,j),t in P.items())
    assert val%q**s==0;C["nonexact"]+=int(val!=0)
    d=max(sum(v) for v in P)
    m=min(sum(v) for v,t in P.items() if t)
    c=gcd(*(t for v,t in P.items() if sum(v)==m))
    # true l1 height before translation
    h=sum(abs(sum(t*comb(i,x)*comb(j,y)*(-1)**(i+j-x-y)
                  for (i,j),t in P.items() if i>=x and j>=y)) for x,y in tri(d))
    E=tri(s-1);D=len(E)
    B=[[P.get((u-i,v-j),0) for u,v in E] for i,j in tri(s-m-1)]
    W=kernel(B);r=len(W)
    assert r==D-len(B)
    w=F(d,m)
    hB2=gram(B)
    bound=(h*(1+1/w)**d)**(2*len(B))*w**(2*r*(s-1))
    assert hB2<=bound
    t=index(W)[1]
    assert index(B)[1]**2*gram(W)==hB2*t*t
    ev=[(a-1)**i*(b-1)**j for i,j in E]
    T=abs(index(W+[ev])[1]//t) if index(W+[ev])[0]>r else 0
    D1=gcd(T,q**s)
    assert D1%(q**s//gcd(q**s,c**(s-m)))==0
    C["loss"]+=D1<q**s;C["no_loss"]+=D1==q**s
    # Actual small supports in original monomials, selected before or after stabilization.
    for n in sorted({1,2,s-1,s+1}):
        R=[[sum(z*comb(i,u)*comb(j,v) for z,(u,v) in zip(row,E))
                       for i,j in tri(n)] for row in W]
        z,t=index(R)
        A=[a**i*b**j for i,j in tri(n)]
        l,y=index(R+[A])
        if l==z+1:
            assert y%(t*D1)==0
            C["joint"]+=1
        if z<r:C["rank drop"]+=1
        else:assert gram(R)<=t*t*hB2*(len(tri(n))*4**n)**r
        C["height"]+=1

def scales(C):
    alpha=log(9)/log(25)
    closest=F(1)
    for k in range(1,200001):
        # Test every new record exactly up to the width of the rational interval.
        a=k*alpha
        j=(a.l+a.h+10**26)//(2*10**26)
        err=(a-j if a>j else j-a)
        assert err>0 and err<F(1,2)
        if err<closest:
            assert k==1 or closest>F(1,2*k)
            C['record']+=1
            closest=err
        else:assert err>closest
    for v,k in product((1,2,11,29,10**5),(10**9,10**10)):
        d=10**8*v**2*k
        L=d*d;s=10**5*v*k;n=1000*k
        m=k//(1000*v)
        r=m*(2*s-m+1)//2
        assert r<=100*k*k and (n+1)*(n+2)//2-r>=499900*k*k
        assert 2*r<k*(n+2)
        assert 10*s*s*L//d==1000*k*L
        assert s*(L//v-13*L//d)>99000*k*L
        assert F(1000*k*L,499900*k*k)+4000*k< F(L,100*k)
        assert 1000*k*L+8*n*L<99000*k*L
        C["scales"]+=1

if __name__=='__main__':
    C=Counter()
    for L,s,m in product((1,3,5,7),(3,4,5),(1,2)):
        a,b=9**L,25**L;q=gcd(a-1,b-1)
        f={(m,0):(b-1)//q,(m-1,1):-(a-1)//q}
        for P in [f,dict(f)|{(0,s):1},{(m,0):1-a,(m+1,0):1},
                  {(m,0):2*f[m,0],(m-1,1):2*f[m-1,1],(0,m+1):1-a,(1,m+1):1}]:
            check(a,b,s,P,C)
    scales(C);print(dict(C))
