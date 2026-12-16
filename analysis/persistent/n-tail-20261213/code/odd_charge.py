#!/usr/bin/env python3
"""Here: python3 -I -B -S code/odd_charge.py"""
from math import gcd,prod
from collections import Counter
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from odd_contact import contact,field
from energy import fac

def entropy():
    c=Counter()
    for rad in ((3,5),(3,5,7),(3,5,7,11),(3,5,7,11,13)):
        for r in (0,1,2):
            Z=[a for a in product(*[range(min(3,p)) for p in rad]) if (sum(a)+r)%5]
            w={a:1+(sum(i*b for i,b in enumerate(a))+r)%3 for a in Z}
            d=sum(w.values());ans=F(1)
            for i in range(len(rad)):
                W=Counter()
                for a in Z:W[a[:i]+a[i+1:]]+=w[a]
                for a in Z:
                    ans*=F(W[a[:i]+a[i+1:]],w[a])**w[a]
            assert ans<=F(d**d,prod(q**q for q in w.values()))<=len(Z)**d
            c['entropy']+=1
    for n in range(1,16385):
        if n==1:s=1
        elif list(fac(n).items())==[(n,1)]:s*=n
        assert s<=4**n
        c['primorial']+=1
    print(c)

def flow():
    c=Counter()
    for poly,p in product((11,19,37,67),(3,5,7)):
        a=field(poly);m=len(a)
        if m%p==0:continue
        ct=contact(((0,0),(1,0),(0,1)),a)
        for j in range(1,5):
            # g_0=1+X+Y. g_i=1+X^(p^i)+Y^(p^i), [p]g_i=g_(i-1), i>=1.
            # At each angle, take capacity as the mass; truncate along p-cycles.
            w=[(i+2*j)%4+1 for i in range(j)]
            d=sum(w[i]*p**i for i in range(j))
            W={(x,y):[ct(x*p**i%m,y*p**i%m) for i in range(j+1)]
                for x in range(m) for y in range(m)}
            def mass(x,y):return sum(q*b for q,b in zip(w,W[x,y]))
            total=Counter()
            for x,y in W:
                P=[(x,y)]
                while True:
                    v=(P[-1][0]*p%m,P[-1][1]*p%m)
                    if v==P[0]:break
                    P.append(v)
                J=min(mass(*z) for z in P)
                if not J:continue
                def allocate(z):
                    k=J;t=[]
                    for r,h in zip(w,W[z]):
                        t.append(min(k,r*h));k-=t[-1]
                    assert not k
                    return t
                u=allocate(P[0]);v=allocate(P[1%len(P)])
                hit=[min(b,h) for b,h in zip(u[1:]+[0],v)]
                left=[b-h for b,h in zip(v,hit)]
                assert sum(u)-sum(hit)==sum(left)
                total['matched']+=sum(hit)
                total['mass']+=J
                for i in range(j):
                    v0=left[i]
                    for k in range(i+1):
                        total['visits']+=v0
                        total[k,i]+=v0
                        vj=allocate(P[(k+1)%len(P)])
                        vk=allocate(P[(k+2)%len(P)])
                        b=vj[i-k]
                        if i==k or not b:break
                        v0*=F(min(b,vk[i-k-1]),b)
            assert total['mass']==total['visits']
            for i in range(j):
                for k in range(i+1):
                    assert total[k,i]<=p*d*p**i*min(w[i],w[i-k])
            c['cycles']+=1;c['matched']+=total['matched'];c['mass']+=total['mass']
    print(c)
if __name__=='__main__':
    entropy()
    flow()
