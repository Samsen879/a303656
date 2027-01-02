"""Replay here: python3 -I -B -S code/anglealgebra.py"""
from collections import defaultdict,Counter
from functools import lru_cache
from itertools import combinations,product
from fractions import Fraction as F
from math import prod,gcd,lcm
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from zerocells import fk,fac,divisors,direction,inflation as I
from ordpay import sr

@lru_cache(None)
def pieces(d):
    a=F(1);j=F(1);h=F(1);H=F(1);psi=1
    for p,i in fac(d).items():
        v=I(p)
        j*=p/v-1 if i==1 else (p-1)*p**(i-1)/v
        psi*=(p+1)*p**(i-1)
        a*=1+(p-v+(i-1)*(p-1))/(v*(p+1))
        H*=((i+1)*(p-1)+1)/(p-1+v)
        h*=(p-v if i==1 else p-1)/(p-1+v)
    return j,h,H,a,psi

def algebra():
    n=0
    for d in range(1,3000,2):
        j,h,H,a,psi=pieces(d)
        assert j>0 and h>0
        assert sum(pieces(k)[0] for k in divisors(d))==d/I(d)
        assert sum(pieces(k)[1] for k in divisors(d))==H
        assert sum(pieces(k)[0]/pieces(k)[4] for k in divisors(d))==a
        n+=1
    c=0
    for b,u,x in product([F(k,4) for k in range(4,61)],[F(k,16) for k in range(17)],[F(k,32) for k in range(33)]):
        G=b*u;B=b-G
        left=b*b*(1+b*x)-G**2-B*(B+b*b*x)
        assert left>=0 and left**2>=4*G*G*B*(B+b*b*x)
        c+=1
    print('exact convolution',n,'joint split scalar',c)

def run():
    tab=defaultdict(list)
    for p in fk.inert_primes(7,30000):
        D=lcm(*fk.periods(p))
        if D<=300:tab[D].append(p)
    for D,primes in [(699,[1399,6991]),(1463,[2927,8779]),(2001,[4003,12007])]:
        assert D not in tab and all(fk.is_inert(p) and lcm(*fk.periods(p))==D for p in primes)
        tab[D]=primes
    for mode in range(2):
        lines=defaultdict(Counter);low=defaultdict(F);kappa={}
        direct=excess=F(0);orders=pairs=probes=tied=0
        Z=E=A=K=Ea=Es=S=E1=F(0)
        by=defaultdict(list)
        for D,P in sorted(tab.items()):
            q=max(fac(D));r=D//q**fac(D)[q]
            kappa[q]=k=F(4,3) if q<=31 else F(1)
            z=I(r)/D
            row=k*z/(q-1)*prod(1+I(l)/(l-1) for l in fk.primes_upto(q-1) if l>2)
            weights={p:F(p%5+1,6) if mode else F(1) for p in P}
            N=sum(weights.values())
            bins=defaultdict(Counter)
            for d in divisors(r):
                for p in P:
                    L=direction(p,d)
                    bins[d][L]+=weights[p]
                    lines[q,d][L]+=weights[p]*z
                low[q,d]+=N*z
            target=sum(weights[p]**2 for p in P)*pieces(r)[2]
            for p,t in combinations(P,2):
                if mode==0:
                    mod=p*t
                    a=[pow(9,i,mod) for i in range(D)]
                    b=[pow(25,i,mod) for i in range(D)]
                    ker=sum(x*y%mod==1 for x in a for y in b)
                    assert D*D%ker==0
                    num=D*D//ker
                    if D<=300: assert num==len({x*y%mod for x in a for y in b})
                    assert D*D%num==0
                    dec[p,t]=gcd(r,D*D//num)
                b=dec[p,t]
                pairs+=1
                for d in divisors(r):
                    ok=direction(p,d)==direction(t,d)
                    assert ok==(b%d==0)
                    probes+=1
                tied+=b>1
                target+=2*weights[p]*weights[t]*pieces(b)[2]
            centered=F(0);raw=F(0)
            ba=bs=bb=F(0)
            for d,c in bins.items():
                x=sum(m*m for m in c.values())
                j,h,H,a,psi=pieces(d)
                u=x-N*N/psi
                assert u>=0
                raw+=x*h;centered+=u*h
                if d>1:ba=max(ba,sr(u*psi/(psi-1)))
                if fk.is_prime(d):
                    bb=max(bb,sr(u))
                    if d>3:bs=max(bs,sr(x))
            assert raw==target
            direct+=row*raw;excess+=row*centered
            by[q].append((r,z,N,ba,bs,bb));orders+=len(P)>1
        for (q,d),c in lines.items():
            j,h,H,a,psi=pieces(d)
            Z+=kappa[q]*j*sum(t*t for t in c.values())
            A+=kappa[q]*j*low[q,d]**2/psi
        for q,v in by.items():
            for (r,z,N,ba,bs,bb),(t,w,m,ca,cs,cb) in product(v,repeat=2):
                d=gcd(r,t)
                factor=kappa[q]*z*w
                E+=factor*N*m*d/I(d)
                am=pieces(d)[3];em=d/I(d)
                sm=sum(pieces(k)[0] for k in divisors(d) if k==1 or max(fac(k))<=3)
                km=sum(pieces(k)[0]*(1 if k==1 else F(1,max(fac(k))+1)) for k in divisors(d))
                K+=factor*N*m*km
                S+=factor*N*m*sm
                Ea+=factor*ba*ca*(em-am)
                Es+=factor*bs*cs*(em-sm)
                E1+=factor*bb*cb*em
        assert tied>=3 and max(dec.values())>=69
        assert A<=Z<=min(E,direct,A+excess,A+Ea,S+Es)
        assert Z-E1-K<=0 or (Z-E1-K)**2<=4*K*E1
        print('mode',mode,len(tab),'repeated',orders,'pairs',pairs,'tests',probes,'b>1',tied)
        print('A Z E row centered A-price S3-price x1e6 down',*(int(x*10**6) for x in [A,Z,E,direct,A+excess,A+Ea,S+Es]))
    print('PASS')
if __name__=='__main__':
    dec={}
    algebra();run()
