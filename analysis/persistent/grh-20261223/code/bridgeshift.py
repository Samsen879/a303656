"""Here: python3 -I -B -S code/bridgeshift.py | cmp - code/receipts/bridgeshift.txt"""
from fractions import Fraction as F
from math import gcd, lcm, prod
from collections import defaultdict
from itertools import product
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from cost39 import inflate,fk
from needle import gamma16

def optimum():
    cnt=0
    for k,l in product(range(21),range(33)):
        a=F(k,20);t=F(l,16)
        if t>=2*a*(1-a):
            ans=t+(1-a)**2
            x=F(1)
        else:
            ans=t/a-t*t/(4*a*a)
            x=2*a*a/(2*a-t)
        assert 0<x<=1 and ans>=t
        c=lambda y:t*y+max(F(0),y-a)**2-ans*y*y
        assert c(x)==0
        # Cross-check minima of the two quadratic pieces in x itself.
        for lo,hi,b,d in ((F(0),a,t,-ans),(a,F(1),t-2*a,1-ans)):
            assert c(lo)>=0 and c(hi)>=0
            if d>0:
                z=-b/(2*d)
                if lo<=z<=hi:
                    assert c(z)>=0
            cnt+=1
    print('quadratic pieces',cnt)

def prime_cert(p,fac):
    assert prod(q**v for q,v in fac.items())==p-1
    for q in fac:
        assert fk.is_prime(q)
        for a in range(2,100):
            if pow(a,p-1,p)!=1:return False
            if gcd(p,pow(a,(p-1)//q,p)-1)==1:break
        else:return False
    return True

def order(b,p,fac):
    d=p-1
    for u in fac:
        while d%u==0 and pow(b,d//u,p)==1:d//=u
    assert pow(b,d,p)==1
    assert all(pow(b,d//u,p)!=1 for u in fac if d%u==0)
    return d

def sample(q,top,count):
    assert q>11
    seen=set()
    for a,k,j,w in product((1,2,3,4,5),range(35),range(37),range(21)):
        m=q**a * 5**k * 7**j * 11**w
        if m.bit_length()>top+8:continue
        l=0
        while m.bit_length()<top:
            m*=3;l+=1
        p=2*m+1
        if p in seen or pow(2,p-1,p)!=1:continue
        fac={u:v for u,v in ((2,1),(3,l),(5,k),(7,j),(11,w),(q,a)) if v}
        if not prime_cert(p,fac):continue
        h,g=(order(b,p,fac) for b in (9,25))
        d=lcm(h,g)
        if d%q:continue
        r=d
        while r%q==0:r//=q
        assert m%d==0 and p%4==3 and p>1<<top
        if p<1<<64:assert fk.periods(p)==(h,g)
        seen.add(p)
        yield (p,h,g,d,r,F(gamma16(d,h,g),16))
        if len(seen)==count:return
    raise ValueError((q,top,len(seen)))

def z(y,e):
    p,h,g,d,r,G=y
    t=d//(e*max(h//gcd(e,h),g//gcd(e,g)))
    assert t>=1
    return min(1,t/G)

def test():
    R=F(1,10)
    nb=nf=partial=zero=full=hits=nr=0
    for q in (17,37,53,197,503,1009):
        B=list(sample(q,41,16))
        P=list(sample(q,256,24))
        nb+=len(B);nf+=len(P)
        K=F(4,3) if q<=31 else F(1)
        U=defaultdict(F)
        for p,h,g,d,r,G in P:
            U[r]+=F(q*r,d)
        nr+=len(U)
        J=E=G2=literal=F(0)
        for r,u in U.items():
            ell=F(0)
            for y in B:
                p,h,g,d,s,G=y;e=gcd(r,s)
                ell+=G*inflate(s)/d*z(y,e)*e/inflate(e)
            a=min(1,ell/(5*R))
            J+=K*inflate(r)*ell*u/(q*r)
            if a==0:zero+=1
            elif a<1:partial+=1
            else:full+=1
            for s,v in U.items():E+=K*inflate(lcm(r,s))*u*v/(q*q*lcm(r,s))
        for x,y in product(P,B):
            r=x[4];s=y[4];e=gcd(r,s)
            literal+=K*inflate(lcm(r,s))*e*y[5]*z(y,e)/(x[3]*y[3])
        for x,y in product(B,B):
            r=x[4];s=y[4];e=gcd(r,s)
            G2+=K*inflate(lcm(r,s))*e*x[5]*y[5]*min(z(x,e),z(y,e))/(x[3]*y[3])
        assert J==literal
        assert E==sum(K*inflate(lcm(x[4],y[4]))*gcd(x[4],y[4])/(x[3]*y[3]) for x,y in product(P,P))
        if J*J<G2*E:hits+=1
        print('q',q,'bridge(first,last)',B[0][0],B[-1][0],'far(first,last)',P[0][0],P[-1][0],
              'floor 10^9 J^2/(g^2 E)',(10**9*J*J)//(G2*E))
    print('samples',nb,nf,'rows',nr,'alpha zero interior one',zero,partial,full,
          'strict cross',hits)
    assert partial and hits

if __name__=='__main__':
    optimum()
    test()
    print('PASS')
