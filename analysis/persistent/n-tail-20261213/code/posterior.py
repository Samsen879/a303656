#!/usr/bin/env python3
"""Here: python3 -I -B -S code/posterior.py"""
from collections import Counter,defaultdict
from fractions import Fraction as F
from itertools import product,combinations
from math import prod,gcd,lcm,comb
from pathlib import Path
from resource import setrlimit,RLIMIT_AS
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import fk

def collision():
    # Group the complete torus first by all but the selected coordinates.
    # The target average uses the whole multiset, including any zero.
    cases=ties=0
    for p in (43,463,547,211,2143):
        h,g=fk.periods(p);D=lcm(h,g)
        for a,b in ((7,11),(11,7),(7,13),(7,5),(7,17),(7,1),(1,7),(77,1)):
            if h%a or g%b:continue
            assert gcd(a,b)==1
            x=h//a;y=g//b;Q=a*b
            for c,d in ((0,0),(1,0)):
                seq=[pow(3,c+2*i,p) for i in range(h)]
                seq2=[pow(5,d+2*j,p) for j in range(g)]
                e=u=0
                for i,j in product(range(x),range(y)):
                    m=Counter((seq[k]+seq2[l])%p for k in range(i,h,x) for l in range(j,g,y))
                    assert sum(m.values())==Q
                    if c==0:assert not m[0]
                    e+=Q-len(m)
                    u+=sum(v*(v-1) for v in m.values())
                assert 2*e<=u and u*D<=x*y*Q*(Q-1)
                if min(a,b)==1:assert u==0
                if u:ties+=1
                cases+=1
    print('joint-digit collision windows, positive ties',cases,ties)

