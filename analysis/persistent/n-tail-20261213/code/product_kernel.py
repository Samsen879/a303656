#!/usr/bin/env python3
"""Here: python3 -I -B -S code/product_kernel.py"""
from math import prod,lcm,gcd
from itertools import product
from fractions import Fraction as F
from pathlib import Path
from collections import Counter,defaultdict
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import fk,fac,divisors
from rms_window import log

def crt(a,b,q):
    return (a%q,b%q)

def panel(tags,c,mode,cap,C):
    # Sparse evaluations for genuine fibres.  Use complete q by q blocks.
    Q=(3,5,7)
    M={3:4,5:5,7:6}
    blocks={q:list(product(range(q),repeat=2)) for q in Q}
    active={}
    v={};u={};hit={}
    for p,cut in tags:
        h,g=fk.periods(p);D=lcm(h,g)
        assert 105%D==0
        z=0 if mode==0 else (3**c[0]+5**c[1])%p
        sol=set(fk.fibre(p,c,z));S=sorted(fac(D))
        idx=tuple(Q.index(q) for q in S)
        W=tuple(S[cut:]);active[p]=W
        hit[p]=(idx,{tuple(crt(a,b,q) for q in S) for a,b in product(range(D),repeat=2)
                     if (a%h,b%g) in sol})
        tab={w:F(1) for w in hit[p][1]}
        for q in reversed(W):
            d=defaultdict(F)
            for x,f in tab.items():
                d[x[:-1]]+=f/(q*q)
            masks=idx[:S.index(q)]
            v[p,q]=masks,tab
            u[p,q]=masks,d
            tab={x:1-(1-f)**M[q] for x,f in d.items()}
        initial=u[p,W[0]][1]
        H=Counter(w[:cut] for w in hit[p][1])
        for x,y in initial.items():
            assert y<=F(H[x]*prod(M[q] for q in W[1:]),prod(W)**2)
    def get(p,q,x,y=None):
        mask,tab=(u if y is None else v)[p,q]
        key=tuple(x[i] for i in mask)
        return tab.get(key if y is None else key+(y,),F())
    # Prior masses per path: full kernel, and three separate erased kernels.
    live={():((F(1),)*4,{})}
    for r,q in enumerate(Q):
        on=[p for p,w in active.items() if q in w]
        new={}
        for x,(probs,old) in live.items():
            if not probs[0]:continue
            U={p:get(p,q,x) for p in on}
            first=old|{p:U[p] for p in on if active[p][0]==q}
            erase=[p for p in on if active[p][0]!=q]
            consumed=sum((first[p] for p in erase),F())
            danger=sum((U[p] for p in erase),F())
            rat=probs[0]/probs[1+r]
            # Product form of the telescoping inequality, with no real logs.
            upper=prod((1-U[p])**M[q]/(1-first[p])**4 for p in erase)
            assert rat<=upper
            C['prefix']+=1
            if rat<1:C['suppressed']+=1
            cost=sum(U.values())
            if cost>cap:
                C['break']+=1
                if cost-danger<=cap/2 and consumed<=cap*M[q]/16:
                    C['late break']+=1
                    assert danger>cap/2
                    assert rat<1
                continue
            # Deliberately allow zero baseline mass and all previous blocks.
            shift=sum(2*a+3*b for a,b in x)
            b=[(2*(j%2) if j else 1) for i in range(q*q) for j in [(i+shift)%(q*q)]]
            b=[F(y,sum(b)) for y in b]
            assert max(b)<=F(2,q*q)
            T=[[1-get(p,q,x,y) for p in on] for y in blocks[q]]
            kernels=[]
            for z in [None]+list(Q):
                gone=[p for p in on if z and q<z and z in active[p]]
                base=[mass*prod(t for p,t in zip(on,row) if p not in gone)
                      for row,mass in zip(T,b)]
                Z=sum(base)
                assert Z>=1-2*cap
                if z:
                    assert Z>=Z0 and Z-Z0<=2*sum(U[p] for p in gone)
                    assert Z<=Z0*(1+4*sum(U[p] for p in gone))
                    assert Z*prod((1-U[p])**4 for p in gone)<=Z0
                else:Z0=Z
                kernels.append([b0/Z for b0 in base])
                C['norm']+=1
            for y,row in zip(blocks[q],zip(*kernels)):
                if not row[0]:continue
                px=x+(y,)
                for p in on:
                    if q==active[p][-1]:
                        idx,S=hit[p]
                        assert tuple(px[i] for i in idx) not in S
                        C['avoided']+=1
                if q<Q[-1]:
                    new[px]=tuple(a*b for a,b in zip(probs,row)),first
        live=new

def check():
    C=Counter()
    for tags in (((31,0),(71,0),(211,1)),((43,1),(71,0),(211,0)),
                 ((211,0),),((31,1),(43,0),(71,1),(211,2)),((71,0),)):
        for c,mode,cap in product(fk.CLASSES,(0,1),(F(1,4),F(1,8),F(1,20))):
            panel(tags,c,mode,cap,C)
    print(C)
    assert C['avoided'] and C['suppressed'] and C['break'] and C['late break']

