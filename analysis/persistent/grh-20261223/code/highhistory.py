"""Here: python3 -I -B -S code/highhistory.py"""
from pathlib import Path
from fractions import Fraction as F
from collections import Counter
from math import gcd,lcm,prod,isqrt,factorial,ceil
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from marginal import fk,I,J,fac,divisors,phi,logbounds,expbounds,einbounds
from spent import history,primes

def constants():
    assert F('1.19')*logbounds(1009)[1]<8*logbounds(3)[0]
    assert logbounds(3)[0]>1 and logbounds(2)[0]>F(2,3)
    for t in range(4,2001):
        D=4*4**t
        assert (2*t+5)*D+2*t+8<=4*t*D
        assert 3*2**t*4+9*4**t<=4*D
    for t in range(4,8):
        D=4*4**t
        assert 6*8**D*factorial(D)*(2*(2**t-1))**2<=(2**(2*t*D)-1)**2
    for A in (F(2),F('2.1'),F('3.2'),F(11),F(100)):
        for R in range(2,100):
            s=(A+2)*R/A;t=(A+2)*R/2
            assert s>=2 and t>=4 and 1/s+1/t==F(1,R)
            assert 2*t+5<=A*(s+2)+4 and A*(s+2)+5==(A+2)*R+2*A+5
    print('bounds, 1997 low integers, 490 Holder pairs PASS')
    for H in (3**24,3**100,3**800,3**2000):
        for den in (2,3,4,11):
            for ns in (1,2,4,9,15):
                ps=[p for p in fk.primes_upto(73) if p>3][:ns]
                W=3**((H.bit_length()-1)//(2*den))
                while (3*W)**den<=H:W*=3
                N=W*3*prod(ps)
                if N>H:continue
                h=1+ns
                assert 3**(den*(h-1))<H**(den-1)
                assert factorial(h)<=N and W**den<=H<(3*W)**den
                if h>8:assert (3**h)*factorial(h)>=h**h
    print('truncated smooth products, exact cutoffs PASS')

def sample():
    test=(331,463,547,571,691,911,967,1231,1291,1723,1831,2011,2131,2311,2371,2591,2671,2731,3571)
    stat=Counter()
    for i,j in fk.CLASSES:
        laws,alph=history(i,j,stat)
        nu=sum(sum(laws[d][z]*v*v for z,v in a.items()) for t,a in alph.items() for d in [prod(q for q in primes if q<t)])
        assert nu<=1
        # Precompute the law of the current projection, with and without alpha.
        lp={};ap={}
        for t in primes+(11,):
            d=prod(q for q in primes if q<t)
            for f in divisors(d):
                l=Counter();a=Counter()
                for (x,y),v in laws[d].items():
                    l[x%f,y%f]+=v
                    if t<11:a[x%f,y%f]+=v*alph[t][x,y]
                lp[t,f]=l;ap[t,f]=a
        tab=[]
        for p in test:
            h,g=fk.periods(p);D=lcm(h,g);q=fk.top_prime(p)
            r=D
            while r%q==0:r//=q
            assert q>7 and 105%r==0
            xs={pow(3,i+2*a,p):a for a in range(h)}
            for z in sorted({0,1,(3**i+5**j)%p}):
                hits=[]
                for b in range(g):
                    x=(z-pow(5,j+2*b,p))%p
                    if x in xs:hits.append((xs[x],b))
                if not hits:continue
                grid={};c=F(0)
                for d in divisors(r):
                    u,v=gcd(d,h),gcd(d,g)
                    eta=Counter((a%u,b%v) for a,b in hits)
                    c=max(c,F(sum(m*m for m in eta.values())*u*v,h*h*g*g*d))
                    grid[d]=u,v,eta
                b=F(isqrt((2**80*c.numerator-1)//c.denominator)+1,2**40)
                def val(weights,d):
                    u,v,hits0=grid[d]
                    return sum(hits0[x%u,y%v]*w for (x,y),w in weights.items())*F(u*v,h*g)/b
                prev=F(len(hits),h*g)/b
                assert prev<=1
                caps=[prev];parts=[];d=1
                for t in sorted(fac(r)):
                    a=val(ap[t,d],d)
                    assert prev==val(lp[t,d],d)
                    nxt=val(lp[11,t*d],t*d)
                    assert prev<=I(d) and nxt<=2*prev and nxt-prev<=2*a
                    stat['growth']+=nxt>prev
                    stat['steps']+=1
                    for k in (2,3,4,5,6,7):
                        assert nxt**k-prev**k<=2*(2**k-1)*I(d)**(k-1)*a
                        stat['convex']+=1
                    parts.append((t,d,a));caps.append(nxt)
                    prev=nxt;d*=t
                assert d==r
                for idx,v in enumerate(caps):
                    assert caps[-1]<=2**(len(caps)-idx-1)*v
                tab.append((p,z,r,caps,parts))
        for seed in range(12):
            labels=[];used=set()
            for ix,(p,z,r,caps,parts) in enumerate(tab[seed:]+tab[:seed]):
                if p in used:continue
                used.add(p)
                k=(ix+seed)%len(caps);e=prod(t for t,_,_ in parts[:k])
                labels.append((e,caps[k],parts[:k],F(1+(seed+ix)%11,p)))
            T=max(phi(a)*sum(w for e,_,_,w in labels if e%a==0) for a in divisors(105))
            for t in (2,3,4,5,6,7):
                ss=Counter();delta=F(0);left=F(0);base=F(0)
                for e,u,parts,w in labels:
                    base+=w;left+=w*u**t
                    for ell,d,a in parts:
                        delta+=w*I(d)**(t-1)*a
                        for m in divisors(d):ss[ell,m]+=w*I(d)**t
                assert left<=base+2*(2**t-1)*delta
                q=sum(J(d)*z*z for (_,d),z in ss.items())
                assert delta**2<=nu*q
                S=F(0);prod1=F(1);prod2=F(1)
                for ell in primes:
                    S+=prod1**2*prod2/(ell-1)**2
                    prod1*=1+(I(ell)**t-1)/(ell-1)
                    prod2*=1+I(ell)**(2*t-1)*(ell+1-I(ell))/(ell-1)**2
                assert q<=S*T*T and max(F(),left-T)**2<=(2*(2**t-1)*T)**2*S
                stat['tables']+=1
        stat['labels']+=len(tab)
    print('histories',sorted(stat.items()))
if __name__=='__main__':
    constants();sample()
