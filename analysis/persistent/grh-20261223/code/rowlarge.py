"""Here: python3 -I -B -S code/rowlarge.py | cmp - code/receipts/rowlarge.txt
Integer ceilings on incidence weights. Actual primes via slotcheck.prime.
"""
from collections import Counter,defaultdict
from fractions import Fraction as F
from math import isqrt,gcd,prod,lcm,ceil
from pathlib import Path
from random import Random
from functools import lru_cache
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from rowmix import proj,params,weights,fk
from slotcheck import prime,order
def cubert(v):
    z=1<<((v.bit_length()+2)//3)
    while True:
        t=(2*z+v//(z*z))//3
        if t>=z:break
        z=t
    assert z**3<=v<(z+1)**3
    return z
def single(p,x,y):
    v=x*y
    row=min(x,y)
    rect=(1+isqrt(1+4*(x-1)*(y-1)))//2
    root=(v+isqrt(p**3))//p
    aux=1+max(cubert((52**3*v)//25**3),4*v//p)
    return min(row,rect,root,aux)
def bound(p,h,g,q):
    D=lcm(h,g);k=D//gcd(h,g)
    r=D
    while r%q==0:r//=q
    c=1;terms=[(1,1)]
    for t,j in fk.factorize(r).items():
        terms=[(e*t**i,a*(t if i in (0,j) else t-1)) for e,a in terms for i in range(j+1)]
        c*=t+1
    assert sum(w*(r//e) for e,w in terms)==c*r
    s=0
    for e,w in terms:
        L=D//e;x=h//gcd(h,e);y=g//gcd(g,e)
        assert lcm(x,y)==L and x*y*gcd(L,k)==L**2
        s+=w*e*gcd(L,k)*single(p,x,y)
    return F(s,c*D),len(terms)
def small():
    z=0;M=0
    for p in fk.inert_primes(7,350):
        _,q,h,g,n,D,u,v,r=params(p)
        if r>25:continue
        P=proj(r);t=len(P[0]);L=D//r
        s,b=bound(p,h,g,q)
        m=weights(r)
        assert len(m)==b
        X=[3*pow(9,i,p)%p for i in range(D)]
        Y=[pow(25,i,p) for i in range(D)]
        T=defaultdict(Counter)
        for i,x in enumerate(X):
            for j,y in enumerate(Y):
                if (x+y)%p:T[(x+y)%p][i%r*r+j%r]+=1
        for B in T.values():
            w=Counter();a=Counter()
            for i,y in B.items():
                x1,x2=divmod(i,r)
                for j in P[i]:w[j]+=y
                for d in m:a[d,x1%d,x2%d]+=y
            for i in B:
                x1,x2=divmod(i,r)
                f=F(sum(w[j] for j in P[i]),t*L)
                v=sum(y*d*d*a[d,x1%d,x2%d] for d,y in m.items())/(r*L)
                assert v==f<=s
                z+=1
        M+=1
    print('small panels and direct occupied cells',M,z)
def big():
    ps=fk.primes_upto(2**20);n=len(ps);rng=Random(233165)
    assert ps[1]==3 and ps[n//4]>100000
    seen=set();bins=defaultdict(Counter);eg=[];tot=0
    for j in range(50000):
        i=rng.randrange(n//4,n);q=ps[i]
        L=[3,q,ps[rng.randrange(1,16)]]
        while prod(L)<2**58:
            L.append(ps[rng.randrange(1,i+1)])
        M=prod(L);fac=Counter(L);p=2*M+1
        assert 2**59<p<2**79
        if p in seen or not prime(M,fac):continue
        seen.add(p)
        h,g=(order(p,x,fac) for x in (9,25))
        D=lcm(h,g);k=D//gcd(h,g);C=M//D
        assert M%D==0 and pow(3,D,p)==p-1
        if D%q:continue
        v,N=bound(p,h,g,q)
        assert v>0
        tot+=N
        kind=(int(C>1),int(k>31))
        a=bins[kind];a['n']+=1
        a['unit']+=v<=1;a['both']+=v<F(D,max(h,g))
        a['unit_no_full']+=v<=1 and max(h,g)<D
        a['no_full']+=max(h,g)<D
        a['ordinary']+=10**6*g//D
        a['mixed']+=int(10**6*min(1,1/v))
        if k>31 and v<=1 and max(h,g)<D and len(eg)<4:
            eg.append((p,q,h,g,C,k,ceil(v*10**9)))
    print('distinct primes, q divides D, total divisor terms',len(seen),sum(x['n'] for x in bins.values()),tot)
    for k,r in sorted(bins.items()):print(k,*sorted(r.items()))
    print('examples p q h g C k upper x1e9',*eg)
if __name__=='__main__':small();big()
