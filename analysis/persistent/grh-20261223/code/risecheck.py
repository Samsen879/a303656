"""Here: python3 -I -B -S code/risecheck.py | cmp - code/receipts/risecheck.txt"""
import sys
from pathlib import Path
from math import gcd,lcm,isqrt
from fractions import Fraction as F
from collections import Counter
from functools import lru_cache
sys.path.insert(0,str(Path(__file__).resolve().parent))
from risegrid import limit,units,sqdown,sq
from halfvar import fk,divisors

def phi(t,b,y):
    z=t*(sq(8*b)+b/6)
    return max(z,b*y+t*t/(4*y)) if 8*y>=t else z
@lru_cache(None)
def gmax(n,B):
    return max(j for j in range(1,B+1,2) if n%j==0)

def endpoints():
    t=F(1,3);b=F(5,6)
    assert F(2582,1000)**2>F(20,3)
    assert phi(t,b,F(1))<F(907,1000)
    assert F(907,1000)+b*b/9<1 and all(t*t*d+b*b/d<1 for d in (1,7))
    t=F(84,10**6);b=F(5001,10000)
    assert phi(t,b,F(15,101))<F(75,1000) and F(132,10000)**2<2*t+t*b/6
    tests=0
    for B in (3,5,9,15,31):
        lo=sqdown(F(1,B))
        for s,q,base in units():
            h=sq(phi(t,b,F(B,q)));v=sq(phi(t,b,F(1,q)))
            lower=min(h,(h-v)/(1-lo))
            for g in range(1,B+1,2):
                a=h-lower
                # Verify the line directly against the up-rounded bound at every relevant node.
                diff=phi(t,b,F(g,q))-a*a-lower*lower*F(g,B)
                assert diff<=0 or diff*diff<=4*a*a*lower*lower*F(g,B)
                tests+=1
    print('endpoint and secant node checks',tests,'PASS')

def local():
    stats=Counter()
    for p in fk.inert_primes(7,1<<18):
        M=p//2;h,g=fk.periods(p);D=lcm(h,g)
        q=fk.top_prime(p)
        if q<7 or max(fk.factorize(M))!=q:continue
        n=gcd(h,g);C=M//D;L=M*M//(h*g)
        assert C*C*(D//n)==L
        R=M
        while R%q==0:R//=q
        rho=1
        while n%(rho*q)==0:rho*=q
        stats['labels']+=1
        data=[]
        B=max(j for j in (3,5,9,15,31) if j<q)
        gC=gmax(C,B)
        for d in divisors(R):
            e=gcd(d,D);u=gcd(d,h);v=gcd(d,g)
            f=M//(q*d)
            a=F(L*u*v,M*d)
            assert a==F(gcd(C,M//d)*gcd(e,n),n)
            gf=gmax(f,B)
            assert a<=F(C*gf,rho*gC)
            assert F(e,d)<=min(1,F(gf,gC))
            if rho>=q:
                assert a<=F(f,q)
                assert a**3<=F(p*L*L*d,2*M*M*q*q)
            data.append((d,e,u,v,a,gf))
            stats['moduli']+=1
        r0=sq(F(p*L*L,M*M))
        key='small C' if C==1 else ('higher C' if C<=B else 'large C')
        if stats[key]>=60 or M>40000:continue
        stats[key]+=1
        tau=F(84,10**6);b=F(5001,10000)
        w0=sqdown(min(b*b/2,phi(tau,b,F(gC,q))))/C
        ws=[(tau,b,min(1,tau/r0,sqdown(b*rho*gC/((F(1,2)+r0)*C*q)))),
            (F(1,3),F(5,6),min(1,F(1,3)/r0,sqdown(F(5,6)*rho/((F(1,2)+r0)*C))))]
        for parity in ((0,0),(1,0),(0,1),(1,1)):
            for z in (0,1,p//2,p-1):
                points=fk.fibre(p,parity,z);E=len(points);mu=F(L*E,M)
                stats['points']+=E
                if not z and not E:continue
                for d,e,u,v,a,gf in data:
                    cells=Counter((x%u,y%v) for x,y in points)
                    pairs=sum(k*k for k in cells.values())
                    moment=F(L*L*u*v*pairs,d*M*M)
                    if not z:
                        assert E==n and moment==C*C*F(e,d)
                        assert w0*w0*moment<=phi(tau,b,F(gf,q))
                        stats['zero']+=1
                    else:
                        for t,b1,w in ws:
                            y=w*w*mu*a/b1
                            var=w*w*(moment-mu*mu/d)
                            assert 0<=var<=min(t*t*d,phi(t,b1,y))
                            if t==tau:assert var<=phi(t,b1,F(gf,q))
                            else:assert w*w*moment<=1
                            stats['weighted']+=1
    print('real fibres and projection checks',sorted(stats.items()),'PASS')
if __name__=='__main__':
    endpoints()
    local()
