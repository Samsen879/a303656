#!/usr/bin/env python3
"""Here: python3 -I -B -S code/symbols.py"""
from pathlib import Path
from collections import Counter,defaultdict
from itertools import combinations
from math import prod,ceil
from csv import reader
from hashlib import sha256
from fractions import Fraction as F
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from native_check import read,charge
from energy import fk,fac,Cell
from native_height import cap,heights

def insert(rows,z):
    while z:
        j=z.bit_length()
        if j in rows:z^=rows[j]
        else:
            rows[j]=z
            return True
    return False

def symbol(a,p):
    w=pow(a,(p-1)//2,p)
    assert w in (1,p-1)
    return int(w!=1)

def ranks(ps,bs):
    allr={};sp={}
    mask=sum(1<<j for j,p in enumerate(ps) if p%4==1)
    for a in bs:
        z=sum(symbol(a,p)<<j for j,p in enumerate(ps))
        insert(allr,z);insert(sp,z&mask)
    return len(allr),len(sp)

def small():
    cnt=nrows=0
    for W in list(range(3,1250,2))+[3**3*5*7,5**2*7*11,11**2*17,5*13*17,3*5*11*17,3*7*11*19]:
        sq={i*i%W for i in range(W)}
        fourth={i*i%W for i in sq}
        p=list(fac(W))
        inv=sum(i*i%W==1 for i in range(W))
        roots4=sum(i**4%W==1 for i in range(W))
        c=sum(t%4==3 for t in p)
        assert inv*inv==(1<<c)*roots4
        prev=0
        for X in (2,3,7,11,17):
            bs=[a for a in fk.primes_upto(X) if W%a]
            y=[1]
            for a in bs:y.extend([z*a%W for z in y])
            u,v=ranks(p,bs)
            c2=sum(z in sq for z in y)
            c4=sum(z*z%W in fourth for z in y)
            assert c2*(1<<u)==c4*(1<<v)==len(y)
            assert prev<=u-v<=c
            prev=u-v
            cnt+=1;nrows+=len(y)
    print('solvability tests',cnt,nrows)

def sharp(W,D,Y,s):
    m=(Y-1)//(2*D)+1
    vi=m+(m%2);ui=m+(1-m%2)
    v=1+2*D*vi;u=1+2*D*ui
    Q=prod(v+4*D*j for j in range(s))
    assert Q<=W
    a=0;t=u
    while t*Q<=W:
        a+=1
        t*=u+4*D*a
    if a and Q*prod(u+4*D*j for j in range(a))*u**int(W%4!=(-1)**a%4)>W:a-=1
    # For a-1, required parity correction is at most one additional u.
    assert a==0 or Q*prod(u+4*D*j for j in range(a))*u**int(W%4!=(-1)**a%4)<=W
    return a

def simple():
    # Only needs the raw list of J_D(10^7); never split W into prime factors.
    roots={93729:42037291042879,282795:109093363216948,299967:125244447715542}
    labels=Counter();seen=set()
    for i in (200,300):
        with open(Path(__file__).resolve().parent/'receipts'/f'native{i}.csv') as f:
            rows=reader(f)
            assert next(rows)==['D','native_above_10000000']
            for a,b in rows:
                D,W=int(a),int(b)
                assert D%2 and D<=300001 and D not in seen and W>10**7 and W%2
                seen.add(D)
                c=int(W%4==3)
                if cap(W,D,10**7)!=c:
                    assert (roots.pop(D)**2+1)%W==0 and c==0
                elif c:
                    parts=[(h,g) for (h,g,s,t),(w,b) in heights(W,D,10**7).items() if w%4==3]
                    assert len(parts)==1
                    labels[Cell(*parts[0])]+=1
    assert not roots and len(seen)==852
    lines=''.join(f'{d},{h},{g},{c}\n' for d,h,g,c in sorted((x.D,x.h,x.g,c) for x,c in labels.items()))
    print('mod 4 plus three roots',len(labels),sum(labels.values()),sha256(lines.encode()).hexdigest(),
          'ceil E2,E3 x10^18',*[ceil(z*10**18) for z in charge(labels)])
    return labels

def native(labels):
    root=Path(__file__).resolve().parent/'receipts'
    vals={}
    for i in (200,300):
        vals.update(read(root/f'native{i}.csv',1000*i+1))
    data=defaultdict(dict)
    for p,(x,e) in vals.items():data[x.D][p]=e
    assert labels==Counter(x for p,(x,e) in vals.items() if p%4==3)
    hist=Counter();peak=[];top=0;obs=Counter()
    aux=fk.primes_upto(1000)
    for D,tab in data.items():
        W=prod(p**e for p,e in tab.items())
        ps=sorted(tab)
        actual=sum(p%4==3 for p in ps)
        # Here all primes above 10^7, so none of the auxiliary primes is lost.
        for k,b in enumerate(aux):
            r,s=ranks(ps,aux[:k+1])
            lower=r-s
            high=sharp(W,D,10**7,s)
            assert lower<=actual<=high<=cap(W,D,10**7)
            if b in {2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97}:
                obs[b,'lo']+=lower
                obs[b,'hi']+=high
            if r==len(ps):break
        assert r==len(ps) and s==len(ps)-actual
        hist[b]+=1
        if b>top:top=b;peak=[]
        if b==top:peak.append((D,W,ps))
        for q in aux[k+1:]:
            if q>97:break
            obs[q,'lo']+=actual
            obs[q,'hi']+=high
    print('primitive',len(vals),len(data),sorted(hist.items()),'last',peak)
    for q in aux:
        if q>min(top,97):break
        print(q,obs[q,'lo'],obs[q,'hi'])
    print('raw',sum(cap(prod(p**e for p,e in tab.items()),D,10**7) for D,tab in data.items()))
    return top

def arithmetic():
    # Examples with split factors, repeated valuations, and interdependent symbol columns.
    cases=0
    for D,Y in [(1,5),(3,5),(5,10),(15,100),(33,100),(35,100)]:
        pool=[p for p in fk.primes_upto(10000) if p>Y and (p-1)%(2*D)==0][:10]
        for ps in combinations(pool,3):
            n=sum(p%4==3 for p in ps)
            for e in (1,2,3):
                W=prod(ps)*ps[0]**(e-1)
                for s in range(4-n):
                    assert n<=sharp(W,D,Y,s)<=cap(W,D,Y)
                    cases+=1
    print('adjusted height',cases)

def constants():
    assert F(31,30)>1 and F(1,31)<F(1,30)-F(1,1800)
    assert F(2*15,8)*8**2+31*(4+8)==612
    assert 31*(F(4,3)+16+F(12,5))<640
    assert F(32,10)*F(11,10)+1+F(1,5)<6
    assert 640+2*612<2048 and 2**15>8*(2048+2)
    assert F(5)**2*2**30<=2**35
    print('analytic constants checked')

if __name__=='__main__':
    assert __debug__
    labels=simple()
    if len(sys.argv)==1:
        small();arithmetic();constants();print('least common generating bound',native(labels))
    else:assert sys.argv[1:]==['roots']
