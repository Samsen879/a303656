"""Here: python3 -I -B -S code/cyclicprimes.py | cmp - code/receipts/cyclicprimes.txt"""
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import gcd,lcm
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from primeindex import mu,fk,phi
from powercorr import all_roots

def constants():
    j=256
    assert 480*32<16384
    tail=24*j*(16384*j*(j+1))**2*(j+1)**2
    assert tail<2**j and F(257,256)**7<2
    assert F('.0981')+F('.00316')<F('.101267939787')
    assert F(995,1000)**2>F('.99') and F(1,2**(14*j))<F(5,1000)
    print('tail ratio < 2^-',j-tail.bit_length(),sep='')

def group(m,u,v):
    # Affine coordinates for all elements, no assumptions on commutativity.
    G=list(product((a for a in range(m) if gcd(a,m)==1),range(u),range(v)))
    at={g:i for i,g in enumerate(G)}
    b=len(G)
    assert G[0]==(1,0,0) and b==phi(m)*u*v
    prod=[[at[(a*d%m,(e+a*h)%u,(k+a*t)%v)] for d,h,t in G] for a,e,k in G]
    cyc={}
    powers=[]
    for g in range(b):
        v0=[0]
        while (h:=prod[g][v0[-1]])!=0:
            assert h not in v0
            v0.append(h)
        powers.append(v0)
        if len(v0)%2 and len(v0)<=45:
            cyc[frozenset(v0)]=g
    # Compute the permutation characters by coset representatives then compare powers.
    checks=0
    J={}
    for H in cyc:
        remain=set(range(b));cos=[]
        while remain:
            x=min(remain)
            C={prod[x][h]for h in H}
            assert len(C)==len(H) and C<=remain
            remain-=C
            cos.append((x,C))
        J[H]=[len(H)*sum(row[x] in C for x,C in cos)for row in prod]
        assert J[H][0]==b
    rows={}
    for s in range(1,46,2):
        r=[0]*b
        for B in cyc:
            if s%len(B):continue
            for H,f in J.items():
                if H<=B:
                    t=mu(len(B)//len(H))
                    for i,w in enumerate(f):r[i]+=t*w
        for i,w in enumerate(r):
            assert w==b*(s%len(powers[i])==0)
        rows[s]=r
        checks+=b
    cancelled=0
    for k in range(1,46):
        for x,pw in enumerate(powers):
            for sign in (-1,1):
                y=sum(mu(s)*row[pw[(k//s)%len(pw)]] for s,row in rows.items()
                       if k%s==0 and sign**(k//s)==-1)
                assert y==b*(sign==-1 and x==0 and k==1)
                cancelled+=1
    return b,len(cyc),checks,cancelled

def primepowers():
    tests=0
    loss=0
    for p in fk.primes_upto(2000):
        if p<=5:continue
        h,g=fk.periods(p)
        for u,v in product((1,3,5,7,9),repeat=2):
            m=lcm(u,v)
            if m==1 or m%p==0:continue
            for k in range(1,16,2):
                # Test splitting of prime powers in the full field via the quotient algebras.
                hit=p%4==3 and pow(p,k,m)==1 and all_roots(p,k,u,9) and all_roots(p,k,v,25)
                paid=sum(mu(s) for s in range(1,k+1) if k%s==0)*hit
                assert paid==(p%4==3 and k==1 and (p-1)%(2*u*h)==0 and (p-1)%(2*v*g)==0)
                tests+=1
                if k>1 and hit:loss+=1
    print('prime power rows',tests,'nonzero higher powers cancelled',loss)

if __name__=='__main__':
    constants()
    stats=[0]*4
    n=0
    for u,v in product(range(1,16,2),repeat=2):
        m=lcm(u,v)
        if 1<m<=21 and phi(m)*u*v<=300:
            a=group(m,u,v)
            stats=[x+y for x,y in zip(stats,a)]
            n+=1
    print('groups',n,'elements, cyclic, (2892), (2893)',*stats)
    primepowers()
    print('PASS')