def shape(h,g,C):
    D=lcm(h,g);w=gcd(h,g);k=D//w
    assert D*w==h*g
    R={q:q**e for q,e in fac(D).items()}
    for s,Q in R.items():
        lo=prod(v for q,v in R.items() if q<s)
        hi=k//gcd(k,lo)
        J=gcd(lo,w)
        A2=min([F(Q)]+[v*max(1,F(Q,q*q)) for q,v in R.items() if q>s])
        assert A2**2>=Q
        for q,v in R.items():
            if q<s:continue
            if q==s or Q<=q*q:
                assert A2<=v
            else:
                assert q>s and A2*q*q<=v*Q and D%(v*Q*lo)==0
                C['large Q']+=1
            C['activation incidences']+=1
        for d in divisors(lo):
            ab=gcd(d,h)*gcd(d,g);kd=d*d//ab
            assert ab==d*gcd(d,w) and k%kd==0 and (k//kd)**4*d**5<=hi**4*lo**5
            assert ab*ab<=d*lo*J**2
            assert (k*gcd(d,w))**2<=k*k*J*J
            if k*J<=A2:
                C['light floor']+=1
                # (k sqrt(lo) J/(sqrt D A)) / (D^1/6 k^2/3 J^1/3/A^2/3) <= D^-1/6
                assert k*k*lo**3*J**4<=D**3*A2
            C['divisors']+=1

def clips(p,h,g,C):
    D=lcm(h,g);K=h*g;w=gcd(h,g)
    for c in fk.CLASSES:
        for z in (range(1,p) if p<160 else (287,)):
            pts=fk.fibre(p,c,z)
            if not pts:continue
            for d in divisors(D):
                a,b=gcd(d,h),gcd(d,g)
                N=K//(a*b)
                ids=Counter((i%a,j%b) for i,j in pts)
                if p**3>K**2:assert max(ids.values())**3<=125*N
                for shift in (F(1,2),1,2,4,8):
                    lam=F(shift)/N
                    high=[v for v in ids.values() if v>2+F(8*N,p)+shift]
                    assert F(sum(high),K)*lam**2*K*K<=512*a*b
                    C['real clips']+=1
                    if high:C['nonempty clip']+=1

def scales():
    for b in (40,41,64,100,128,500,1000,10**4,10**6,10**14):
        B=b-3*log(b)
        x=log(b)
        assert B>F(b,2)
        assert 14*log(10)+log(2)<35
        assert F(2,b)+log(33)+F(33*b,33*b-1)<F(47,10)
        assert 2*log(2)+F(b+2,b*b)<F(3,2)
        assert 40*b+300*log(2)<F(2**min(b,256),10*b)
        assert 2*b+12<F(2**min(b,256),10*b)
        assert b*(b+35+2*log(b+2))<F(2**min(b,256),100*b)
        assert F(2,b)+F(33*b,33*b-1)+F(71,100)+F(1,100)<F(9,5)
        assert 32*b*(F(11,10)/B)>34
    assert 2500>1001*log(2)
    print('outward scale checks',10)

def linemass():
    n=0
    for p in fk.primes_upto(200):
        if p<=5 or p%4!=3:continue
        h,g=fk.periods(p);D=lcm(h,g)
        for c in fk.CLASSES:
            sol=set(fk.fibre(p,c,0))
            points=[(2*a+c[0],2*b+c[1]) for a,b in product(range(D),repeat=2)
                    if (a%h,b%g) in sol]
            assert len(points) in (0,D)
            for d in divisors(D):
                count=Counter(crt(x,y,d) for x,y in points)
                for (x,y),z in count.items():
                    assert z*d==D
                    assert all((x*j-y*i)%d==0 for i,j in count)
                    n+=1
    print('zero projections',n)

def arithmetic():
    C=Counter()
    for h in range(1,150,2):
        for g in range(1,150,2):
            shape(h,g,C)
    for q in (3,5,7,11):
        for r in (13,17,23):
            for a in (4,6,8,10):
                shape(3**3*q**a*r**2,3*5*q*r*31,C)
    for p in fk.primes_upto(160):
        if p>5 and p%4==3:clips(p,*fk.periods(p),C)
    clips(2243,*fk.periods(2243),C)
    assert C["nonempty clip"]
    print(C)
    scales()

def merge():
    c=F(1,10**10);add=F(2,10**8)
    assert F(999,1000)/4+F(1,25000)+add+3*c<F(1,4)
    mid=F(999,2000)+F(1,25000)+F(2,4350)+add+3*c
    assert mid<F(1,2)
    assert F(1,6)+F(1,25000)+F(2,4*10**9)+add+3*c<F(167,1000)
    assert F(219,2000)+F(1,20)+F(167,1000)<F(1,3)
    assert F(1,25000000)+F(1,2**22)+F(7,10**8)+3*c<F(1,10**6)
    count=0
    for delta,t,a in product((F(1,4),F(1,3),F(1,2)),
                             (c,F(1,10**5),F(1,50),F(1,16)),range(101)):
        u=F(a,100);m=min(delta-3*t,u)
        assert (1-delta+3*t)*(1-2*t)>=1-delta
        assert (1-m)*(1-2*t)>=1-min(delta,u+3*t)
        assert max(0,u-delta+3*t)/((1-delta+3*t)*(1-2*t))<=max(0,u-delta+3*t)/(1-delta)
        count+=1
    s=F(798137,10**6)+F(44,219)+F(17,10**6)+F(89,256000)+F(19,100000)+F(1,2**85)
    assert s<F(99960489825914,10**14)
    print('density comparisons',count,'mid slack',F(1,2)-mid,'budget upper 1e-14',s*10**14//1+1)
    assert sum((i%59==0 and j%59==0) for i,j in fk.fibre(2243,(0,0),287))==4

if __name__=='__main__':
    check()
    arithmetic()
    linemass()
    merge()
