"""Here: python3 -I -B -S code/rarejoins.py code/receipts/rareclusters0_256.csv"""
from collections import Counter,defaultdict
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations
from math import ceil,gcd,lcm,prod,isqrt
from pathlib import Path
from dataclasses import dataclass
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from rays import fk,fac,ds,price,invI
from spread import psi
from energy import strip,multiplier as kappa
@dataclass(frozen=True)
class Row:
    p:int
    c:int
    d:int
    q:int
    r:int
    h:int
    g:int
    H:int
    a:F
    mask:int
small_primes=fk.primes_upto(100000)
@lru_cache(None)
def audited(n):
    table=fac(n)
    assert n<=10**10 and prod(t**a for t,a in table.items())==n
    for t,a in table.items():
        assert t>1 and a>0
        for l in small_primes:
            if l*l>t:break
            assert t%l
    return tuple(table)
def label(p,d,c):
    assert fk.is_inert(p)
    h,g=fk.periods(p)
    assert lcm(h,g)==d and (p-1)==2*d*c
    q=fk.top_prime(p)
    assert max(audited(d))==q
    for t,e in ((9,h),(25,g)):
        assert pow(t,e,p)==1 and all(pow(t,e//l,p)!=1 for l in audited(e))
    r=strip(d,q)
    audited(r)
    mask=sum((1<<i) for i,(u,v) in enumerate(fk.CLASSES)
             if pow(3**u*5**v,d,p)==p-1)
    assert not mask&1
    return Row(p,c,d,q,r,h,g,max(h,g),F(1,d*invI(r)),mask)
def read(path):
    out=[];summary={};used=set()
    for ln in Path(path).read_text().splitlines():
        tag,*v=ln.split(',')
        if tag=='cluster':
            b,*z=map(int,v);summary[b]=z;continue
        assert tag=='hit'
        d,c,q,a,b=map(int,v)
        p=2*d*c+1
        assert p not in used and 10**7<p<=2**39 and c>511
        e=label(p,d,c)
        assert e.q==q and p//(2*e.h)==a and p//(2*e.g)==b
        out.append(e);used.add(p)
    for b,fields in summary.items():
        if b<9:continue
        w=[e for e in out if e.c>2**b]
        ds=Counter(e.d for e in w)
        top=max(ds.values())
        assert fields==[len(w),len(ds),sum(n*(n-1)//2 for n in ds.values()),top,
                        min(d for d,n in ds.items() if n==top),sum(e.q<=97 for e in w),
                        sum(97<e.q<=10000 for e in w),sum(n for n in ds.values() if n>1)]
    return out
def extend(v):
    # Try all smaller C. A surviving candidate is checked by trial division.
    primes=fk.primes_upto(isqrt(1<<39))
    extra=[];attempt=powers=0
    for d in sorted({x.d for x in v}):
        for c in range(1,512,2):
            p=2*c*d+1
            if p<=10**7:continue
            assert p<2**39
            attempt+=1
            if pow(9,d,p)!=1 or pow(25,d,p)!=1:continue
            powers+=1
            if any(p%k==0 for k in primes if k*k<=p):continue
            if lcm(*fk.periods(p))==d:extra.append(label(p,d,c))
    assert len({e.p for e in extra})==len(extra)
    orders=Counter(e.d for e in v+extra)
    print('smaller C tests, powers, tags, distinct orders',attempt,powers,len(extra),len(orders))
    print('counts by total multiplicity',sorted(Counter(orders.values()).items()))
    peak=max(orders.values())
    print('max witnesses D,C,p',sorted((e.d,e.c,e.p) for e in v+extra if orders[e.d]==peak)[:12])
    return extra
@lru_cache(None)
def angle(t,m,l):
    x=pow(9,t.d//m,t.p);y=pow(25,t.d//m,t.p)
    flip=(t.d//t.h)%l==0
    if flip:x,y=y,x
    assert pow(x,m//l,t.p)!=1
    z=1
    for i in range(m):
        if z==y:return flip,i
        z=z*x%t.p
    assert False
def common(s,t,d):
    if s==t:return d
    z=1
    for l,a in fac(d).items():
        m=l**a
        x,u=angle(s,m,l);y,v=angle(t,m,l)
        if x==y:z*=gcd(u-v,m)
    return z
@lru_cache(None)
def avg(d):
    r=prod(1+(l*invI(l)-1)/(l+1)+(a-1)*F(l-1,l+1)*invI(l) for l,a in fac(d).items())
    # Establish the normalization even when d=1.
    assert r>=1
    return r
def original(s,t):
    q=s.q;d=gcd(s.r,t.r)
    if s==t:return kappa(q)/invI(s.r)/(s.H*(s.d//s.r))
    u=gcd(strip(s.h,q),strip(t.h,q));v=gcd(strip(s.g,q),strip(t.g,q))
    return kappa(q)/invI(lcm(s.r,t.r))*min(F(u*v,s.H*t.H),F(1,s.H*max(t.h//u,t.g//v)),
                                                      F(1,t.H*max(s.h//u,s.g//v)))
def prices(v,extra):
    S=10**36
    def up(x):return ceil(x*S)
    ct=Counter();z=defaultdict(Counter)
    def pair(s,t,kind):
        d=gcd(s.r,t.r);audited(d);m=common(s,t,d)
        assert s.q==t.q and d%m==0
        b=kappa(s.q)*s.a*t.a
        assert all(l in fac(s.r) or l in fac(t.r) for l in fac(lcm(s.r,t.r)))
        k=1 if s==t else 2
        c=kind
        ct[c,'pairs']+=1
        ct[c,'same-D']+=int(s.d==t.d)
        ct[c,'overlap']+=int(d>1)
        ct[c,'matched']+=int(m>1)
        ct[c,'dmax']=max(ct[c,'dmax'],d)
        ct[c,'mmax']=max(ct[c,'mmax'],m)
        ct[c,'Qmax']=max(ct[c,'Qmax'],s.q)
        z[c,0]['K']+=up(k*original(s,t))
        if s!=t:
            assert sum(price(e) for e in ds(m))==m*invI(m)
            assert sum(F(price(e),psi(e)) for e in ds(d))==avg(d)
        row=[up(k*b*x) for x in (1,d*invI(d)-1,avg(d)-1,m*invI(m)-1)]
        for i in range(4):
            if i and not (s.mask&t.mask&(1<<i)):continue
            w=z[c,i];w['count']+=1
            for f,u in zip(('M','full','avg','true'),row):w[f]+=u
    group=defaultdict(list);lows=defaultdict(list)
    for x in v:group[x.q].append(x)
    for x in extra:lows[x.d].append(x)
    for w in group.values():
        for x in w:
            pair(x,x,'self')
            for y in lows[x.d]:pair(x,y,'other')
        for x,y in combinations(w,2):pair(x,y,'cross')
    print('pair counts, same D, d>1, m>1, dmax, mmax, qmax before doubling')
    for c in ('self','cross','other'):
        print(c,*(ct[c,t] for t in ('pairs','same-D','overlap','matched','dmax','mmax','Qmax')))
    print('parity, unordered count, M full avg true K at 10^36 (off-diagonal doubled first)')
    for c in ('self','cross','other'):
        for i in range(4):
            u=z[c,i]
            print(c,('all','01','10','11')[i],*(u[t] for t in ('count','M','full','avg','true','K')))
    print('independent lift checks, labels',angle.cache_info().currsize,len(v))
if __name__=='__main__':
    v=read(sys.argv[1])
    print('verified high labels and extrema',len(v),min(e.d for e in v),max(e.c for e in v))
    extra=extend(v)
    prices(v,extra)
