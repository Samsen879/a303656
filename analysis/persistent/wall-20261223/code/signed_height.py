#!/usr/bin/env python3
"""Replay from wall-20261223: python3 -I -B -S code/signed_height.py"""
from collections import Counter, defaultdict
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, product
from math import gcd, lcm, prod
from pathlib import Path
import sys

sys.path.insert(0,str(Path(__file__).resolve().parent))
from cover import fk
from shared import divs


@lru_cache(None)
def phi(n):
    out=n
    for q in fk.factorize(n):
        out=out//q*(q-1)
    return out


@lru_cache(None)
def cyclo(a,b,n):
    q,r=divmod(abs(a**n-b**n),prod(cyclo(a,b,d) for d in divs(n) if d<n))
    assert not r and q>=1
    return q


def parts(i,j):
    return 3**max(i,0)*5**max(j,0),3**max(-i,0)*5**max(-j,0)


def primitive(B):
    return [(i,j) for i,j in product(range(-B,B+1),repeat=2) if gcd(i,j)==1]


def signed():
    co=Counter()
    examples=[]
    primes=fk.inert_primes(7,1009)
    for i,j in primitive(7):
        a,b=parts(i,j)
        raw=Counter()
        for p in primes:
            r=fk.order(a*pow(b,-1,p)%p,p)
            if r<=30:
                raw[r]=raw.get(r,1)*p
                co["primitive matches"]+=1
            assert r//gcd(2,r)==fk.order(a*a*pow(b,-2,p)%p,p)
        for e in range(1,16,2):
            T=max(abs(i),abs(j))*phi(e)
            ab=1
            for r in (e,2*e):
                val=cyclo(a,b,r)
                assert val%raw.get(r,1)==0 and val<=30**T
                if r>1:
                    assert val*2**phi(r)>=max(a,b)**phi(r)
                ab*=val
                co["heights"]+=1
                for u in (2,3,4,5):
                    factors=[t for t in divs(u*r) if t//gcd(t,u)==r]
                    assert cyclo(a**u,b**u,r)==prod(cyclo(a,b,t) for t in factors)
                    co["lifts"]+=1
            assert ab==cyclo(a*a,b*b,e)
            if e in raw and 2*e in raw:
                examples.append(((i,j),e,raw[e],raw[2*e],cyclo(a,b,e),cyclo(a,b,2*e)))
    print("signed",len(primes),dict(co),"both",len(examples),"example",min(examples))
    cyclo.cache_clear()


def prefix(P,B):
    """Log base 2 proxy for the weighted incidence and Gram bounds."""
    labels=list(fk.inert_primes(7,P))
    D={p:lcm(*fk.periods(p)) for p in labels}
    weight={p:p.bit_length() for p in labels}
    hD=Counter()
    for p in labels:
        hD[D[p]]+=weight[p]
    ld=defaultdict(F)
    for d,h in hD.items():
        for m in divs(d):
            ld[m]+=F(h,d)
    xi=sum((phi(m)*t*t for m,t in ld.items()),F(0))
    gram=sum((F(h*h2,lcm(d,d2)) for d,h in hD.items() for d2,h2 in hD.items()),F(0))
    assert xi==gram
    gram_bound=sum((F(len(divs(d))*h*h,d) for d,h in hD.items()),F(0))*(1+P.bit_length())
    assert gram<=gram_bound
    co=Counter()
    W=primitive(B)
    for e in range(1,20,2):
        hits=defaultdict(list)
        candidates=[p for p in labels if D[p]%e==0]
        tweight=Counter()
        for p in candidates:
            for w in W:
                a,b=parts(*w)
                x=pow(a*pow(b,-1,p),2,p)
                if pow(x,e,p)==1 and fk.order(x,p)==e:
                    hits[p].append(w)
                    tweight[w]+=weight[p]
        for p in candidates:
            d=D[p]//e
            assert len(hits[p])*d<=4*d+8*B**2
            for (i,j),(u,v) in combinations(hits[p],2):
                assert (i*v-u*j)%d==0
                co["determinants"]+=1
        for i,p in enumerate(candidates):
            for z in candidates[:i+1]:
                d=lcm(D[p],D[z])//e
                assert len(set(hits[p])&set(hits[z]))*d<=4*d+8*B**2
                co["pairs"]+=1
        total=sum(weight[p] for p in candidates)
        assert sum(tweight.values())<=4*total+8*B**2*e*sum(F(h,d) for d,h in hD.items())
        assert sum(t*t for t in tweight.values())<=4*total**2+8*B**2*e*xi
        for w in tweight:
            T=max(map(abs,w))*phi(e)
            if 8*tweight[w]>=T:
                co["over one eighth"]+=1
    print("prefix",P,"p",len(labels),"directions",len(W),"Gram floors",
          int(gram),int(gram_bound),dict(co))


def exponents():
    assert 5*F(1,9)+F(1,3)==2-10*F(1,9)==F(8,9)
    assert F(4,7)*F(3,2)==2-2*F(4,7)==F(6,7)<F(8,9)
    assert 2**22*41**2 < 2**40//4
    assert F(1,4)<F(2,5)<F(1,2)
    a=F(1,10000)
    assert F(".525")*a-(1-a)*a < -F(".00004")
    assert F(".524")<F(".525") and 1-4*a/10 > 1-a
    assert F(3,4)<1-a/10
    print("powers PASS")


if __name__=="__main__":
    exponents()
    signed()
    for P in (64,512,4096):
        prefix(P,12)
    print("PASS")
