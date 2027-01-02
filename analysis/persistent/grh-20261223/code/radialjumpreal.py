"""After bash code/radialrows.sh 1024 1025 3 1, here:
python3 -I -B -S code/radialjumpreal.py | cmp - code/receipts/radialjumpreal.txt"""
from fractions import Fraction as F
from collections import Counter,defaultdict
from functools import lru_cache
from itertools import combinations_with_replacement
from math import prod,gcd,ceil
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from radiallead import fac,ds,price,active,invI
from radiallevels import read,local,DEN
def first(p,l,st):
    v=p//2;w=l
    while v%l==0 and w<=2**28:
        v//=l
        x,y=pow(9,v,p),pow(25,v,p)
        st['tests']+=1
        if x!=1 or y!=1:
            assert pow(x,l,p)==pow(y,l,p)==1
            if x==1:return w,l
            t=1
            for a in range(l):
                if y==t:return w,a
                t=t*x%p
            raise AssertionError
        w*=l
    return 0,None
H=(1,2,99)
@lru_cache(24576)
def cols(g,same,missing):
    # j-weighted pair mass under first h distinct primes. Empty subset omitted.
    t=u=F(1)
    y=z=F(1)
    for l,n in sorted(fac(g).items()):
        r=l**n*invI(l)-1
        j=F(1,l+1) if missing%l==0 else F(int(same%l==0))
        u+=r*j*u
        z+=r*j*y
        y+=r*j*t
        t*=r+1
    return y-1,z-1,u-1
def check():
    total=0
    for g in range(1,2000,2):
        for same in ds(g):
            missing=prod(l for l in fac(g) if (l+g+same)%5<=1)
            direct=[F(),F(),F()]
            for e in ds(g)[1:]:
                P=sorted(fac(e),reverse=True)
                for j,h in enumerate(H):
                    direct[j]+=price(e)*prod(F(1,l+1) if missing%l==0 else F(int(same%l==0)) for l in P[:h])
            assert tuple(direct)==cols(g,same,missing)
            total+=1
    print('divisor sums',total)
def run():
    head,rows,_,_=read('.work/radialrows_1024_1025_3_1.csv')
    assert head==[1024,1025,3]
    st=Counter();z=defaultdict(Counter);n=defaultdict(Counter)
    def add(par,d,name,v):
        a=v.numerator//v.denominator
        for s in par:z[s,d][name]+=a;n[s,d][name]+=1
    for q in (101,127,211,241):
        rec={}
        for p,h,g,_ in rows[q]:
            M,D,r=local(p,h,g,q);u=M
            while u%q==0:u//=q
            rays={}
            for l in fac(u):
                w,c=first(p,l,st)
                if w:
                    assert D%l==0 and (M//D)%(w//l)==0 and (M//D)%w
                    a,b=(1,0) if c==l else (c,1)
                    assert pow(9,a*(D//l),p)==pow(25,b*(D//l),p)
                    rays[l]=(w,c)
                    st['deep']+=int(w>l)
                else:
                    assert D%l or l**(fac(M//D)[l]+1)>2**28
                    st['missing']+=1
                st['positions']+=1
            rec[p]=M,u,r,rays;st['labels']+=1
        for p,t in combinations_with_replacement(rec,2):
            M,u,r,R=rec[p];N,v,o,O=rec[t]
            par=[s for s in (1,2,3) if active(s,M) and active(s,N)]
            if not par:continue
            st['pairs']+=1
            d=p==t;w=F((1+(not d))*DEN,M*N*invI(u)*invI(v))
            g=gcd(u,v)
            if g==1:continue
            base=cols(g,1,g)
            same=mis=miss=1
            for l in fac(g):
                if l not in R or l not in O:
                    mis*=l;miss*=l
                    assert r%l or o%l
                else:
                    if R[l][1]==O[l][1]:same*=l
                    if R[l][0]>l or O[l][0]>l:miss*=l
            full=cols(g,same,mis)
            short=cols(g,same,miss)
            exact=cols(gcd(r,o),same,1)
            assert full[0]>=full[1]>=full[2]>=0
            assert all(a>=b for a,b in zip(full,exact))
            for j,h in enumerate(H):
                for name,cost in [('first',short[j]-base[j]),('multi',full[j]-base[j]),('mean',base[j])]:
                    add(par,d,name+str(h),w*cost)
    print('work',sorted(st.items()))
    print('s h=1,2,99 (all) x1e27 floors and ceilings of first, multi, multi off-diagonal, mean')
    prior=[s.split() for s in Path('code/receipts/radialleadreal.txt').read_text().splitlines()]
    for s in (1,2,3):
        for h in H:
            p=[s,h]
            for key,off in [('first',False),('multi',False),('multi',True),('mean',False)]:
                key+=str(h)
                a=sum(z[s,d][key] for d in range(2-off))
                b=a+sum(n[s,d][key] for d in range(2-off))
                if not off:assert b>=0
                p.extend([F(a*10**27,DEN).__floor__(),ceil(F(b*10**27,DEN))])
            if h==1:
                r,=[t for t in prior if t[:2]==[str(s),'known1']]
                assert p[2:4]==list(map(int,r[2:4]))
                r,=[t for t in prior if t[:2]==[str(s),'mean1']]
                assert p[-2:]==list(map(int,r[2:4]))
            print(*p)
    print('PASS')
if __name__=='__main__':check();run()
