"""Here: python3 -I -B -S code/triadsplit.py"""
from itertools import product
from functools import lru_cache
from fractions import Fraction as F
from math import gcd,prod,floor,ceil
from collections import Counter
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from moments import fk,fac,divisors
from marginal import phi
from triad import root,weight
@lru_cache(None)
def units(m):
    return tuple(i for i in range(m) if gcd(i,m)==1)
@lru_cache(None)
def local(p,b,a):
    # Compute the traces by the definition on the full group, using conjugation.
    m=p**b;h=p**a;V=units(m)
    if not a:return {(0,v):len(V)*(v==1) for v in V},[len(V)]
    G=list(product(range(h),V))
    def mul(g,z):return (g[0]+g[1]*z[0])%h,g[1]*z[1]%m
    def inv(g):
        r=pow(g[1],-1,m)
        return -r*g[0]%h,r
    conj={g:Counter(mul(inv(k),mul(g,k)) for k in G) for g in G}
    signs=[];trace=Counter()
    for j in range(b-a+1):
        if not j:
            H={(0,v) for v in V}
        else:
            x=(1,pow(1+p,p**(j-1),m));H=set();g=(0,1)
            while g not in H:
                H.add(g);g=mul(g,x)
            assert len(H)==p**(b-j)
        W={(r+u*(h//p),v) for r,v in H for u in range(p)}
        W={(r%h,v) for r,v in W}
        assert len(W)==p*len(H)
        for sign,K in [(1,H),(-1,W)]:
            n=len(G)//len(K)
            assert n*len(K)==len(G) and n<=m
            signs.append(sign*n)
            for g in G:
                d=sum(x for k,x in conj[g].items() if k in K)
                assert d%len(K)==0
                trace[g]+=sign*(d//len(K))
    assert sum(signs)==len(V)
    for (x,v),n in trace.items():
        assert phi(h)*n==(v==1)*len(V)*(h*(x==0)-h//p*(x%(h//p)==0))
    return trace,signs
def actions(m,t):
    H={}
    for w in product(range(m),repeat=t):
        g=gcd(m,*w);r=m//g
        y=tuple(z//g for z in w)
        z=min(tuple(a*b%r for a in y) for b in units(r))
        H[r,z]=None
    whole=prod(1+sum((p**(a*t)-p**((a-1)*t))//phi(p**a) for a in range(1,b+1)) for p,b in fac(m).items())
    assert len(H)==whole
    full=Counter()
    size=cnt=0
    for r,z in H:
        vlist=[];D=[]
        for p,b in fac(m).items():
            a=fac(r).get(p,0)
            V,n=local(p,b,a)
            vlist.append((p**a,V))
            D.append(n)
        span=[prod(h) for h in product(*D)]
        assert sum(1 if n>0 else -1 for n in span)==(r==1)
        assert sum(span)==phi(m)
        assert all(abs(n)<=m for n in span)
        size+=sum(abs(n)==m for n in span)
        cnt+=len(span)
        values=[phi(r)*prod(V[j%h,1] for h,V in vlist) for j in range(r)]
        for y in product(range(m),repeat=t):
            dot=sum(u*w for u,w in zip(z,y))%r
            full[y]+=values[dot]
    for y,s in full.items():
        assert s==phi(m)*m**t*int(not any(y))
    assert size==prod((p**(b*t)-p**((b-1)*t))//phi(p**b) for p,b in fac(m).items())
    assert cnt==prod(1+sum(2*(b-a+1)*(p**(a*t)-p**((a-1)*t))//phi(p**a)
                              for a in range(1,b+1)) for p,b in fac(m).items())
    print('m,t,cyclic,total terms,max degree terms,translations',m,t,len(H),cnt,size,len(full))
def small():
    P=[p for p in fk.primes_upto(1024) if p%4==3]
    z=Counter()
    out=[[],[],[]]
    for row in (root/'zetar.txt').read_text().splitlines():
        if not row.startswith('interval '):continue
        m,u,v,l,h=map(int,row.split()[2:])
        items=[(m,1),(1,m),(m,m)]
        if (u,v) not in items:continue
        j=items.index((u,v));t=1+int(j==2)
        S=F(0)
        for r in range(3,31,2):
            for p in P:
                if p<=m:continue
                e=p**r-1
                if e>=2**30:break
                if e%m==0 and pow(9,e//u,p)==pow(25,e//v,p)==1:S+=F(1,r*(e+1))
        L=F(l,10**9)+S;R=F(h,10**9)+S+F(4,2**20)
        z['neg' if R<0 else 'pos' if L>0 else 'mix']+=1
        a=F(weight(m,t),1<<30);b=a+F(1,1<<30)
        out[j].append((min(a*L,b*L),max(a*R,b*R)))
        print('U x1e9',m,u,v,floor(L*10**9),ceil(R*10**9))
    print('small signs',sorted(z.items()))
    for j,y in enumerate(out):
        assert len(y)==20
        print('W0 x1e9',j,floor(sum(s for s,h in y)*10**9),ceil(sum(h for s,h in y)*10**9))
def main():
    for m in [3,5,7,9,15,21,25,27,45]:
        for t in (1,2):actions(m,t)
    small()
if __name__=='__main__':main()
