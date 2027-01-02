#!/usr/bin/env python3
"""Here: python3 -I -B -S code/windows.py test ; python3 -I -B -S code/windows.py check code/receipts/dyad.csv"""
import csv
import math
import random
import struct
import subprocess
import sys
from collections import Counter,defaultdict
from fractions import Fraction as F
from functools import lru_cache
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[3]/'wave4'/'tools'))
import fibrekit as fk
R=Path('../n-tail-20261213/code/receipts')
ceil=math.ceil
gcd=math.gcd
def band(q):
    return sum(q>v for v in (3,31,97,997,9973))

def read(path):
    raw=iter(csv.reader(Path(path).read_text().splitlines()))
    g,*head=next(raw)
    w,lo,hi,j0,split=map(int,head)
    assert g=='grid' and w==58 and lo<hi
    bands={};tab={};diag={}
    for kind,*row in raw:
        k,*u=map(int,row)
        if kind=='band':
            assert k not in bands
            bands[k]=tuple(u)
            continue
        assert kind in ('cell','diag') and k in bands
        *tag,n,l,h=u
        z=tab if kind=='cell' else diag
        key=(k,*tag)
        factor=F(4 if k<2 else 1,3 if k<2 else 1)/2**(2*w)
        assert len(key)==(4 if kind=='cell' else 2) and key not in z and n>0 and 0<l<=h
        if kind=='cell':
            assert 0<=tag[0]<=tag[1]<16 and tag[2] in range(4)
        z[key]=(n,l*factor,h*factor)
    assert set(bands)==set(range(6))
    for k,(num,terms) in bands.items():
        assert 0<=num<=terms and terms==sum(v[0] for key,v in tab.items() if key[0]==k)
    return (lo,hi,j0,split),bands,tab,diag

def total(t,cond=lambda k:True):
    a,b,c=0,F(),F()
    for k,(n,x,y) in t.items():
        if cond(k):
            a+=n;b+=x;c+=y
    return a,b,c

