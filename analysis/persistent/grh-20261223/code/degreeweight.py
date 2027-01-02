"""Here: python3 -I -B -S code/degreeweight.py | cmp - code/receipts/degreeweight.txt"""
from fractions import Fraction as F
from math import ceil,isqrt,lcm,gcd,prod
from functools import cache
from collections import Counter
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from moments import logbounds,expbounds,divisors,fk
from marginal import roundup,I,J,phi
from firstcap import up
def main():
    Q=1<<96;M=1<<20
    isp=bytearray([1])*(M+1)
    Z=G=Q;S=0;n=0
    for t in range(3,M,2):
        if not isp[t]:continue
        if t*t<=M:isp[t*t::2*t]=bytes(1+(M-t*t)//(2*t))
        n+=1
        u=t<<3072
        for _ in range(5):u=isqrt(u)
        assert u**32<=t<<3072<(u+1)**32
        y=u+1;w=y*y
        A,B=(4,3) if t<=31 else (2,1)
        assert y<t*Q and w<t*Q*Q
        S+=roundup(w*Z*Z*G,Q**4*(t-1)**2)
        Z+=roundup(Z*(A*y*(t-1)-B*(t*Q-y)),B*(t*Q-y)*(t-1))
        G+=roundup(G*A*w*((B*t-A)*(t*Q*Q-w)+B*w*(t-1)),B*B*Q*Q*(t-1)**2*(t*Q*Q-w))
    assert n==82024 and F(S,Q)<F('2.066')
    print('head count and upper x1e12',n,ceil(10**12*F(S,Q)))
    # x=log a, W=exp(.1 sqrt(x log(e+x))).
    assert expbounds(F(1))[1]<3
    assert logbounds(67)[1]<F('4.21')
    assert expbounds(F('4.21')*8/100)[1]<F('1.41')
    assert F('4.21')/64< F(100,32**2)
    L=F('13.86');l,r=logbounds(L)
    assert l>F('2.62') and r<F('.19')*L
    assert F('1.302')**10>L and F('1.693')**5>L
    assert L>F(10,9)**10 and L>F(5,4)**5
    assert 3/L**2<F('.01')*l and l>F('2.01')
    assert 1+(F('.61')-F('.693')/2)/L<F('1.02')
    # Global bounds at t=3, then t >=5 and t>=37.
    for t,A in ((3,F(4,3)),(5,F(4,3)),(37,F(2))):
        a,b=expbounds(logbounds(t)[1]/50)
        B0=1+A*(t+1-A)/(t-1)**2 if t==3 else 1
        assert A/((1+(A-2)/t)*(1-b/t))<F('2.7')
        assert A/((1-F(1,t))**2*(1-b*b/t)*B0)<F('2.7')
    eta=F('.2')*F('.19')+F('2.7')*F('1.02')*(2*F('.302')+F('.693'))/L+F('.101')
    assert eta<F('.4')
    assert F('.117')*F('1.19')**4*(1+F(1,M))**2<F('.235')
    tail=F('.235')*14**3/(1<<12)*(F('3.11')+1/(F('.6')-F(3,13)))
    assert tail<F('.916')
    assert F('1.41')**2*F('2.066')+tail<F('2.25')**2
    print('x1e12 eta tail full',*(ceil(10**12*x) for x in (eta,tail,F('1.41')**2*F('2.066')+tail)))
def prices():
    j=256;v=j*F('.693');w=j*F('.694')
    assert F('1.296')*(1+v/2)<v
    assert 20000**3<1682**4
    assert (1<<j)>(w*(1<<39)**3)**2
    assert (F(9,8)+F(1,2**39))**2/4+(F('.24')+F(20,2**19))/F(9,8)**4<F('.47')
    assert F('1.41')**3<3 and F(2,3)+F(1,32)<F(3,4)
    main=F('.351')*F('.64804')*w/2**42
    c=F('2.221')*(F(3,4)+F(10,j))
    D=F('.47')*c
    E=F('.64804')*c/256
    assert main<F(1,10**10) and E<F('.00444') and D**3<F('.00444')**3*2560**2
    Q=F(1<<j,(1<<j)-1)
    val=10*Q*F('.008166')
    low=val*F('.0045')*(F(4,3)+2*F('2.25'))
    high=val*(F('.0025')*(F(4,3)+2*F('2.25'))+F('1.664')*F('.006'))
    assert low+F('.0921')<F('.0943') and high<F('.0021')
    print('x1e15 main E low high total',*(ceil(10**15*x) for x in (main,E,low,high,low+high)))
    # First-window lower bounds for the two degree limits and their intersection.
    assert F(2**42,100*w*w)>1300000
    assert logbounds(1300000)[0]>14
    assert logbounds(14)[0]>F('2.6')
    assert expbounds(F('.6'))[0]>F('1.82')
    assert F('1.82')*j**4*2/(256*w**2)>1900
    assert 2**21*2*j**4/(2560*w**3)>1200000
    assert F(1,6)-2/v>0 and F(1,12)-3/v>0
    assert F(1,10)**2*logbounds(4)[1]<F(1,4)
    assert F(1,1682)/w>F(1,2560)/v**3
    assert F(1,1682)/w>up(-j,12)/(256*v**2)
    print('ratios at least',1900,1200000)
def sample():
    # Independently check field hits, all auxiliary divisors, and the bilinear expansion.
    X=1<<23;F0=Counter();keys=[];stats=[0]*10
    for p in range(10000003,10500001,4):
        if not fk.is_inert(p):continue
        stats[0]+=1
        M=p//2
        h,g=fk.periods(p);D=lcm(h,g);A=M//h;B=M//g;C=M//D
        assert A*B*g*h==M**2 and C==gcd(A,B)
        div=divisors(M)
        hit1=[u for u in div if pow(9,M//u,p)==1]
        hit2=[v for v in div if pow(25,M//v,p)==1]
        assert set(hit1)==set(divisors(A)) and set(hit2)==set(divisors(B))
        pairs={(u,v) for u in hit1 for v in hit2 if 20000*(u*v)**2>X}
        assert pairs=={(u,v) for u in divisors(A) for v in divisors(B) if 20000*(u*v)**2>X}
        for u,v in pairs:
            m=lcm(u,v)
            assert M%m==0 and u*v*phi(m)>0
        if 10000*(A*B)**2>M:
            assert (A,B) in pairs
            stats[1]+=1
        stats[2]+=len(pairs)
        if C**6<=X:continue
        stats[3]+=1
        true=set()
        for u in set(hit1)&set(hit2):
            if u**6<=X:continue
            for a in div:
                if M%(a*u):continue
                if a>1 and a%max(fk.factorize(a))**2==0:continue
                true.add((u,a))
        other=set()
        for u in divisors(C):
            if u**6<=X:continue
            stats[4]+=1
            w=F(u,p);F0[1]+=w;other.add((u,1))
            d=M//u;cat={}
            for ell,k in sorted(fk.factorize(d).items()):
                R=prod(t**v for t,v in fk.factorize(d).items() if t<ell)
                cat[ell]=R
                for z in divisors(R):
                    a=z*ell
                    F0[a]+=w
                    other.add((u,a))
            keys.append((w,cat))
        assert true==other and (C,1) in true
        r=D;q=max(fk.factorize(D))
        while r%q==0:r//=q
        for a in divisors(r):
            if a>1 and a%max(fk.factorize(a))**2==0:continue
            assert (C,a) in true
            stats[5]+=1
        for u,a in other:
            m=u*a;b=u*u*phi(m)
            assert b*u>=u**3*phi(a)*phi(u)
            stats[6+(b**3>X**2)]+=1
    assert stats[6] and stats[7]
    # Direct comparison with J expansion; the full N here is M/u, not its low part.
    value=F()
    for w,L in keys:
        for v,R in keys:
            for t in L.keys()&R.keys():
                value+=w*v*I(lcm(L[t],R[t]))*gcd(L[t],R[t])
                stats[8]+=1
    sums=Counter()
    for a,w in F0.items():
        if a==1:continue
        t=max(fk.factorize(a));r=a//t
        for e in divisors(r):
            factors=fk.factorize(e)
            if gcd(e,r//e)>1 or any(i>1 for i in factors.values()):continue
            sums[t,r//e]+=w*prod(I(l)-1 for l in factors)
            stats[9]+=1
    # In (1702) d may contain the full power of a prime, or e may contain its only copy.
    assert sum(J(d)*I(d)**2*y*y for (t,d),y in sums.items())==value
    print('sample n nonzero Y-terms C6 diag exact-keys tiny-b larger-b ordered factors',*stats)
    print('distinct a, (t,d), x1e15 F(1) L^2',len(F0),len(sums),ceil(F0[1]*10**15),ceil(value*10**15))
if __name__=='__main__':main();prices();sample()