def decision(c):
    D=231;ps=(7,43,463,23,67)
    # r=3, marker depth reduced to 1 in this toy, q=7,11 are the optional slots.
    data=[]
    for p in ps:
        h,g=fk.periods(p)
        assert D%h==D%g==0
        supp=sum((1<<j) for j,(m,q) in enumerate(((h,7),(g,7),(h,11),(g,11))) if not m%q)
        if p in ps[:3]:assert h%3==g%3==0
        if p in ps[3:]:assert h==g==11 and supp==12
        val=lambda i,j:(pow(3,c[0]+2*i,p)+pow(5,c[1]+2*j,p))%p
        vals=Counter(val(i,j) for i in range(h) for j in range(g))
        z=min(vals,key=lambda v:(-vals[v],v))
        data.append((supp,{(i,j) for i in range(D) for j in range(D) if val(i,j)==z}))
    w=1
    obs=dict()
    # Early 11 pair gets the actual distortion once, before the marker.
    event11={ (i%11,j%11) for _,rows in data[3:] for i,j in rows}
    assert all(len(rows)==len({(i%11,j%11) for i,j in rows})*21**2 for _,rows in data[3:])
    alpha=F(len(event11),121);delta=F(1,9);beta=max(F(0),alpha-delta)/(1-delta)
    ratio=lambda i,j:beta/alpha if (i%11,j%11) in event11 else (1-beta)/(1-alpha)
    assert sum(ratio(i,j) for i,j in product(range(11),repeat=2))==121
    # Prefix averages can be evaluated only on actual hits, using disjoint slots.
    for bits in range(1,16):
        for idx,(s,hits) in enumerate(data[:3]):
            for choose in range(4):
                ids=tuple(i for i in range(2) if choose>>i&1)
                if not all(bits&s&(3<<(2*i)) for i in ids):continue
                sel=tuple(next(j for j in (2*i,2*i+1) if bits&s&(1<<j)) for i in ids)
                def erase(i,j):
                    v=[i%7,j%7,i%11,j%11]
                    return tuple(z for l,z in enumerate(v) if l not in sel)+(i%3,j%3)
                co=Counter(erase(i,j) for i,j in hits)
                obs[bits,idx,choose]=sel,co
    points=[(i,j,i%3,j%3,i%7,j%7,i%11,j%11) for i in range(D) for j in range(D)]
    H=[sum((F(1,q) for l,q in enumerate((7,11)) if b&(3<<(2*l))),F(0)) for b in range(16)]
    checks=merges=0;late=set()
    for mode in range(8):
        mean=gap=avoid=F(0)
        maps=defaultdict(Counter)
        coeffs={}
        for i,j,u,v,a,b,e,f in points:
            # Choose prior slots using the first marker only, then co-read
            # one extra slot at the second marker based on an observed digit.
            mask=(5*mode+7*u+3)%16
            vals=(a,b,e,f)
            key=u+mode+sum(vals[l] for l in range(4) if not mask>>l&1)
            bits=mask if key%3 else mask&~(1<<(key%4))
            late.add(bits)
            merges+=bits!=mask
            prefix=u,tuple(vals[l] for l in range(4) if not mask>>l&1)
            done=any(not s&bits and (i,j) in rows for s,rows in data[:3])
            done_side=mask&12 and not bits&12 and (e,f) in event11
            maps[prefix][bool(done or done_side)]+=1
            r=F(1) if mask&12 else ratio(i,j)
            old=coeffs.setdefault(prefix,(r,bits,mask))
            assert old==(r,bits,mask)
            mean+=r
            if done:continue
            avoid+=r
            if not bits:continue
            # Joint averages and exact inclusion-exclusion, including
            # the case that 11 is the large (separate) prime.
            for split in (0,1):
                total=F(0)
                for idx,(s,hits) in enumerate(data[:3]):
                    hit=int((i,j) in hits)
                    ids=[l for l in range(2-split) if bits&s&(3<<(2*l))]
                    lhs=hit*(not ids)
                    z=0
                    for ix in range(1<<len(ids)):
                        ch=sum(1<<l for jx,l in enumerate(ids) if ix>>jx&1)
                        sel,co=obs[bits,idx,ch]
                        erase=tuple(d for l,d in enumerate(vals) if l not in sel)+(u,v)
                        Q=prod((7,11)[l//2] for l in sel)
                        sign=(-1)**len(sel)
                        z+=sign*hit
                        if not ch:continue
                        a0=co.get(erase,0)
                        if hit or a0:
                            rec=(mode,split,bits,idx,ch)
                            aggs[rec]+=sign*r*(hit-F(a0,Q))
                            checks+=1
                    assert lhs==z
                    total+=lhs
                if split:
                    big=sum(int((i,j) in hits) for s,hits in data[:3] if s&bits&12)
                    assert total<=big
                else:assert not total
        assert mean==D*D
        for key,cnt in maps.items():
            r,bits,mask=coeffs[key]
            a=F(cnt[True],sum(cnt.values()))
            d=F(1,3);b=max(F(0),a-d)/(1-d)
            gap+=sum(cnt.values())*r*(1-b)
            assert H[bits]<=F(1,7)+F(1,11)
        assert gap<=2*avoid
    assert not any(aggs.values())
    print('tree',c,'masks',len(late),'co-read points',merges,'nonzero average terms',checks)

def edges():
    for j in (1024,1036,2000,5000):
        # t=log(base 2) T called J in WINDOWS.  A=2^floor(2J/3) is an
        # integer concentration threshold.  Use bit lengths, not X or T^T.
        K=2*j+1;T=2**j;A=2**(2*j//3)
        assert A**2>2**20*j*T*2**(j//4)
        assert 2**(j//5)>10*(K+2)*(j+8)
        assert A*(2**(j//32)+j)<2**(7*j//8-3)
        assert 2**16*j*T*F(3,128)**K<1
        assert K*100<(8*T)**16
        assert 40*(j+8)<T and j>=64
    for v in range(40):
        for k in (1,3,5,9,11,17):
            assert 0<=int(v==0)-sum((-1)**l*comb(v,l) for l in range(k+1))<=comb(v,k)
    print('concentration edges OK')

if __name__=='__main__':
    assert __debug__
    setrlimit(RLIMIT_AS,(256<<20,256<<20))
    edges();collision()
    for c in product((0,1),repeat=2):
        aggs=Counter()
        decision(c)
