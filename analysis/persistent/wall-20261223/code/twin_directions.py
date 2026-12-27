#!/usr/bin/env python3
"""Replay here: python3 -I -B -S code/twin_directions.py"""
from collections import Counter
from csv import DictReader
from fractions import Fraction as F
from math import gcd
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from background import vectors
from twin_panel import Q, M, cells


def sample():
    raw = (Path(__file__).with_name("receipts")/"twin_panel.csv")
    with raw.open() as f:
        panel = list(DictReader(f))
    assert len(panel)==M
    for B in [1,2,3,5,8]:
        tests = list(vectors(B))
        fixed = {(-j*pow(i,-1,Q))%Q for i,j in tests if i%Q} - {0}
        fallback = min(set(range(1,Q))-fixed)
        lines = fixed|{fallback}
        used = set()
        free = iter((a,b) for a in range(Q) for b in range(Q)
                    if all((a*t-b)%Q for t in lines))
        hits, exact, checks = set(),set(),0
        for row in panel:
            p,w,t,z = [int(row[s]) for s in ("p","w","negative_slope","z_negative_01")]
            new = t if t in fixed else fallback
            for i,j in tests:
                e = Q//gcd(Q,i*t+j)
                assert e == Q//gcd(Q,i*new+j)
                checks += 1
            hits |= cells(p,w,new,(0,1),z)
            if new not in used:
                used.add(new)
                y = 0
            else:
                a,b = next(free)
                y = (pow(w,new*a,p)-pow(w,b,p))%p
                assert y
            exact |= cells(p,w,new,(0,1),y)
        assert used==lines
        cap = 1+len(lines)*(Q-1)+(M-len(lines))
        assert len(hits)<=len(exact)==cap
        assert cap>=2*M or B==1
        print("B,slopes,equal orders,same targets,maximal 01",B,len(lines),checks,len(hits),cap,flush=True)


def local(q):
    keep = {0,1,q-1}
    alternatives = [z for z in range(1,q) if z not in keep]
    K,L = 4,1
    altered = checked = max_classes = 0
    table = []
    for k in range(K,2*K):
        d = q**k
        seen = [bytearray(d),bytearray(d)]
        j = 0
        for z in range(d):
            k0 = K + 2*((z//q**L%q)%(K//2))
            if k != k0+(z//q**(k0-1)%q)%2:
                continue
            zz = z
            if z%q not in keep:
                u,v = divmod(j,d//q)
                zz = alternatives[u]+v*q
                max_classes = max(max_classes,u+1)
                j += 1
            altered += zz != z
            for chart in range(1+int(z%q==0)):
                assert not seen[chart][zz]
                seen[chart][zz]=1
                table.append((k,chart,zz))
                x,y = (1,z) if not chart else (z,1)
                X,Y = (1,zz) if not chart else (zz,1)
                assert x==X
                for a,b in vectors(1):
                    assert gcd(a*y+b*x,d)==gcd(a*Y+b*X,d)
                    checked += 1
    ratios = []
    for t in range(1,2*K+1):
        counts=Counter((k-t,j,z%q**(k-t)) if k>t else (0,0,0)
                       for k,j,z in table)
        sums=Counter()
        for (b,_,_),n in counts.items():
            sums[b] += n*n
        R = sum(F(v,(q-1)*q**(k-1) if k else 1) for k,v in sums.items())/q**(2*t)
        assert R <= F(4,K)**2+F(q+1,q-1)
        ratios.append(R)
    print("q,records,changed,max new classes,orders,max R",q,len(table),altered,
          max_classes,checked,max(ratios),flush=True)


def bounds():
    r,K,L,b=2**128,2**64,2**32,128
    assert 4*(F(9,2**192)+F(4,K)+F(1,r*r))<F(1,2**59)
    assert 65*2*b<r//4 and 94*2*b<r
    assert 104*r+5+16*b+4<2*b*r
    assert (L-2)*b>16*b+50
    assert 2**10*r**16<2**(17*b) and 17*b<r
    assert F(19,25)**3 < F(1,2)
    assert (1024-2)//3-2-32>90+4
    assert F(4,K)**2+F(r*r+1,r*r-1)<2
    assert 128*r+2+(4-2*b)*L*r//2<-4*b
    assert F(8,1)**4/24+2<r
    assert 16*K<r
    assert 6*r**15 > 256*r and 128+16*b<r//2048
    assert 10*3*r<2**(b+6)
    assert 6*r**15//4>4*r
    assert F(976,1000)+F(1,10**4)+F(1,10**6)<F(977,1000)
    print("large parameter bounds PASS")


if __name__=="__main__":
    bounds()
    sample()
    for q in [5,7]:
        local(q)
    print("PASS")
