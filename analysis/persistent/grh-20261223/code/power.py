"""Here: python3 -I -B -S code/power.py"""
from pathlib import Path
from collections import Counter,defaultdict
from math import gcd,lcm,isqrt
from fractions import Fraction as F
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from moments import fk,divisors
from allowance import rational_mask

def height():
    freq=Counter();rare=0
    for p in fk.inert_primes(7,18000):
        h,g=fk.periods(p);D=lcm(h,g)
        u=isqrt(D)
        table={}
        for a in range(-u,u+1):table.setdefault(pow(9,a,p),[]).append(a)
        L=min(max(abs(a),abs(b)) for b in range(-u,u+1) for a in table.get(pow(25,-b,p),[]) if a or b)
        assert 0<L<=u
        freq[p.bit_length()-1,L]+=1
        rare+=L**3<=D
    for (j,t),v in freq.items():assert 693*j*v<48000*t**2
    print('mixed height, primes/q-boxes/cube-short',sum(freq.values()),len(freq),rare)

def price():
    cnt=Counter()
    for p in fk.inert_primes(7,184):
        h,g=fk.periods(p)
        D=lcm(h,g);n=gcd(h,g);k=D//n;C=p//2//D
        q=fk.top_prime(p);r=D;rho=1
        while r%q==0:r//=q
        while n%(q*rho)==0:rho*=q
        for i,j in fk.CLASSES:
            res=defaultdict(list)
            for a in range(h):
                for b in range(g):
                    z=(pow(3,2*a+i,p)+pow(5,2*b+j,p))%p
                    if z:res[z].append((a,b))
            for pts in res.values():
                B=F(len(pts),n)
                for d in divisors(r):
                    m=gcd(n,d)
                    cc=Counter((a%gcd(h,d),b%gcd(g,d)) for a,b in pts)
                    v=F(m*sum(t*t for t in cc.values()),n*n)
                    e=v-F(4,3*rho)*B
                    assert v<=B*B or e<=F(8,9*C)*B or e**2<=16*F(k*k,D)*B
                    cnt['all']+=1;cnt['rho>1']+=rho>1;cnt['d>1']+=d>1
    print('new projection formula',sorted(cnt.items()))

def envelope():
    for index,s,e,l in [(15,F('.224'),F('.0146'),F('.045')),
                        (262,F('.0043'),F('.000001'),F('.0001'))]:
        x,y=rational_mask(index)
        assert x<s and y<e and (l-3*e)*F('.693')*(2**index-1)/2>5
        def greater(w,t):assert (1-s)*w-l>=t,(w,t)
        def check1(a,t):
            r=(1-2*a)/3
            for x in (l,r,F('.2'),t):
                m=max(-r,-x)
                w=max(F(),min(2*x,(1-x)/2),x-F(1,2))
                greater(w,x+m)
        def check2(a,t,q):
            r=(1-2*a)/3
            # q | n, so log_D rho >= q (q here denotes the lower exponent).
            for x in (F(),r,F('.2'),F(2,3),t):
                m=max(-r,-x)
                w=max(F(),min(2*x,(1-x)/2),x-F(1,2))
                assert (1-2*s)*w-l>=2*x+max(2*m,m-q)-q
        if index==15:
            check1(F(),F('.487'))
            check2(F(),F(2,3),F('.620'))
            check2(F(),F('.9'),F('.96'))
            zero,mix=F('.21'),F('.07')
        else:
            for a,b in zip(('0','.05','.2','.4'),('.554','.532','.465','.376')):check1(F(a),F(b))
            check2(F(),F(2,3),F('.502'))
            check2(F(),F(1),F('.838'))
            check2(F('.069'),F(1),F('.931'))
            for t in (0,1):greater(t+F('.862'),t+F('.069'))
            zero,mix=F('.33'),F('.22')
        for t in (0,1):
            greater(1+t-3*zero,t)
            greater(1+t-3*mix,t+F(1,3))
        print('rational thresholds PASS',index,'s<',s,'e<',e,'loss',l)
    assert (F('4.1')**2<17 and (F('2.025')**2>F('4.1'))
            and 4*F('4.1')/3+4*F('2.025')<17)
    # s*, e* are bounded for all larger input b by dominating the logarithm.
    for t in (15,262):
        L=F('.693')*t-F('.367')
        from moments import logbounds
        s=F('.694')/(L-3*logbounds(L,12)[1]-F('3e-12')*L)
        e=(42+12*(F('.694')*t+1))/(F('.693')*2**t)+2*s*(5+L)/L**3
        assert s< (F('.224') if t==15 else F('.0043'))
        assert e< (F('.0146') if t==15 else F('.000001'))
if __name__=='__main__':envelope();height();price()
