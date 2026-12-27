#!/usr/bin/env python3
"""Replay: python3 -I -B code/pinned_check.py .work/pinned .work/pinned{1,2,3,4}.txt"""
from collections import Counter,defaultdict
from fractions import Fraction as F
from functools import cache
from hashlib import sha256
from math import ceil, gcd, lcm
from pathlib import Path
from subprocess import check_output
from tempfile import TemporaryDirectory
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import fk,strip
from pin_panel import panel
from head3 import DENS

GRID=10**18
Q=(5,7,11,13,17,19,23,29,31,37,41,43,0)
SCHEDULE=[
  (71,38,56,36,52,39,39,41,40,41,46,43,46),
  (72,36,53,39,54,42,40,40,38,38,47,40,46),
  (76,37,54,38,53,40,39,40,39,40,47,40,46),
  (76,37,54,38,54,38,39,40,38,39,47,40,46)]
ALL=(196831,5314411,459271,2558791)
ZERO=(21871,2971,36451,132679,240571,3346111)
CEILS=(828474928387,649049096939,678437483129,680782969375)
CREDIT=(8,37,31,30)


def axes(p):
    h,g=fk.periods(p)
    a,b=strip(h,3),strip(g,3)
    i,j=(fk.factorize(x).get(3,0) for x in (h,g))
    assert h==a*3**i and g==b*3**j
    return i,j,a,b


def extra():
    e=z=F(0)
    for p in ALL+ZERO:
        assert p%4==3 and fk.factorize(p)=={p:1}
        i,j,a,b=axes(p)
        print("projection",p,i,j,a,b)
        if p in ALL: e+=F(b,3**i)
        else:
            assert i>0 and 1<=j-i<=4
            z+=F(3,8*3**i)
    assert e==F(680,531441) and z==F(437,8748)
    e/=min(DENS.values())
    assert e+z<F(60,1000)
    print("extra up 1e12",ceil(e*10**12),ceil(z*10**12),ceil((e+z)*10**12))


