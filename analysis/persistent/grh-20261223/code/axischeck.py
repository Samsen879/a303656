"""Replay here: python3 -I -B -S code/axischeck.py"""
from fractions import Fraction as F
from math import gcd,prod,isqrt,ceil
from collections import Counter,defaultdict
from functools import lru_cache
from pathlib import Path
import csv,gzip,sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from pairmoment import fk,root,read
from marginal import rows,phi,J,I,fac
Q=2**96
JQ=2**28
IQ=3**10
def up(x,n):
    return -(-x//n)
def scalar(p,a,b):
    M=p//2;c=gcd(a,b)
    y3=max(c**3*M,min(min(a,b)**3*M,(a*b)**2))
    X=1<<(p.bit_length()-1)
    if y3**5<=(X**3)*(M**5):return None
    z=Q**3*y3//(M**4)
    lo=Q*c//M;hi=up(Q*min(a,b),M)+1
    while hi-lo>1:
        t=(hi+lo)//2
        if t**3<=z:lo=t
        else:hi=t
    hi=lo+(lo**3*M**4!=Q**3*y3)
    assert lo**3*M**4<=Q**3*y3<=hi**3*M**4
    return c,y3>c**3*M,lo,hi
def check(l,h):
    file=Path('.work')/f'axisflow_{l}_{h}'
    data=file.with_suffix('.csv').read_text().splitlines()
    old,cnt=read(l,h)
    assert data[0]=='counts,'+','.join(map(str,cnt))
    oldby={int(j):list(map(int,x)) for j,*x in csv.reader(data[1:])}
    assert len(data)==1+len(oldby) and old.keys()==oldby.keys()
    sel={}
    for p,q,h3,h5 in csv.reader((root/'sel.csv').open()):
        p,q,h3,h5=map(int,(p,q,h3,h5))
        if not (l<<31)<p<=(h<<31):continue
        M=p//2;a=M//h3;b=M//h5
        if scalar(p,a,b) is not None:sel[p]=(q,a,b)
    seen=set()
    samples=defaultdict(list)
    for k,row in enumerate(csv.reader(gzip.open(file.with_suffix('.gz'),'rt'))):
        p,q,a,b=map(int,row)
        assert max(l<<31,10**7)<p<=(h<<31) and p not in seen
        seen.add(p)
        assert fk.is_inert(p) and a>=1 and b>=1
        M=p//2
        assert M%a==M%b==0
        c,extra,low,high=scalar(p,a,b)
        D=M//c
        f=fk.factorize(D)
        assert q==max(f) and D==prod(t**e for t,e in f.items())
        for base,m in [(9,M//a),(25,M//b)]:
            assert pow(base,m,p)==1
            for t in f:
                if m%t==0:assert pow(base,m//t,p)!=1
        if k%137==0:assert fk.periods(p)==(M//a,M//b) and fk.top_prime(p)==q
        if q<=31:assert sel.pop(p)==(q,a,b)
        j=p.bit_length()-1
        samples[j].append((p,D//q**f[q],c,extra,low,high))
    assert not sel
    for j,(n,t,m,g,e,z) in oldby.items():
        assert n==old[j][0] and t**5<=2**j<(t+1)**5
        a=samples[j]
        assert n>=m>=z==len(a) and sum(x[2]>t for x in a)==g and sum(x[3] for x in a)==e
        print('labels',j,n,m,g,e,z,flush=True)
    return samples

@lru_cache(None)
def Jscaled(d):
    z=J(d)*JQ
    assert z.denominator==1
    return z.numerator

def dyadic(j,samples):
    T=Counter();raw=Counter();Sq=Counter()
    extra=0
    for p,r,c,isextra,lo,hi in samples:
        f=fac(r);w=IQ;d0=[1]
        if isextra:extra+=hi
        for t,e in sorted(f.items()):
            for d in d0:
                Sq[t,d]+=w*hi
            if t<=31:w=w*4//3
            else:w*=2
            assert w>0
            d0=[d*t**k for k in range(e+1) for d in d0]
        assert F(w,IQ)==I(r)
        for d in d0:
            T[d]+=hi
            raw[d]+=lo
    assert T[1]>=sum(z[-2] for z in samples)
    A2=sum(Jscaled(d)*v*v for (t,d),v in Sq.items())
    bound=up(isqrt(A2-1)+1,IQ*2**14)
    assert A2<=bound**2*(IQ**2*JQ)
    print('L1',j,len(T),len(Sq),up(T[1]*10**9,Q),up(extra*10**9,Q),up((T[1]+2*bound)*10**9,Q))
    allowed=[]
    cases=rows[:3]+[('5.5',g) for g in [8,21]]+rows[3:]
    for a,g,*r0 in cases:
        u,v=F(a).as_integer_ratio()
        cutoff=2**(j*v)
        allowed.append((u,cutoff,g))
    values=[[] for _ in cases]
    for d,h in T.items():
        t=max(fac(d),default=1)
        k=phi(d)
        for i,(u,cutoff,g) in enumerate(allowed):
            if t**g>2**j or d**u>cutoff:continue
            values[i].append((k*h,k*raw[d],d))
    for (a,g,*_),w in zip(cases,values):
        h,l,at=max(w)
        l=max(b for _,b,_ in w)
        assert h>=l>0
        assert (h-l)*j*j*10**12<Q
        bad=[d for x,y,d in w if x*j*j>Q]
        assert all(x*j*j<=Q or y*j*j>Q for x,y,d in w)
        print('row',j,a,g,len(w),len(bad),at,l*j*j*10**8//Q,up(h*j*j*10**8,Q))

if __name__=='__main__':
    s=check(0,32)
    if len(sys.argv)==1:s.update(check(32,256))
    for j,row in sorted(s.items()):dyadic(j,row)
