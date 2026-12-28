"""Here: python3 -I -B -S code/jointsmall.py
Tests on smaller fields only. These are not the moduli of the infinite criterion.
"""
import sys,csv
from fractions import Fraction as F
from itertools import product
from collections import Counter
from math import gcd,lcm,prod,floor,ceil
from pathlib import Path
from functools import lru_cache
sys.path.insert(0,str(Path(__file__).resolve().parent))
from zetar import root,fk,fac,read,enclosure,nlog,li,ls,phi
from triadsplit import local,units
from jointres import I
from charged import floorroot

def allowed(m):
    D=range(1,m+1,2)
    return [(m,u,v) for u in D if m%u==0 for v in D if m%v==0 and (lcm(u,v)==m or u==v)]

def actions():
    tests=fields=0
    for m in (9,15,21,27,45):
        for _,u,v in allowed(m):
            H=set()
            for i,j in product(range(u),range(v)):
                a=i*(m//u);b=j*(m//v)
                g=gcd(a,b,m)
                r=m//g
                w=min((h*(a//g)%r,h*(b//g)%r) for h in units(r))
                H.add((r,w))
            assert sum(phi(r) for r,w in H)==u*v
            full=Counter()
            for r,(a,b) in H:
                assert a*u%r==b*v%r==0 and gcd(a,b,r)==1
                tmp=[]
                for p,d in fac(m).items():
                    s=fac(r).get(p,0)
                    L,c=local(p,d,s)
                    assert max(map(abs,c))<=p**d
                    tmp.append((p**s,L))
                c=[phi(r)*prod(T[i%h,1] for h,T in tmp) for i in range(r)]
                for x,y in product(range(u),range(v)):
                    full[x,y]+=c[(a*x+b*y)%r]
            for (x,y),z in full.items():
                assert z==u*v*phi(m)*int(not (x or y))
                tests+=1
            fields+=1
    print('joint actions fields, translation tests',fields,tests)

def data(n):
    with (root/f'joint{n}.csv').open() as f:
        inp=csv.reader(f)
        tag,k,a,b,w=next(inp)
        assert tag=='range' and int(k)==n and F(int(w),nlog)<=li<=ls<=F(int(w)+128,nlog)
        A={}
        for row in inp:
            m,u,v,count,*z=map(int,row)
            assert len(z)==4 and (m,u,v) not in A
            A[m,u,v]=count,z
        assert set(A)==set(t for m in range(3,64,2) for t in allowed(m))
    aa,bb,t=read(n)
    assert aa==int(a) and bb==int(b)
    assert all(A[k]==z for k,z in t.items())
    if n==18:
        P=[(p//2,*fk.periods(p)) for p in fk.inert_primes(7,1<<18)]
        for (m,u,v),(c,w) in A.items():
            assert c==sum(M%m==M//h%u==M//g%v==0 for M,h,g in P)
    print('rechecked',n,'fields',len(A),'common',len(t),'hits',sum(v[0] for v in A.values()))
    return A

def empirical():
    data(18)
    A=data(31)
    P=[p for p in fk.primes_upto(1024) if p%4==3]
    by=Counter()
    hist=Counter();Q=10**14
    for (m,u,v),(cnt,z) in A.items():
        d=phi(m)*u*v
        opts=[enclosure(31,(m,u,v),z,i) for i in range(4)]
        L=max(a for a,b in opts);R=min(b for a,b in opts)
        assert L<R
        euler=F()
        for p in P:
            if p<=m:continue
            for i in range(3,31,2):
                k=p**i-1
                if k>=2**30:break
                if k%m==0 and pow(9,k//u,p)==pow(25,k//v,p)==1:
                    euler+=F(1,i*(k+1))
        x=F(floor(10**12*(L+euler)),10**12)
        y=F(ceil(10**12*(R+euler+F(4,2**20))),10**12)
        hist['negative' if y<0 else 'positive' if x>0 else 'both']+=1
        c=gcd(u,v)
        scales=[]
        if u==v and c>=3 and m//c<=c**5 and all(e==1 for e in fac(m//c).values()):
            t=c*prod((I(p)-1 for p in fac(m//c)),start=F(1))
            scales.append((0,t,t))
        if lcm(u,v)==m:
            k=m//c
            w=floorroot(Q**6*c*k**2,6)
            a=8*c*I(k)*F(1,Q)
            scales.append((1,a*w,a*(w+1)))
        for i,s,t in scales:
            g=(i,m.bit_length())
            by[g,'n']+=1
            by[g,'h']+=cnt
            by[g,'l']+=min(x*s,x*t)
            by[g,'r']+=max(y*s,y*t)
            by[g,'a']+=s/F(2*d)
            by[g,'b']+=t/F(2*d)
    print('all field signs',sorted(hist.items()))
    for i in (0,1):
        for a,b in [(2,4),(5,5),(6,6),(2,6)]:
            def val(q):return sum(by[(i,j),q] for j in range(a,b+1))
            vs=[v/w for v in (val('l'),val('r')) for w in (val('a'),val('b'))]
            print('type,bitlength,fields,hits,weighted mean x1e7',i,a,b,val('n'),val('h'),
                  floor(min(vs)*10**7),ceil(max(vs)*10**7))
if __name__=='__main__':
    actions();empirical()