def verify_small(exe,level,limit=1100):
    # Literal subgroup search. No collision formula for this comparison.
    sample=list(panel(limit))
    for p,h,g,q in sample:
        assert (h,g)==fk.periods(p) and q==fk.top_prime(p)
    with TemporaryDirectory(dir=Path.cwd()/'.work') as tmp:
        sub=Path(tmp)/'sub.csv'
        sub.write_text("p,h,g,q\n"+''.join(','.join(map(str,t))+'\n' for t in sample))
        lines=check_output([exe,str(sub),str(level),'dump'],text=True).splitlines()
    observed={}
    observed_bins={}
    observed_groups={}
    for row in lines:
        name,*vals=row.split()
        v=tuple(map(int,vals))
        if name=="row":
            observed[v[0]]=v[1:]
        if name=="bin":
            observed_bins[v[:4]]=v[4:]
        if name=="group":
            observed_groups[v[0]]=v[1:]
    slots=defaultdict(list)
    sizes=Counter()
    costs=Counter()
    totals=Counter()
    pure=Counter()
    direct=Counter()
    N=0
    @cache
    def allowed(p):
        i,j,a,b=axes(p)
        h,g=fk.periods(p)
        signs={1}
        for c1,c2 in fk.CLASSES:
            x=pow(3,h*c1,p)
            y=pow(5,g*c2,p)
            signs.add(x*y%p)
        assert signs<={1,p-1}
        w=max(0,j-level)
        T={max(i,w)} if i!=w else set(range(i+1))
        flags=sum(2**(u+16*(v==p-1)) for v in signs for u in T)
        # For each possible ratio, test its order directly.
        rat=[]
        for r in range(1,p):
            e=fk.order(r,p)
            f=strip(e,3)
            sign=1 if f%2 else p-1
            if sign not in signs:continue
            if lcm(a,b)%(f//gcd(2,f)):continue
            if e//f in {3**u for u in T}:rat.append(r)
        return flags,tuple(rat)
    @cache
    def cap(p,a,b):
        h,g=fk.periods(p)
        X=[pow(9,j*h//a,p) for j in range(a)]
        Y={pow(25,j*g//b,p) for j in range(b)}
        ratios=allowed(p)[1]
        assert ratios and len(X)==a and len(Y)==b
        # One anchored solution (r,1) for every allowed coset ratio.
        return max(sum((1+r-r*x)%p in Y for x in X) for r in ratios)
    def charge(q,pair,r,x):
        primes=set(fk.factorize(r))
        key=(q if q in Q else 0,pair,len(primes-set(Q)),sum(1<<Q.index(t) for t in primes if t in Q))
        sizes[key]+=1
        costs[key]+=ceil(GRID*x)
    for p,h,g,q in sample:
        if q==3:continue
        i,j,a,b=axes(p)
        assert p not in ALL+ZERO
        m,n=strip(a,q),strip(b,q)
        r=lcm(m,n)
        f=cap(p,a,b)
        flags,rat=allowed(p)
        assert observed[p]==(a,b,m,n,f,flags,int(p-1 in rat))
        N+=1
        idx=q if q in Q else 0
        totals[idx]+=1
        if q in Q and r==1:
            direct[idx]+=ceil(F(GRID*f,a*b))
            pure[idx]+=1
            continue
        s,t=a//m,b//n
        charge(q,0,r,F(f*min(f,cap(p,s,t)),a*b*s*t))
        for P,A,B,M,L,G in slots[q]:
            u,v=gcd(M,m),gcd(L,n)
            up=min(f*G,G*cap(p,a//u,b//v),f*cap(P,A//u,B//v))
            charge(q,1,lcm(r,M,L),F(u*v*up,a*b*A*B))
        slots[q].append((p,a,b,m,n,f))
    assert len(observed)==N
    assert observed_groups=={q:(pure[q],totals[q],direct[q]) for q in Q}
    assert observed_bins=={k:(sizes[k],costs[k]) for k in sizes}
    print('literal',level,len(sample),N,cap.cache_info().currsize,len(sizes),'ok')


def check(path,level):
    print("checking",level,sha256(path.read_bytes()).hexdigest())
    delta=dict(zip(Q,[F(x,100) for x in SCHEDULE[level-1]]))
    inv=[F(1)]
    for q in Q[:-1]:
        inv+=[x/(1-delta[q]) for x in inv]
    last=[(1-delta[0])**(-j) for j in range(7)]
    M=defaultdict(F)
    pure={}
    counts=Counter()
    nrows=nmix=0
    seen=set()
    contents=path.read_text().splitlines()
    assert contents[:2]==[f"info 332397 10 77647 {level}","pairs 26671430"]
    for row in contents[2:]:
        name,*vals=row.split()
        v=tuple(map(int,vals))
        if name=='group':
            q,n,t,c=v
            assert q in Q and q not in pure and 0<=n<=t and 0<=c<GRID
            pure[q]=F(c,GRID)
            nrows+=t
            nmix+=t-n
        else:
            assert name=='bin'
            q,pair,tail,mask,n,c=v
            assert q in pure and pair in (0,1) and 0<=tail<=3*(pair+1)
            assert 0<=mask<1<<Q.index(q) and (q==0 or tail==0)
            assert n>0 and 0<c<=n*GRID and v[:4] not in seen
            seen.add(v[:4])
            counts[pair]+=n
            M[q]+=F(c*(1+pair),GRID)*inv[mask]*last[tail]
    assert nrows==332387 and counts=={0:nmix,1:26671430}
    assert tuple(pure)==Q and M[5]==0 and pure[0]==0
    total=F(0)
    for q in Q:
        d=delta[q]
        assert pure[q]<d<1
        gap=d-pure[q]
        weight=1/(4*gap*(1-d))
        c=M[q]*weight
        total+=c
        print("q,F+,gap-,weight+,bill+",q,ceil(pure[q]*10**8),int(gap*10**8),ceil(weight*10**8),ceil(c*10**12))
    assert isinstance(total,F)
    val=ceil(total*10**12)
    assert val==CEILS[level-1]
    b=F(CREDIT[level-1],1000)
    c=F(val,10**12)
    assert 1-c-b>0 and (1-c-b)**2>4*c*b
    assert delta[5]-pure[5]>F(26,1000)
    print('TOTAL x1e12 up',val,'validated new',b)


if __name__=='__main__':
    assert __debug__
    exe,*files=sys.argv[1:]
    assert len(files)==4
    extra()
    for m,path in enumerate(files,1):
        verify_small(exe,m)
        check(Path(path),m)