@lru_cache(None)
def periods(h,g,q):
    m,n=h,g
    while m%q==0:m//=q
    while n%q==0:n//=q
    return m,n,max(h//m,g//n),max(h,g),frozenset(fk.factorize(m*n))

def exact(x,y):
    p,q,h,g=x
    t,z,h1,g1=y
    assert q==z
    m,n,L,H,s=periods(h,g,q)
    m1,n1,L1,H1,s1=periods(h1,g1,q)
    fee=F(4,3) if q<=31 else F(1)
    for l in s|s1:fee*=F(4,3) if l<=31 else 2
    if p==t:
        return fee/(H*L)
    u=gcd(m,m1);v=gcd(n,n1)
    return fee*min(F(u*v,H*H1),F(1,H*max(h1//u,g1//v)),F(1,H1*max(h//u,g//v)))

def verify(rows,lo,hi,offset=0,split=0,thresholds=(1,3,16,100000)):
    rows=sorted(rows,key=lambda x:(x[1],x[0]))
    with open('.work/test.bin','wb') as f:
        for z in rows:f.write(struct.pack('<4I',*z))
    diag,tab=[defaultdict(lambda:[0,0,0]) for _ in range(2)]
    groups=defaultdict(list)
    D=2**180
    def inc(v,fee):
        v[0]+=1;v[1]+=int(fee*D);v[2]+=ceil(fee*D)
    for z in rows:
        p,q,h,g=z
        k=band(q);j=p.bit_length()-1-offset+int(split and p>4*10**9)
        groups[q].append(z)
        inc(diag[k,j],exact(z,z))
        for y in groups[q]:
            t,_,u,v=y
            i=t.bit_length()-1-offset+int(split and t>4*10**9)
            c=0 if h==g and u==v else 1 if h==g or u==v else 2 if h*v==g*u else 3
            charge=exact(y,z)
            inc(tab[k,i,j,c],charge)
            if p!=t:inc(tab[k,i,j,c],charge)
    for cut in thresholds:
        with open('.work/small.csv','w') as f:
            subprocess.run(['.work/windows','.work/test.bin',str(lo),str(hi),str(offset),str(cut),str(split),'2'],check=True,stdout=f,stderr=subprocess.DEVNULL)
        header,bands,t,d=read('.work/small.csv')
        assert header==(lo,hi,offset,split)
        assert sum(g[0] for g in bands.values())==len(groups)
        for z,expect in ((t,tab),(d,diag)):
            assert z.keys()==expect.keys()
            for key,(n,l,r) in z.items():
                b,a,c=expect[key]
                assert b==n and l*D<=a<=c<=r*D,(key,expect[key],z[key])
    print('test',lo,hi,len(rows),sum(len(v)**2 for v in groups.values()),'ordered, cuts',thresholds,'PASS')

def test():
    for lo,hi in [(4,400),(100,6000),(15000,50000),(10**7,10**7+20000)]:
        if hi<100000:
            ps=fk.inert_primes(lo+1,hi)
        else:
            ps=[p for p in range(lo+3,hi,4) if fk.is_inert(p)]
        verify([(p,fk.top_prime(p),*fk.periods(p)) for p in ps],lo,hi,lo.bit_length()-1)
    # Formal price tests with repeated periods, unequal top exponents and a large low part.
    rng=random.Random(52523)
    labels={}
    for q in (3,5,7,37,101,1009,10007):
        primes=[l for l in (3,5,7,11,13,17,19,31,37,41,43,47,97) if l<q]
        for _ in range(85):
            h,g=rng.choice(((q,1),(1,q),(q,q),(q*q,q),(q,q*q)))
            for _ in range(8):
                if not primes: break
                l=rng.choice(primes)
                a,b=rng.choice(((l,l),(l,1),(1,l)))
                if math.lcm(h*a,g*b)<1980000000:h*=a;g*=b
            D=math.lcm(h,g);u=2000000000//D
            m=rng.randrange((u+1)//2)*2+1
            p=2*D*m+1
            if p>65536:labels[p]=(p,q,h,g)
    verify(list(labels.values()),65536,4000000000,16)

def refs():
    raw=iter(csv.reader((R/'full4.csv').read_text().splitlines()))
    assert next(raw)==['grid','60','32','84','4000000000','16']
    a=defaultdict(lambda:[0,0,0])
    stats={}
    for kind,*row in raw:
        i,*v=map(int,row)
        if kind=='band':
            stats[i]=v[:4];continue
        assert kind=='part'
        cat,flag,n,lo,hi,*_=v
        u=a[i,cat];u[0]+=n
        factor=F(4 if i<2 else 1,3 if i<2 else 1)/2**84
        u[1]+=lo*factor;u[2]+=hi*factor
    return stats,a

def extras(path):
    # Outside the p cut, the two fixed labels have disjoint top. Check both directions.
    G=10**30
    raw=Path(path)
    assert raw.stat().st_size==94650316*16
    n=c=0
    with raw.open('rb') as f:
        for p in (5415470351,8705089891):
            assert fk.is_inert(p)
            q=fk.top_prime(p)
            z=p,q,*fk.periods(p)
            assert math.lcm(*z[2:])<=300001 and q==(701 if p==5415470351 else 109)
            lo=0;hi=94650316
            while lo<hi:
                mid=(lo+hi)//2
                f.seek(16*mid)
                if struct.unpack('<4I',f.read(16))[1]<q:lo=mid+1
                else:hi=mid
            f.seek(lo*16)
            c+=ceil(exact(z,z)*G);n+=1
            count=0
            for _ in range(lo,94650316):
                row=struct.unpack('<4I',f.read(16))
                if row[1]!=q:break
                assert 10**7<row[0]<=4*10**9
                c+=2*ceil(exact(z,row)*G);n+=2;count+=1
            print('extra',*z,'matches',count)
    assert (n,c)==(102372,112728800739406906048013)
    return n,F(c-n,G),F(c,G)

def check(path):
    header,bands,t,d=read(path)
    assert header==(10000000,4000000000,23,0)
    st,z=refs()
    for k,(n,ng,peak,np) in st.items():
        assert bands[k]==(ng,np)
        assert sum(v[0] for (i,j),v in d.items() if i==k)==n
        for c in range(4):
            m,l,h=total(t,lambda key:key[0]==k and key[3]==c)
            b,a,r=z[k,c]
            assert m==b and l<=r and a<=h,(k,c,m,l,h,z[k,c])
    old=list(csv.reader((R/'audit4.csv').read_text().splitlines()))
    for row in old[1:-1]:
        j,n=map(int,row[:2]);assert sum(v[0] for (k,i),v in d.items() if i==j-23)==n
    assert total(t)[0]==400820586648 and total(d)[0]==94650316
    print('all six bands and four pair types against P208 PASS')
    print('unit 1e-18, lower and upper, two directions')
    print('j labels ordered lower upper within_lo within_hi cross_lo cross_hi diag_lo diag_hi')
    def ends(v):return int(v[1]*10**18),ceil(v[2]*10**18)
    for j in range(9):
        u=total(t,lambda key:key[2]==j)
        a=total(t,lambda key:key[1]==key[2]==j)
        b=total(t,lambda key:key[1]<key[2]==j)
        c=total(d,lambda key:key[1]==j)
        assert all(v+w==r for v,w,r in zip(a,b,u))
        print(j+23,c[0],u[0],*ends(u),*ends(a),*ends(b),*ends(c))
    for k in range(6):print('band',k,*ends(total(t,lambda key:key[0]==k)))
    print('all',*ends(total(t)),'diag',*ends(total(d)))
    extra=extras('.work/full4.bin')
    joined=tuple(a+b for a,b in zip(total(t),extra))
    print('augmented',joined[0],*ends(joined))
    assert ends(joined)==(5181480010946251,5181480011638148)
    print('j and six increments each x 1e9, nearest')
    for j in range(9):
        print(j+23,*[round(10**9*total(t,lambda key:key[2]==j and key[0]==k)[1]) for k in range(6)])

if __name__=='__main__':
    assert __debug__
    if sys.argv[1]=='test':test()
    elif sys.argv[1]=='check':check(sys.argv[2])
    else:raise ValueError('test/check')
