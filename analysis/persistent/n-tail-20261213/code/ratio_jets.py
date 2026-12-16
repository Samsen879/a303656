#!/usr/bin/env python3
"""Here: python3 -I -B -S code/ratio_jets.py"""
from math import gcd
from collections import Counter
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import fk,divisors

def real():
    stat=Counter()
    for p in fk.inert_primes(5,211):
        h,g=fk.periods(p)
        H,f=max(h,g),min(h,g)
        A,Y=(9,25) if H==h else (25,9)
        B=[pow(Y,j,p) for j in range(f)]
        inv=[0]+[pow(i,-1,p) for i in range(1,p)]
        for C in fk.CLASSES:
            u,v=3**C[0],5**C[1]
            for z in (1,(u+v)%p):
                if not z:continue
                t=(z*inv[v if H==h else u])%p
                pts=fk.fibre(p,C,z)
                if H!=h:pts=[(j,i) for i,j in pts]
                for d in divisors((p-1)//2):
                    a,c=gcd(H,d),gcd(f,d)
                    group={pow(A,a*i,p) for i in range(H//a)}
                    cells=Counter((i%a,j%c) for i,j in pts)
                    pairs=Counter((l-j)%f for i,j in pts for k,l in pts
                                  if i!=k and (i-k)%a==0 and (l-j)%c==0)
                    assert 0 not in pairs
                    P=sum(n*(n-1) for n in cells.values())
                    assert sum(pairs.values())==P
                    for r,N in pairs.items():
                        assert r%c==0
                        T=sum((t-B[r]*x)*inv[(t-x)%p]%p in group for x in B)
                        assert N<=T<=min(H//a,f)
                        stat['ordered ratios']+=1
                        stat['strict']+=N<T
                    assert sum(n for n in cells.values() if n>=2)<=P
                    assert P<=(f//c-1)*min(H//a,f)
                    stat['cases']+=1
                    stat['positive pairs']+=P>0
                    stat['short fixed']+=c==f
                    stat['index >2']+=H<(p-1)//2
    print(stat)

def ranges():
    # Ceil cube root and integer inequalities, with K rounded up only for testing.
    stat=Counter()
    for p,base in ((786433,10),(998244353,3)):
        assert all(pow(base,(p-1)//q,p)!=1 for q in divisors(p-1) if q>1)
        for f,h in ((8192,8192),(8192,16384),(16384,8192),(16384,32768),
                    (32768,8192),(65536,16384)):
            x,y=max(f,h),min(f,h)
            L=f*h
            K=max(round(L**(1/3)),(L+p-1)//p)
            while K**3<L:K+=1
            if y<=16*K: continue
            I=L//(16*K*K)
            J=(y+4*K-1)//(4*K)
            Z=(x+4*K-1)//(4*K)
            m=I//4
            assert I>=16 and m*5>=I
            assert I*J*Z>m*I+m*(m-1)
            assert I<=y and I*Z<=x
            assert I+(Z-1)*y<p
            D=I-1+(J-1)*x+(Z-1)*y
            assert D<p and D<=64*K*m
            s=pow(base,(p-1)//f,p)
            r=s;t=3
            n=sum(pow((t-r*w)*pow(t-w,-1,p),h,p)==1
                  for w in (pow(s,j,p) for j in range(f)) if t!=w)
            assert m*n<=D
            stat['rectangles']+=1
            stat['unequal']+=x!=y
            stat['hits']+=n
    assert stat['unequal']
    print(stat)

if __name__=='__main__':
    assert __debug__
    real();ranges()
