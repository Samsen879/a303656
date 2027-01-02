"""Here: python3 -I -B -S code/singletrace.py | cmp - code/receipts/singletrace.txt"""
from pathlib import Path
from itertools import combinations
from fractions import Fraction as F
from math import prod,gcd,lcm,ceil
from collections import defaultdict
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from charged import fk
def constants():
    # Check powers as linear expressions in j=log2 X, s=log2 j.
    # All such comparisons are weakest at s=64 as s/2^s decreases.
    s=64;j=1<<s
    assert 512000*s<j and 40*(s+1)*(1<<40)<j
    assert 25*s+2<F(1,100)*j and 44*s+1<F(1,1000)*j
    assert F(1,8)-F(40,j**14)>F(1,9)
    assert F(1,9)-F(2,j)>F(1,12)
    assert 4/j**6<1/100 and F(1,3*j**12)+F(40*j*j+54,j**100)<F(1,100*j**3)
    assert F(101,49)<F(5,2)
    assert F(1,2)-F(44,100)==F(3,50) and 31*s+2<F(1,100)*j
    assert F(16*22,25)-2<13 and 74*s+1<F(1,100)*j
    assert F(1,2)-16*F(s,j)>F(49,100)
    assert F(2*1000000*j,j**256)<1
    print('linear exponent comparisons at s=64 PASS')
def weights(h,g):
    D=lcm(h,g);fac=fk.factorize(D)
    q=max(fac);power=q**fac[q]
    def lo(n):return n//(q**fk.factorize(n).get(q,0))
    return h,g,q,power,lo(h),lo(g),max(h,g),D//power
def costs(items):
    I=lambda n:prod(F(4,3) if p<=31 else F(2) for p in fk.factorize(n))
    price=upper=lower=F()
    for h,g,q,w,m,n,H,r in items:
        k=F(4,3) if q<=31 else F(1)
        for i,j,s,z,a,c,U,d in items:
            if q!=s:continue
            # Distinguish the diagonal by loop indices in the separate pass below.
            lower+=F(1,H*U)
            upper+=k*I(lcm(r,d))*gcd(r,d)/(H*U)
    for ii,(h,g,q,w,m,n,H,r) in enumerate(items):
        k=F(4,3) if q<=31 else F(1)
        price+=k*I(r)/(H*w)
        for i,j,s,z,a,c,U,d in items[:ii]:
            if q!=s:continue
            x=gcd(m,a);y=gcd(n,c)
            price+=2*k*I(lcm(r,d))*min(F(x*y,H*U),F(1,H*max(i//x,j//y)),F(1,U*max(h//x,g//y)))
    assert lower<=price<=upper
    return price
def tr(p,x,r,t):
    # Normalized trace over a nontrivial orbit of translation characters.
    if pow(p,t,r)!=1:return F()
    z=pow(x,(p**t-1)//r,p)
    return F(1) if z==1 else F(-1,r-1)
def experiment(j,b):
    X=1<<j;L=1<<(j//2-2);d=defaultdict(list)
    for p in fk.inert_primes(X+1,2*X):
        if p%3!=1:continue
        M=(p-1)//2;f=fk.factorize(M)
        active=[r for r in f if L<r<=2*L]
        if len(active)!=1:continue
        r=active[0]
        if f[r]!=1 or len(d[r])==b:continue
        h,g=fk.periods(p)
        if h%r or g%r or lcm(h,g)!=M:continue
        d[r].append(p)
    rows={r:v for r,v in d.items() if len(v)==b}
    assert len(rows)>3
    old=[];new=[];flags=0;probes=0;peak=F()
    for r,V in rows.items():
        for p in V:
            h,g=fk.periods(p)
            n=(p-1)//r;a=1+n*(-pow(n,-1,r)%r)
            x=pow(9,a,p);y=pow(25,a,p)
            assert pow(pow(3,a,p),2,p)==x and pow(pow(5,a,p),2,p)==y
            i=fk.order(x,p);k=fk.order(y,p)
            assert (i*r,k*r)==(h,g) and pow(pow(3,a,p),lcm(i,k),p)==p-1
            assert pow(x,r,p)==pow(9,r,p) and pow(y,r,p)==pow(25,r,p)
            q,w=weights(h,g)[2:4]
            assert q==fk.top_prime(p) and w<=fk.top_prime_power(p)
            assert lcm(h,g)%w==0 and lcm(h,g)//w%q
            old.append(weights(h,g));new.append(weights(i,k))
    for t in range(1,17):
        for u,v in ((1,0),(0,1),(1,1),(1,-1),(2,3)):
            singles={}
            for r,V in rows.items():
                part=[]
                for p in V:
                    x=pow(9,u,p)*pow(25,v,p)%p
                    n=(p-1)//r;a=1+n*(-pow(n,-1,r)%r)
                    z=abs(tr(p,x,r,t)-tr(p,pow(x,a,p),r,t))
                    assert tr(p,pow(x,a,p),r,t)==1
                    part.append((p,z))
                    flags+=1
                singles[r]=part
                assert sum(z for p,z in part)<=2*b
                probes+=1
            for r,l in combinations(rows,2):
                # At the other coordinate p!=1, so the trace is 0 or 1.
                val=sum(z for p,z in singles[r] if pow(p,t,l)==1)
                val+=sum(z for p,z in singles[l] if pow(p,t,r)==1)
                assert val<=(2 if t==1 else 5*t)*b
                if t==1:assert val==0
                peak=max(peak,val)
                probes+=1
    a=costs(old);z=costs(new);Y=max(lcm(h,g) for h,g,*_ in new)
    assert z>=F(len(old)**2,Y**3)
    print('j b',j,b,'groups count',len(rows),len(new),'local tests',flags,
          'traces',probes,'max two-factor',peak,'T x1e12 up',ceil(a*10**12),ceil(z*10**12))
if __name__=='__main__':
    constants()
    for j in (16,18,20,22):experiment(j,3)
