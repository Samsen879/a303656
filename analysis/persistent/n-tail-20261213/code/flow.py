#!/usr/bin/env python3
"""Here: python3 -I -B -S code/flow.py"""
import sys
from pathlib import Path
from math import lcm,prod,gcd
from collections import Counter,defaultdict
from fractions import Fraction as F
from itertools import product
sys.path.insert(0,str(Path(__file__).resolve().parent))
from markers import square,res,top,Cell,fac,fk

def ceilpower(n,k):
    a=1
    while a**k<n:a+=1
    return a

def trial(panel,c,mode,S,stat):
    cells={p:Cell(*fk.periods(p)) for p in panel if top(Cell(*fk.periods(p)).D)>=S}
    N=lcm(*(x.D for x in cells.values()))
    P=[q for q in sorted(fac(N)) if q>=S]
    L=prod(q**b for q,b in fac(N).items() if q<S)
    active={p:tuple(q for q in P if x.D%q==0) for p,x in cells.items()}
    R=max(map(len,active.values()))
    f={}
    for p,x in cells.items():
        z=0 if mode==0 else (3**c[0]+5**c[1])%p
        sol=set(fk.fibre(p,c,z))
        # Haar conditional, multiplied by N^2; visited using actual CRT states.
        f[p]=[(a,b) for a,b in square(x.D) if (a%x.h,b%x.g) in sol]
    def counts(M):
        t={}
        for p,x in cells.items():
            d=gcd(M,x.D);o=N//(x.D//d)
            cnt=Counter(res(y,d) for y in f[p])
            t[p]=(d,{i:v*o*o for i,v in cnt.items()})
        return t
    for m in (2,4,7):
        C=ceilpower(4*R,m-1);t=m*C;K=6*t
        M=L;pre=counts(M)
        for i,q in enumerate(P):
            B=q**fac(N)[q]
            post=counts(M*B)
            k={p:len(T)-i0 for p,T in active.items()
               for i0 in [sum(y<q for y in T)]}
            by={l:[p for p in cells if l in active[p]] for l in P[i:]}
            def sample(tab,w,p):
                d,D=tab[p];return D.get(res(w,d),0)
            prior={}
            for w in square(M):
                U={p:sample(pre,w,p)*K**k[p] for p in cells}
                Z={l:sum(U[p] for p in by[l]) for l in by}
                base={l:sum(U[p] for p in by[l] if q not in active[p]) for l in P[i+1:]}
                prior[w]=(Z,base)
            rows=defaultdict(list)
            for w in square(M*B):
                prev=res(w,M)
                Z,base=prior[prev]
                Y={p:sample(post,w,p)*K**(k[p]-1) for p in by[q]}
                tot=sum(Y.values())
                if tot*t>Z[q]:
                    stat['forced cells']+=1
                    continue
                vals=[base[l]+sum(Y[p] for p in by[l] if l in Y) for l in P[i+1:]]
                rows[prev].append(sum(a**m for a in vals))
                if any(Y[p] for p in by[q] if k[p]==1):
                    assert Z[q]>=t*N*N
                    stat['surviving hits']+=1
            for w,(Z,_) in prior.items():
                row=sorted(rows[w],reverse=True)
                assert 6*len(row)>=5*B*B
                # The extremal permitted kernel can spend at most 2/B² per cell.
                n=B*B//2
                after=2*sum(row[:n])+row[n]
                assert 4*after<=B*B*(Z[q]**m+4*sum(Z[l]**m for l in P[i+1:]))
                stat['worst kernels']+=1
            M*=B;pre=post
        stat['panels']+=1

def checks():
    stat=Counter()
    for panel in ((31,43,71,211),(31,43,71,127,211,631,883),(31,331)):
        for c in fk.CLASSES:
            for mode in (0,1):
                for S in (3,5):
                    trial(panel,c,mode,S,stat)
    print(stat)
    assert stat['forced cells'] and stat['surviving hits']
    n=0
    for m in list(range(2,10))+[16,32,128]:
        for a in range(1,31):
            for b in range(0,a+1):
                for y in (0,1,3,11,28,100,1000):
                    assert (a-b+y)**m<=a**m-b*a**(m-1)+3*m*y*(a**(m-1)+(m*y)**(m-1))
                    n+=1
    print('increment bounds',n)
if __name__=='__main__':checks()
