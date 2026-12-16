#!/usr/bin/env python3
"""Here: python3 -I -B -S code/quiet_torsion.py"""
from collections import Counter
from math import comb,gcd
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import fk,divisors

def det(M):
    n=len(M)
    s=d=1
    for i in range(n):
        j=next(j for j in range(i,n) if M[j][i])
        if j!=i:
            s=-s;M[i],M[j]=M[j],M[i]
        v=M[i][i]
        for j in range(i+1,n):
            for k in range(i+1,n):
                a=M[j][k]*v-M[j][i]*M[i][k]
                assert a%d==0
                M[j][k]=a//d
        d=v
    return s*d

def subgroup(p,f):
    return next(a for a in (pow(t,(p-1)//f,p) for t in range(2,p))
                if all(pow(a,f//q,p)!=1 for q in fk.factorize(f)))

def sample(f,H,I,st):
    # f=5^b. F is the ordinary alternating product, sufficient to test
    # all the exact norm and local multiplicity identities for s=2.
    h=f//5
    n=f-h
    A=[]
    for i in I:
        u=[0]*f
        for k in range(H+1):
            u[i*k%f]+=(-1)**k*comb(H,k)
        A.append(u)
    norm=1
    for i in range(len(I)):
        for j in range(i):
            c=[x-y for x,y in zip(A[i],A[j])]
            B=[[c[(u-v)%f]-c[(n+u%h-v)%f] for v in range(n)] for u in range(n)]
            g=det(B)
            assert g>0
            norm*=g
            st['pairs']+=1
    st['norms']+=1
    for p in range(1+H,5000,H):
        if (p-1)%f or any(p%d==0 for d in range(2,int(p**.5)+1)):continue
        st['primes']+=1
        z=subgroup(p,f)
        vals={j:pow(1-pow(z,j,p),H,p) for j in range(f) if j%5}
        v,m=Counter(vals.values()).most_common(1)[0]
        selected=cost=dist=0
        for j in vals:
            count=Counter(vals[j*i%f] for i in I)
            cost+=sum(t*(t-1)//2 for t in count.values())
            selected+=count[v]
            dist+=2*count[v]*n>=m*len(I)
            st['conjugates']+=1
        assert selected==len(I)*m and 2*dist>=m
        assert norm%p**cost==0
        st['positive']+=cost>0;st['unitHits']+=cost

def layers():
    st=Counter()
    for p in fk.inert_primes(5,5000):
        H=max(fk.periods(p))
        for f in (5,25,125):
            if (p-1)%f:continue
            z=subgroup(p,f)
            for t in (1,p-1,2,3,pow(3,(p-1)//2,p)):
                d=fk.order(pow(t,f,p),p)
                tab=Counter()
                for j in range(f):
                    w=pow(z,j,p)*pow(t,-1,p)%p
                    q=fk.order(w,p)
                    assert q//gcd(q,f)==d and q in {d*5**j for j in range(4)}
                    tab[q]+=1
                    assert pow(t-pow(z,j,p),H,p)==pow(t,H,p)*pow(1-w,H,p)%p
                    st['terms']+=1
                assert sum(tab.values())==f
                st['nontrivial index']+=d>1
                st['layers']+=len(tab)
    print(st)

def constants():
    for a in (10000,12345,10**5,10**9):
        r=a**16;L=a*a;s=r//(2*a);K=a**24
        b=a.bit_length()
        assert 3*s*a>=r and 24*r<=s*L
        assert 2*r*L*16*b*8<a**22
        assert 660*(16*b)**2<a*a
        assert 100*a**22<K
        assert 2*(1+2*b)**2<a
        assert (4*3*r)**2*4<=s*s*L*L
        assert 10**6*r**10*L**10<2**min(s,8192)
if __name__=='__main__':
    assert __debug__
    constants()
    st=Counter()
    for H in (25,50,75,125,175,225):sample(25,H,[2,3,7,11],st)
    assert st['positive']
    print(st)
    layers()
