#!/usr/bin/env python3
"""Replay in wall-20261223: python3 -I -B -S code/one_gate.py"""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd, prod
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from cover import fk

R=7
SLOPES={0,1,R-1,R}
stats=Counter()


def hit(q,s,i,j):
    return (i*s+j)%q==0 if s<q else i%q==0


def order(record,i,j):
    return prod(q for q,s in record if not hit(q,s,i,j))


def levels(batches,f):
    # Records stand for their entire CRT lines.  Enumerate all local projective
    # directions, including the two coordinate axes, at every nonterminal test.
    ps=iter(p for p in fk.primes_upto(200000) if p>R)
    initial=[[ (R,s) ] for s in range(R+1)]
    good=[row for row in initial if row[0][1] not in SLOPES]
    exc=[row for row in initial if row[0][1] in SLOPES]
    charged=[]
    ordinary=[]
    price=F()
    rem=F(len(good),R)
    depth=0
    for batch in batches:
        new=[]
        for prefix in good:
            D=prod(q for q,s in prefix)
            options=[]
            for a in batch:
                q=next(ps)
                m=min(q-3,max(1,(a*q).__ceil__()))
                accept=set(range(2,m+2))
                assert len(accept)==m and accept.isdisjoint((0,1,q-1,q))
                charged.extend(prefix+[(q,s)] for s in sorted(accept))
                fee=F(m*m,D*q*q)
                price+=f(1+depth)*fee
                options.append((q,accept))
            counts=Counter()
            for vals in product(*(range(q+1) for q,accept in options)):
                found=sum(s in accept for s,(q,accept) in zip(vals,options))
                counts[found]+=1
                if found:
                    continue
                out=prefix+[(q,s) for s,(q,_) in zip(vals,options)]
                if any(s in (0,1,q-1,q) for s,(q,_) in zip(vals,options)):
                    exc.append(out)
                else:
                    new.append(out)
                stats["branch leaves"]+=1
            assert counts[0]==prod(q+1-len(accept) for q,accept in options)
            assert sum(counts.values())==prod(q+1 for q,accept in options)
            stats["directions"]+=sum(counts.values())
        original=sum((F(1,prod(q for q,_ in row)) for row in good),F())
        remain=sum((F(1,prod(q for q,_ in row)) for row in new),F())
        assert original==rem and remain<=original
        rem=remain
        good=new
        depth+=len(batch)
    for row in good:
        D=prod(q for q,_ in row)
        z=next(ps)
        price+=f(1+depth)*F((z+1)**2,D*z*z)
        # z+1 slopes; the exact order counts are expanded explicitly here.
        ordinary.extend(row+[(z,s)] for s in range(z+1))
    stats["ordinary"]+=len(ordinary)
    stats["charged"]+=len(charged)
    stats["exceptions"]+=len(exc)
    # All tiny inputs use direct projective paths, except these requests.
    # Count all rows even when many different witnesses would be valid.
    for i in range(8):
        for j in range(-7,8):
            if gcd(i,j)!=1:
                continue
            short=max(i,abs(j))<=1
            for group,allowance in ((exc,1),(ordinary,1),(charged,depth)):
                C=Counter(order(row,i,j) for row in group)
                assert all(m<=allowance*e for e,m in C.items())
                if short and group is not exc:
                    assert all(e%R==0 and e>R and m*R<=allowance*e
                               for e,m in C.items())
                stats["height"]+=1
                stats["buckets"]+=len(C)
            # The positive version merges at most two final units. No value
            # protected by a direction of sup norm 1 may be modified.
            for group,allowance in ((ordinary,1),(charged,depth)):
                C=Counter()
                for row in group:
                    q,s=row[-1]
                    t=2+(s-2)//2*2 if 2<=s<=q-2 else s
                    positive=order(row[:-1]+[(q,t)],i,j)
                    C[positive]+=1
                    if short:
                        assert positive==order(row,i,j)
                assert all(m<=2*allowance*e for e,m in C.items())
                stats["height"]+=1
                stats["buckets"]+=len(C)
    print("batches",list(map(len,batches)),"ordinary price",float(price),
          "ordinary",len(ordinary),"exceptions",len(exc),"filters",len(charged))


def geometries():
    # a constant fraction strategy for a subcritical geometric price.
    for A in map(F,("11/10","6/5","13/10","1333/1000","4/3","3/2")):
        a=2*(A-1)/A
        t=128
        v=A**(t+1)*(1-a)**t
        v+=sum(A**(j+1)*a*a*(1-a)**j for j in range(t))
        c=4*(A-1)/A
        assert v==c+(A-c)*(2-A)**t
        assert (v<1)==(A<F(4,3))
        print("a^s base",A,"depth",t,"cost",float(v))
    for m in (10,100,256):
        n=m*m
        x=F(1,4*m)
        # A slow-growing price: 1+floor(sqrt(s)), f_1=2.
        v=2*n*x*x+(1+m)*(1-x)**n
        print("n",n,"trial cost",float(v))
        if m>=100:
            assert v<F(1,4)


if __name__=="__main__":
    levels([[F(2,3),F(2,3)]],lambda s:2**s)
    levels([[F(2,3)],[F(3,4)]],lambda s:2**s)
    geometries()
    print(dict(stats),"PASS")
