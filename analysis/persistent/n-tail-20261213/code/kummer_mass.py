#!/usr/bin/env python3
"""Here: python3 -I -B -S code/kummer_mass.py"""
from math import gcd,lcm,prod
from collections import Counter
from itertools import product
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import fk,divisors
from rms_window import log

signs=list(product((1,-1),repeat=2))

def test_primes():
    cnt=Counter()
    first={}
    for p in fk.primes_upto(200000):
        if p%15!=1:continue
        D=lcm(*fk.periods(p))
        if D%2==0 or D%15:continue
        x,y=pow(3,D,p),pow(5,D,p)
        assert x in (1,p-1) and y in (1,p-1)
        k=(fk.is_inert(p),1 if x==1 else -1,1 if y==1 else -1)
        if k[0]:assert k[1:]==(-1,1)
        cnt[k]+=1
        first.setdefault(k,(p,D))
    print(dict(cnt),first)
    assert len(first)==5

def actual():
    cnt=Counter()
    for L in sorted(set(range(1,160,2))|{3**i*5**j for i in range(8) for j in range(5) if 3**i*5**j<50000}):
        x,y=3**L,5**L
        a,b=x*x,y*y
        q=gcd(a-1,b-1)
        assert prod(gcd(x-u,y-v) for u,v in signs)==4*q
        cnt['odd L']+=1
        for n in divisors(2*L):
            if n>19:continue
            U,V=3**(2*L//n),5**(2*L//n)
            assert U**n==a and V**n==b
            for t in range(n):
                z=U*V**t
                assert z<b and gcd(z-1,b-1)==gcd(q,z-1)
                cnt['line']+=1
            if not fk.is_prime(n):continue
            g=prod(gcd(U*V**t-1,b-1) for t in range(n))*gcd(a-1,V-1)
            # away from n, each prime power selects all lines or one line
            h=q*gcd(U-1,V-1)**n
            if n!=2:assert g==h
            while g%n==0:g//=n
            while h%n==0:h//=n
            assert h==g
            cnt['pencil']+=1
    print(cnt)

def mul(P,Q):
    R=Counter()
    for (i,j),c in P.items():
        for (a,b),e in Q.items():R[i+a,j+b]+=c*e
    return {t:c for t,c in R.items() if c}

def ev(P,x,y):
    return sum(c*x**i*y**j for (i,j),c in P.items())

def twists(P):
    R={(0,0):1}
    for u,v in signs:
        Q={(i,j):c*u**i*v**j for (i,j),c in P.items()}
        if Q[(0,0)]<0:Q={k:-c for k,c in Q.items()}
        yield Q

def deg(P):return max(i+j for i,j in P)
def h(P):return log(sum(abs(c) for c in P.values()))

def twists_test():
    cnt=Counter()
    for x in (3,5,12,17,50,2**2048+1,2**12000+1):
        for r,y in ((1,x+2),(2,x*x-2),(4,x+2)):
            if r==1:
                u,v=y*y-1,x*x-1
                g=gcd(u,v);u//=g;v//=g
                C={(1,0):-u,(0,1):v,(0,0):u-v}
                P={(2*i,2*j):c for (i,j),c in C.items()}
            elif r==2:
                C={(2,0):1,(1,0):-4,(0,0):4,(0,1):-1}
                P={(2,0):-1,(0,0):2,(0,1):1}
            else:
                C={(2,0):1,(0,2):1,(1,1):-2,(1,0):-8,(0,1):-8,(0,0):16}
                P={(1,0):1,(0,0):2,(0,1):-1}
            Q={(0,0):1};seen=[]
            for W in twists(P):
                if W not in seen:Q=mul(Q,W);seen.append(W)
            assert len(seen)==r and Q=={(2*i,2*j):c for (i,j),c in C.items()}
            assert ev(C,x*x,y*y)==ev(C,1,1)==ev(P,x,y)==0
            assert deg(P)*r==2*deg(C)
            assert sum(ev(P,u,v)==0 for u,v in signs)*r==4
            H=log(y*y-1);G=log(gcd(x*x-1,y*y-1))
            E=10*(deg(C)*(h(C)+deg(C)+log(2*deg(C))+1)/H).root()
            assert -E<G/H-1/deg(C)<E
            for u,v in signs:
                a=log(gcd(x-u,y-v))
                B=log(y-v)
                e=10*(deg(P)*(h(P)+deg(P)+log(2*deg(P))+1)/B).root()
                assert -e<a/B-int(ev(P,u,v)==0)/deg(P)<e
                assert a/B<r/2*(G/H+E)+e
                cnt[r]+=1
                if E<1/2 and e<1/2:cnt['small error']+=1
    print(cnt)

if __name__=='__main__':
    test_primes()
    actual()
    twists_test()
