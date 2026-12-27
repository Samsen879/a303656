#!/usr/bin/env python3
"""Replay: python3 -I -B -S code/mask.py"""
from collections import Counter
from fractions import Fraction as F
from math import isqrt,gcd,lcm
from itertools import product
from pathlib import Path
from resource import RLIMIT_AS,setrlimit
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import Cell,fk,fee,divisors,inflation,multiplier

def log_d(p,a,b,D):
    h=isqrt(D)+1
    c={pow(a,j,p):j for j in range(h)}
    f=pow(a,-h,p)
    t=b
    for i in range(h):
        if t in c:
            x=(h*i+c[t])%D
            assert pow(a,x,p)==b
            return x
        t=t*f%p
    raise AssertionError((p,a,b,D))

def check_ap():
    odds=set()
    adds=Counter()
    digest=0
    count=pw=ac=co=changed=0
    for r,q,k in [(3,5,5),(3,5,7),(5,3,4),(5,3,5)]:
        D=q*r**k
        N=1+isqrt(D-1)
        W=q
        while W*r*2*N<=D:W*=r
        short=0
        while (short+1)**10<=D:short+=1
        assert W%15==0 and W*2*N<=D
        bad={s for s in range(D) if any((i or j) and not (i+j*s)%D
             for i,j in product(range(-short,short+1),repeat=2))}
        assert len(bad)<N
        S=set()
        data=[]
        for m in range(10021,10**7,30):
            assert m%30==1
            if m in odds or not fk.is_prime(m):continue
            p=2*D*m+1
            if p<=10**7 or not fk.is_inert(p):continue
            if pow(3,(p-1)//r,p)==1 or pow(5,(p-1)//r,p)==1 or pow(3,(p-1)//q,p)==1:continue
            h,g=fk.periods(p)
            if h!=D*m or g not in (D*m,D*m//q):continue
            assert all(m%d for d in range(2,isqrt(m)+1))
            for i,d in [(9,h),(25,g)]:
                assert pow(i,d,p)==1
                assert all(gcd(pow(i,d//u,p)-1,p)==1 for u in (q,r,m) if d%u==0)
            # The first order h > sqrt(p) certifies primality.
            assert h*h>p
            odds.add(m)
            x,y=pow(9,m,p),pow(25,m,p)
            t=log_d(p,x,y,D)
            s=next(i for i in range(t%W,2*N*W,W) if i not in bad and i not in S and i!=t)
            S.add(s)
            assert gcd(s,D)==gcd(t,D)==D//gcd(g,D)
            assert pow(x,s,p)!=y
            for d in divisors(W):
                assert pow(x,s*(D//d),p)==pow(y,D//d,p)
                assert pow(9,(lcm(h,g)//d)*s,p)==pow(25,lcm(h,g)//d,p)
                pw+=1
            I=(p-1)//h;J=(p-1)//g
            full=set(product(divisors(I*m),divisors(J*m)))
            orig=set(product(divisors(I),divisors(J)))
            assert orig<=full
            for a,b in full-orig:
                assert a%m==0 or b%m==0
                adds[a,b]+=1
            changed+=len(full-orig)
            data.append((Cell(h,g),D,gcd(g,D)))
            ac+=gcd(g,D)==D//q
            digest=(digest*1000003+p+t+s)%1000000007
            if len(data)==N:break
        assert len(data)==N
        count+=N
        act=sum(fee(a,x) for a,_,_ in data for x,_,_ in data)
        assert act==sum(fee(a,a) for a,_,_ in data)
        val=0
        for _,h,g in data:
            for _,x,y in data:
                L=max(h//(r**k),g//(r**k))
                assert L==q and x==h==D
                u=v=r**k
                elem=min(F(u*v,D*D),F(1,D*max(x//u,y//v)),F(1,D*max(h//u,g//v)))
                assert elem==F(1,D*q)
                if q==5:
                    assert fee(Cell(h,g),Cell(x,y))==multiplier(q)*inflation(r)*elem
                val+=elem
        assert val==F(N*N,D*q)
        for e in divisors(D):
            d=D//e
            c=Counter(s%d for s in S)
            assert max(c.values())<=1+F(2*N*W,d)
            for u in range(-12,13):
                for v in range(-12,13):
                    if gcd(u,v)!=1:continue
                    w=max(max(0,u)+max(0,v),max(0,-u)+max(0,-v))
                    a=sum(gcd(D,u+v*s)==d for s in S)
                    if a:
                        assert a<=1+F(2*N*W,d) and e*w>short
                        co+=1
        print("r q k D W N exclusions terms",r,q,k,D,W,N,len(bad),N*N)
    assert max(adds.values())==1
    print("real labels, g'=D/q, angle tests, index changes, binomial tests, mod hash",count,ac,pw,changed,co,digest)

def geometry():
    for k in (10000,10001,100000,100001):
        # Compare exponents only; never materialize an analytic starting point.
        assert k**800<=3**k
        for q,r in [(3,5),(5,3)]:
            D=q*r**k
            N=k*(isqrt(D-1)+1)
            W=q
            # Use binary search for the modulus rather than one power at a time.
            a,b=0,k
            while a+1<b:
                v=(a+b)//2
                if (r**v*k**56)**2<=D:a=v
                else:b=v
            W*=r**a
            assert (W//q*k**56)**2<=D<(W//q*r*k**56)**2
            assert 2*N*W<D and (9**10)*D**3<(N-1)**10
            assert F(4*N*k**104,D)<F(1,k**6)
            assert 2*k**52*(F(2*W*N,D)+F(1,k**80))<=F(42,k**3)
    print("slope and price endpoints",8)

if __name__=="__main__":
    assert __debug__
    setrlimit(RLIMIT_AS,(128<<20,128<<20))
    geometry()
    check_ap()
