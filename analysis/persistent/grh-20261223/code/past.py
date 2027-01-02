"""From here after the C++ part of past.sh: python3 -I -B -S code/past.py
Receipt only: python3 -I -B -S code/past.py table
"""
import sys,csv
from pathlib import Path
from itertools import groupby,zip_longest
from math import ceil,isqrt
from collections import Counter
from hashlib import sha256
sys.path.insert(0,str(Path(__file__).resolve().parent))
from windows import exact,periods,fk
from orient import label,table
from fractions import Fraction as F
U=1<<60
V=1<<148
cuts=(31,47,67,97,151,199,251,397,499,601,997,1999,4999,9973,20000,100000,1000000,5000000)
def src(name):
    with open('.work/'+name+'.csv') as f:
        for r in csv.reader(f):
            yield tuple(map(int,r))
def labels():
    # All labels used by past.cpp, independent of the price output.
    n=0;groups=Counter();wanted={}
    for p in fk.inert_primes(7,10**7):
        n+=1
        h,g=fk.periods(p)
        q=fk.top_prime(p)
        if q>31:
            wanted[p]=(q,h,g);groups[q]+=1
    assert n==332397
    old=(0,0)
    for p,q,h,g in src('pastlabels'):
        assert wanted.pop(p)==(q,h,g)
        assert old<(q,p);old=(q,p)
    assert not wanted and len(groups)==77638 and sum(groups.values())==330252
    print('fibrekit total labels groups',n,sum(groups.values()),len(groups),'PASS')
    return groups
def verify(out):
    groups=labels()
    test={37,997,4999,9973,100003,4999523}
    old=0
    with open('.work/past.csv') as f:
        rows=csv.reader(f)
        assert next(rows)==['q','labels','ordered','cap60','square60']
        tags=groupby(src('pastlabels'),lambda x:x[1])
        points=terms=cells=0
        for x,y,z in zip_longest(rows,src('pastorient'),tags):
            q,n,h,cap,sq=map(int,x)
            v=list(z[1])
            assert q>old and z[0]==q and n==groups.pop(q)==len(v) and n*n==h
            old=q
            assert 0<cap<=U and 0<sq<=cap
            assert min(y)>=0 and y[:3]==(q,n,1) and y[4:6]==(h,n) and len(y)==21
            assert cap==min(U,sum(1+(U-1)//periods(a,b,q)[2] for p,j,a,b in v))
            if q in test:
                test.remove(q)
                points+=n;terms+=n*n;cells+=y[3]
                b=sum(ceil(U*exact(s,t)) for s in v for t in v)
                assert sq==min(b,1+(cap*cap-1)//U)
                assert table({(q,p):list(label(p,65536)) for p,_,_,_ in v})==list(y[10:])
            g=y[10];r=y[11]
            assert r>=0
            for a in (12,15,18):
                assert r+y[a+2]<=y[a]<=y[a+1]
            price=[min(sq<<88,g,y[a]) for a in (11,12,15,18)]
            assert min(price)>0
            out.append((q,n,h,cap,sq,*price))
        assert not groups and not test
        print('sample labels ordered visits',points,terms,cells,'PASS')
def upper(x):
    return 1+isqrt((x*10**24-1)//V) if x else 0
def grouped(out):
    print('exclusive lower, inclusive upper, labels, ordered, cap60, sum9 x2^60, parity prices x2^148')
    rows=[]
    for l,h in zip(cuts,cuts[1:]):
        part=[v[1:] for v in out if l<v[0]<=h]
        assert part
        z=list(zip(*part))
        r=[sum(a) for a in z]
        r[2]=max(z[2])
        rows.append((l,h,*r))
        print(*rows[-1])
    return rows
def summary(rows):
    assert [(l,h) for l,h,*_ in rows]==list(zip(cuts,cuts[1:]))
    assert sum(x[2] for x in rows)==330252 and sum(x[3] for x in rows)==53016710
    print('exclusive lower, labels, raw and four norms x1e12 up')
    for i,row in enumerate(rows):
        z=[sum(a) for a in zip(*rows[i:])]
        print(row[0],z[2],upper(z[5]<<88),*(upper(a) for a in z[6:]))
if __name__=='__main__':
    if len(sys.argv)==2:
        assert sys.argv[1]=='table'
        s=Path('code/receipts/past.txt').read_text().splitlines()
        i=next(i for i,v in enumerate(s) if v.startswith('exclusive lower, inclusive upper'))
        summary([tuple(map(int,x.split())) for x in s[i+1:i+len(cuts)]])
    else:
        out=[]
        verify(out);summary(grouped(out))
