#!/usr/bin/env python3
"""From here: python3 -I -B -S code/inverse_jets.py"""
from collections import Counter
from fractions import Fraction as Q
from math import comb,gcd,lcm,prod
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from jet_index import tri
from jet_height import kernel
from energy import fk
from rms_window import log,G

def basis(A):
    B={}
    for row in A:
        w=row[:]
        for j,u in B.items():
            if w[j]:
                w=[x*u[j]-y*w[j] for x,y in zip(w,u)]
                z=gcd(*w)
                if z>1:w=[x//z for x in w]
        if any(w):
            j=next(j for j,x in enumerate(w) if x)
            B[j]=w
    return kernel(list(B.values()))

def neg(L,i):
    return (-1)**i*comb(L+i-1,i) if L+i else 1

def check(L,ps,s,k,typ,C):
    # typ=0,1,2,3. Work with the already translated F.
    E=tri(s-1)
    a,b=9**L,25**L
    def f(i,j):
        if i and j:return 0
        if typ==0:
            return (a*comb(L,i)-int(not i)) if not j else 0
        if i:return (b-1)*a*comb(L,i)
        if j:return -(a-1)*b*comb(L,j)
        return 0
    off=max(0,typ-1)
    v={(i,j):f(i-off,j) if i>=off else 0 for i,j in E}
    m=min(i+j for (i,j),c in v.items() if c)
    assert m==typ
    O=tri(k-1);T=tri(s-m-1)
    A=[[neg(i*L,r)*neg(j*L,t) for i,j in O]+
        [v.get((r-i,t-j),0) for i,j in T] for r,t in E]
    R=len(O)+len(T)-len(E)
    assert R>0
    B=basis(A)
    assert len(B)>=R
    C["truncated systems"]+=1
    for w in B:
        assert all(sum(x*y for x,y in zip(w,u))==0 for u in A)
        assert any(w[:len(O)])
    q=prod(ps)
    data=[]
    for p in ps:
        N=p**s
        x=pow(9,p**(s-1),N)
        y=pow(25,p**(s-1),N)
        r=(x*pow(9,-1,N)-1)%N
        t=(y*pow(25,-1,N)-1)%N
        assert r%p==t%p==0
        assert pow(x,L,N)==pow(y,L,N)==1
        assert pow(1+r,-L,N)==a%N and pow(1+t,-L,N)==b%N
        assert sum(h*pow(r,i,N)*pow(t,j,N) for (i,j),h in v.items())%N==0
        data.append((N,r,t))
        C["lifts"]+=1
        if L%p==0:C["p divides L"]+=1
    for w in B:
        value=sum(c*a**i*b**j for c,(i,j) in zip(w,O))
        assert value%q**s==0
        C['kernel rows']+=1
        C['nonzero']+=bool(value)
        for N,r,t in data:
            for i,j in O:
                assert pow(a,i,N)*pow(b,j,N)%N==sum(
                    neg(i*L,h)*neg(j*L,l)*pow(r,h,N)*pow(t,l,N) for h,l in E)%N

def params():
    alpha=log(9)/log(25)
    ok=[]
    gap=G
    for k in range(1,20001):
        d=alpha*k
        n=(d.l+G//2)//G
        e=min(abs(d.l-n*G),abs(d.h-n*G))
        assert (d.l-n*G)*(d.h-n*G)>0
        if k>=16 and 2*k*gap>G and (not ok or k>2*ok[-1]):
            ok.append(k)
        gap=min(e,gap)
    tested=0
    for k in ok:
        for v in sorted(set([1,k//16,max(1,k//32)])):
            s=4*k*v
            m=k//(16*v)
            R=comb(k+1,2)+comb(s-m+1,2)-comb(s+1,2)
            assert 4*R>=k*k and comb(s+1,2)<=36*v*v*R
            L=(k*v)**7*10**10
            H=L//(400*k*v*v)
            T=log(4*comb(k+1,2))+s*log(L*k+s)+H
            assert 40*k*v*v*T.h<L*G
            assert (1+36*v*v)*Q(1,40*v*v)<Q(3,2)
            assert (k-1)*log(25).h+G<4*k*G
            tested+=1
    print("parameter sets",tested,"k",ok)

if __name__=='__main__':
    C=Counter()
    for L in (3,5,7,9,15,21,35,45,63,105,135,315):
        ps=[p for p in fk.inert_primes(5,1000) if L%lcm(*fk.periods(p))==0]
        if ps:
            for s,k in ((4,5),(5,5),(7,6)):
                for m in range(4):
                    check(L,ps,s,k,m,C)
    print(C)
    params()
