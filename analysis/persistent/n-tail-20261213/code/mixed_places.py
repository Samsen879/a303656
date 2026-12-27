# OPENBLAS_NUM_THREADS=1 python3 -I -B code/mixed_places.py
"""Exact mixed-order lines, local powers, evaluation ideals, and angular denominators."""
from collections import Counter,defaultdict
from math import gcd,lcm,prod,log
from itertools import product,combinations
from random import Random
from pathlib import Path
from fractions import Fraction as F
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from skew import fac,basis,dirs,dot,fk
from arch_window import bez
from centered_products import indices,vertices
from torus_interpolant import mk,smith as smith_plain
from hankel_box import det
from quiet_torsion import subgroup
from jet_weights import piv
from sympy import isprime,Matrix,factorint
C=Counter()
rng=Random(18109)

def lists():
    for ds in [(5,7,9),(7,9,11),(9,15),(9,11,15),(15,25,27),(25,27,45),(27,45,49),(45,63,75,81)]:
        for j in range(4):
            yield [(d,*v) for d in ds for v in rng.sample(list(dirs(d)),j+2)]

def local_powers(M):
    for p in [2,3,5,7,11,13,17,19,23]:
        mu=M//(p**fac(M).get(p,0))
        a=lcm(*(q-1 for q in fac(mu))) if mu>1 else 1
        d0=gcd(pow(p,a,mu)-1,mu)
        assert all(d0%q==0 for q in fac(mu))
        assert d0<=a*p**sum(q-1 for q in fac(mu))
        for q in fac(mu//d0):
            assert pow(p,a*(mu//d0//q),mu)!=1
        assert pow(p,a*(mu//d0),mu)==1%mu
        if p in fac(M):
            for d in (M,mu,1):
                f=d//(p**fac(d).get(p,0))
                n=1;v=p%f
                while v!=1%f:n+=1;v=v*p%f
                assert (prod(q**(e-1)*(q-1) for q,e in fac(f).items())//n)<=d0
                C['orbit indices']+=1
        C['principal subgroups']+=1

def mask(L):
    P,M=vertices(L,True)
    D=max(d for d,_,_ in L);assert 2*min(d for d,_,_ in L)>D
    p=next(1+i*M for i in range(1,2000) if isprime(1+i*M));g=subgroup(p,M)
    for r in [(0,1),(1,0),(1,1),(3,-2),(5,1),(-1,4),(-3,-5)]:
        w=bez(*r)
        groups=defaultdict(lambda:defaultdict(list))
        for X,j in P.items():
            assert len(j)==1
            d,a,b=L[j[0]]
            groups[dot(X,r)%M][d].append((X,dot(X,w)%M,j[0]))
        for u,S in groups.items():
            if len(S)<2:continue
            k=M//gcd(M,u)
            P0,z0,_=rng.choice([v for S0 in S.values() for v in S0])
            count=0
            def one(d,V,z):
                J=d//k
                B={(a-z0)*J%M for _,a,j in V}
                assert len(B)<=len({j for _,a,j in V})
                m=1
                if 0 in B:
                    m=sum(pow(g,l*(z-z0),p) for l in range(J))*pow(J,-1,p)%p
                    C['geometric factors']+=1
                else:C['outside factors']+=1
                for t in B-{0}:
                    h=pow(g,t,p)
                    m=m*(pow(g,(z-z0)*J,p)-h)*pow(1-h,-1,p)%p
                    assert M//gcd(M,t)<=D**2
                return m
            for V in S.values():
                for X,z,_ in V:
                    assert prod(one(d,V1,z) for d,V1 in S.items())%p==int(X==P0)
                    C['mixed mask values']+=1
            C['mixed lines']+=1
    B={j:sorted(basis(a,b,d),key=lambda v:dot(v,v)) for j,(d,a,b) in enumerate(L)}
    j=max(B,key=lambda j:dot(B[j][0],B[j][0]));d,a,b=L[j]
    for i,(v,w) in B.items():
        if i==j:continue
        if dot((a,b),v)%d==0:
            assert dot(v,v)==dot(B[j][0],B[j][0])
            assert dot((a,b),w)%d!=0
            C['changed relation']+=1
        C['separated orbits']+=1
    def coords(X,O):
        return [D*F((x-o+M//2)%M-M//2,M) for x,o in zip(X,O)]
    I=indices(2)
    for _ in range(3):
        S=rng.sample(list(P),len(I))
        B=[coords(X,S[0]) for X in S]
        v=[[x**i*y**j for i,j in I] for x,y in B]
        z=abs(Matrix(v).det())
        if z:
            assert z*D**(2*len(I)*2)>=1
            C['rational minors']+=1
        for (x,y),(a,b) in combinations(B,2):
            assert max(abs(x-a),abs(y-b))*D**2>=1
            C['angle separation']+=1

def smith(V):
    for p in (1000003,1000033,1000037,1000039):
        I=sorted(piv(V,p))
        if len(I)==len(V):break
    else:raise ValueError("need another modulus")
    d=abs(det([[row[i] for i in I] for row in V]))
    assert d
    # The column lattice contains d Z^n. Eliminate one coordinate modulo d at a time.
    M=[list(c) for c in zip(*V)]
    n=len(V);B=[]
    for i in range(n):
        g=d;y=[0]*(n-i-1)
        for x in M:
            t=gcd(g,x[0]);b=pow(x[0]//t,-1,g//t);a=(t-b*x[0])//g
            y=[(a*u+b*v)%d for u,v in zip(y,x[1:])];g=t
            if g==1:break
        B.append([0]*i+[g]+y)
        M=[[(v-(x[0]//g)*u)%d for u,v in zip(y,x[1:])] for x in M]+[
            [(-u*(d//g))%d for u in y]]
        M=[x for x in M if any(x)]
    for i in reversed(range(n)):
        for j in range(i+1,n):
            t=B[i][j]//B[j][j]
            if t:B[i]=[u-t*v for u,v in zip(B[i],B[j])]
    u,a=smith_plain(B)
    assert d%u==0 and u==prod(B[i][i] for i in range(n))
    if n<=15:
        assert (u,a)==smith_plain(V)
        C['direct Smith']+=1
    C['bounded Hermite']+=1
    return u,a

def evaluate(L):
    P,M,rows=mk(L)
    if len(P)>55:return
    n=len(P)
    for T in range(1,n+1):
        V=rows(T)
        if len(piv(V,1000003))==n:break
    assert len(piv(V,1000003))==n
    u,a=smith(V)
    I=indices(T+1);V=rows(T+1);v,_=smith(V)
    for s in (1,2):
        x,y=9**s,25**s;g=1
        for d in sorted({d for d,_,_ in L}):
            U=gcd(x**d-1,y**d-1)
            for p,e in factorint(U).items():
                p=int(p);e=int(e)
                if M%p==0:continue
                if lcm(fk.order(x,p),fk.order(y,p))!=d:continue
                z=subgroup(p,d)
                if any((pow(z,t*b,p),pow(z,t*c,p))==(x%p,y%p)
                       for d0,b,c in L if d0==d for t in range(d) if gcd(t,d)==1):
                    g*=p**e
        J,_=smith(V+[[x**i*y**j for i,j in I]])
        assert J%v==0 and (J//v)%g==0
        h=(J//v)//g
        # Intersection of all the local ideals may add a factor at primes of M.
        for p,e in factorint(h).items():
            e=int(e);p=int(p)
            if M%p:
                assert a%(p**e)==0
            else:
                assert (a*gcd(x**M-1,y**M-1))%p**e==0
                C['ramified excess']+=1
        C['compressed evaluations']+=1
        if g>1:C['ordinary factors']+=1

def real_primes():
    R=defaultdict(list)
    for p in fk.inert_primes(7,30001):
        h,g=fk.periods(p);d=lcm(h,g)
        if d<=125:
            z=subgroup(p,d)
            table={pow(z,i,p):i for i in range(d)}
            R[d].append((d,table[9%p],table[25%p],p))
    for d in R:
        V=[v for e in R if d<2*e<=2*d for v in R[e]]
        for i,j in product(range(-8,9),repeat=2):
            if not (i or j):continue
            P=prod(p for e,a,b,p in V if (i*a+j*b)%e==0)
            A=9**max(i,0)*25**max(j,0)-9**max(-i,0)*25**max(-j,0)
            assert A and A%P==0
            if P>1:C['real product checks']+=1
    for s in range(1,6):
        L=[]
        for d in [5,7,9]:
            U=gcd(9**(s*d)-1,25**(s*d)-1)
            for p in factorint(U):
                p=int(p)
                if p==2 or lcm(fk.order(9**s,p),fk.order(25**s,p))!=d:continue
                z=subgroup(p,d);B={pow(z,i,p):i for i in range(d)}
                L.append((d,B[pow(9,s,p)],B[pow(25,s,p)]))
        if s==1 and L:evaluate(L)
    # Include at least one actual direction in a mixed plus an unselected orbit.
    for d,L in R.items():
        if d>19 or d<5:continue
        e=d-2
        evaluate([L[0][:3],(e,1,1)])

def constants():
    for k in [10**60,10**78,10**90,10**120]:
        z=k**(1/3);y=z/1.e5
        assert 6*y/log(y)*log(k+1)<z/2
        assert 2*y+12500*z*y*y < k/100
        assert 1.e6*(2*log(k+1)+2)*k**(-0.5)<0.001
        C['support scales']+=1

if __name__=='__main__':
    for M in sorted({lcm(*(d for d,_,_ in L)) for L in lists()}):local_powers(M)
    for L in lists():
        mask(L);evaluate(L)
    evaluate([(21,1,2),(15,1,1)])
    real_primes();constants();print(C)
