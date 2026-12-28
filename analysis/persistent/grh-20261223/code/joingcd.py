"""Replay here: python3 -I -B -S code/joingcd.py"""
from collections import Counter
from itertools import product
from math import gcd,lcm,prod
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from joinphase import fk,fac,divisors,cases,z28
from angleverify import direct

def primitive(D):
    G=gcd(9**D-1,25**D-1)
    for t in [0,*fac(D)]:
        v=(gcd(pow(9,D//t,G)-1,pow(25,D//t,G)-1) if t else 120)
        while (a:=gcd(G,v))>1:G//=a
    return G

def filter_Y(D,G,Y):
    # Remove only factors of G that can lie below the cut.
    for p in range(2*D+1,Y+1,2*D):
        while (a:=gcd(G,p))>1:G//=a
    return G

def peel(G,D,b):
    for h in divisors(D):
        t=gcd(G,pow(b*b,h,G)-1)
        G//=t
        for s in [1,-1]:
            u=gcd(t,pow(b,D,t)-s)
            if u>1:yield u,h,s
            t//=u
        assert t==1
    assert G==1

def J(D,G,Y):
    j=0
    c=max(1,(Y-1)//(2*D)+1)
    c+=1-c%2
    z=1;p0=1+2*c*D
    for i in range(1,1000):
        z*=1+2*(c+2*i-2)*D
        if z>G:return j
        if z*(1 if G%4==(-1)**i%4 else p0)<=G:j=i
    raise ArithmeticError

def dirs(G,D,l,Y):
    a=pow(9,D//l,G);b=pow(25,D//l,G)
    val=Counter()
    t=gcd(G,b-1)
    val[l]+=J(D,t,Y)
    remain=G//t
    for i in range(l):
        t=gcd(remain,a-pow(b,i,remain))
        remain//=t
        val[i]+=J(D,t,Y)
    assert remain==1
    return val

def bins(D,G,Y):
    V={}
    for t,h,s in peel(G,D,3):
        for z,g,v in peel(t,D,5):
            assert lcm(h,g)==D and (h,g,s,v) not in V
            V[h,g,s,v]=z
    assert prod(V.values())==G
    return V

def batch(D,P):
    g0=primitive(D)
    print(D,'J5',g0,end=' ')
    nchecks=0
    for Y in (5,10000000):
        G=filter_Y(D,g0,Y)
        V=bins(D,G,Y)
        q=max(fac(D));L=[l for l in fac(D) if 251<l<q]
        N=T=0
        W={}
        for (h,g,s,v),z in V.items():
            if (D%3==0 and s==1) or (D%5==0 and v==-1):continue
            b=J(D,z,Y)
            N+=b;T+=b*z28(D,D//gcd(h,g))
            W[h,g,s,v]={l:dirs(z,D,l,Y) for l in L}
        B=[]
        for c,d in product((0,1),repeat=2):
            ans=0
            for l in L:
                U=Counter()
                for (h,g,s,v),w in W.items():
                    if s**c*v**d==-1:U.update(w[l])
                ans=max(ans,sum(i*(i-1) for i in U.values()))
                real=Counter()
                for p in P:
                    if p>Y and pow(3**c*5**d,D,p)==p-1:
                        real[direct(p,D,l)]+=1
                assert real==U
                nchecks+=1
            B.append(ans)
        # Actual candidates are used only to verify the products and upper bounds.
        assert G==prod(p for p in P if p>Y)
        for p in P:
            assert fk.is_inert(p) and lcm(*fk.periods(p))==D
            if p<=Y:continue
            u,v=fk.periods(p)
            s,t=[1 if pow(b,D,p)==1 else -1 for b in (3,5)]
            assert V[u,v,s,t]%p==0
        assert N==sum(p>Y for p in P)
        print('Y',Y,N,T,max(B),int(16*N*T<=1<<28),end=' ')
    print('directions',nchecks,flush=True)

if __name__=='__main__':
    for D,P in cases.items():batch(D,P)
    print('PASS')
