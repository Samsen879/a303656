"""Here: called by python3 -I -B -S code/markscheck.py test .work/marks_24_1_401_test.txt"""
from itertools import product
from functools import lru_cache
from math import gcd,prod
from fractions import Fraction as F
from pathlib import Path
from pairedsift import mask
def check(tables,meta,yref,start,independent=False,cap=1000,pair=False,priority=False,extra=0):
    assert not independent or cap==1000
    root=Path(__file__).resolve().parent/'receipts'
    small=(3,5,7,11,13);R=prod(small);S=2**48;Y=2**128;limit=2**52
    if pair:limit=2**22
    possible={}
    weights={}
    for line in (root/('curve.csv' if start==101 else 'blocked.csv')).read_text().splitlines()[2:]:
        h,g,*t=map(int,line.split(','))
        if h!=start:continue
        # Simultaneously impose the sign and the mod 15 test by trying all units.
        w=F(1)
        for p in small:
            w*=F(4*(p-1),3*p) if g%p==0 else F(3*p-4,3*p)
        weights[g]=(w.numerator*Y,w.denominator)
        for c in range(1,4):
            possible[c,g]=min(cap,t[3*(c-1)]) if any(mask(g*a,c,15) for a in range(15) if gcd(15,a)==1) else None
    assert len(weights)==32
    if extra:
        vals=dict(map(int,r.split()) for r in (root/f'aux{extra}.txt').read_text().splitlines()[2:])
        for (c,g),b in list(possible.items()):
            if b is not None:possible[c,g]=vals[g] if c==2 else 0
    @lru_cache(300000)
    def price(m,a,b):
        i,x=a;j,y=b
        def at(m):
            ix=m*625+i*25+j;jx=m*625+j*25+i
            A,B,C,D=tables[0][ix],tables[1][ix],tables[1][jx],tables[2][ix]
            h=min(x,y) if priority or A+D<B+C else max(0,x+y-cap)
            return A*cap+(B-A)*y+(C-A)*x+(A+D-B-C)*h
        return at(m),at(m+1)
    @lru_cache(maxsize=512)
    def leaves(n,k):
        if k==0:return ((1,1),)
        p=small[k-1]
        t=1
        while n%p==0:t*=p;n//=p
        out=list(leaves(n,k-1))
        sz=len(out)
        while t>1:
            out.extend((out[i][0]*t,out[i][1]*p) for i in range(sz))
            t//=p
        return tuple(sorted(out))
    # All products by appending prime powers to a flat list.
    T=[(1,1)]
    for p in small:
        more=[]
        for n,r in T:
            d=n*p
            while d<=limit:
                more.append((d,r*p));d*=p
        T+=more
    assert len(T)==len({n for n,g in T})==meta[0]
    totals=[0]*4;cnt=peak=cover=0
    uniform=[0]*4;changes=0
    def greedy(choices,m):
        from heapq import heappush,heappop
        t=len(choices);lo=max(0,m-3);hi=m+4
        src=[[price(level,x,y)[0] for level in range(lo,hi+1)] for x,y in zip(choices,reversed(choices))]
        queue=[]
        def put(i,rank):
            w=src[i];h=rank-lo
            heappush(queue,(-max(0,w[h]-w[h-1])*(1<<rank),i,rank))
        for i in range(t):put(i,hi)
        rem=(1<<hi)-t;amount=sum(x[-1] for x in src);visits=0
        while rem and queue:
            key,i,rank=heappop(queue)
            if key==0:break
            use=min(rem,1<<(hi-rank))
            amount-=(-key)*use//(1<<hi)
            rem-=use;visits+=1
            if rank-1>lo:put(i,rank-1)
        return amount,visits
    for n,g in T:
        # Do not retain the full list of divisors across all products.
        e=n
        while e%13==0:e//=13
        # Reuse the smaller cached lists when building this single product.
        base=leaves(e,4);div=list(base);d=n//e
        while d>1:
            div.extend((t*d,r*13) for t,r in base);d//=13
        div.sort()
        ks=[(min(24,(t-1).bit_length()),r) for t,r in div]
        cnt+=len(ks);peak=max(peak,len(ks))
        u,v=weights[g];v*=n
        cover+=u*len(ks)//v
        for c in (1,2,3):
            choices=[(i,k) for i,r in ks if (k:=possible[c,r]) is not None]
            t=len(choices)
            if t==0:continue
            m=t.bit_length()-1
            if independent:
                # Initial double average, grouped only after summing each
                # independent mark's two barycentric weights.
                atom={}
                for coord,beta in choices:
                    r=atom.setdefault(coord,[0,0])
                    r[0]+=1000-beta;r[1]+=beta
                def subtotal(k):
                    x=0
                    for i,(lo,hi) in atom.items():
                        for j,(le,he) in atom.items():
                            s=k*625+i*25+j
                            z=k*625+j*25+i
                            x+=lo*(le*tables[0][s]+he*tables[1][s])
                            x+=hi*(le*tables[1][z]+he*tables[2][s])
                    return x
                x=((1<<(m+1))-t)*subtotal(m)
                if t!=1<<m:x+=2*(t-(1<<m))*subtotal(m+1)
                totals[c]-=(-u*x)//(t*t*10**6*S*v)
                continue
            lhs=rhs=0
            for a,b in zip(choices,reversed(choices)):
                l,h=price(m,a,b);lhs+=l;rhs+=h
            x=((1<<(m+1))-t)*lhs+2*(t-(1<<m))*rhs
            if pair:
                cost,jumps=greedy(choices,m)
                changes+=jumps;uniform[c]-=(-u*x)//(t*cap*S*v)
                x=min(x,cost*t)
            totals[c]-=(-u*x)//(t*cap*S*v)
    if pair:
        assert all(uniform[c]==yref[c][2] for c in (1,2,3))
        print('weighted selections',changes)
    assert (cnt,peak,cover)==meta[1:4]
    assert all(totals[c]==yref[c][0] for c in (1,2,3))
    print('initial products visits maximum target prices',len(T),cnt,peak,3,'PASS')
