"""Here: python3 -I -B -S code/discount.py"""
import sys
from math import prod
from fractions import Fraction as F
from pathlib import Path
from itertools import combinations
sys.path.insert(0,str(Path(__file__).resolve().parent))
from complement import fk,S,sqrt_hi,loglo,loghi,ehi,up,down
from moments import einbounds
# eta in percent, N, 10 beta, S upper in hundredths
rows=[(46,1,19,50),(44,1,11,87),(42,2,18,99),(40,2,14,156),
      (38,3,17,219),(36,4,19,380),(34,4,17,680),(32,5,19,1340),
      (30,6,20,3200),(28,8,22,9000),(26,10,24,37000),(24,12,25,250000)]
def prime_constants():
    Q=2**16
    ps=fk.primes_upto(Q)
    small=[p for p in ps if p<=31]
    phi=prod(1-F(1,p) for p in small)
    shift=sum(loghi(p)/(p-1) for p in small)
    R=prod(small)
    P=prod(1+F(1,3*(p-1)) for p in small[1:])
    assert loghi(R)<27 and loghi(R//2)<F('25.36')
    assert shift+1+4096*ehi(-32)/phi<F('4.2')
    assert phi*P*ehi(F(1,31))<F('.242')
    assert ehi(4)<55 and sum(loghi(p) for p in ps if p<55)<45
    assert F(2,5)*(ehi(F(5,2))-1)<F(5,2)*(F('1.52')+loglo(2)/2)
    print("harmonic multiplier",float(up(phi*P*ehi(F(1,31)))))
    x=y=t=F(0)
    lo=F(1);hi=top=F(-9)
    for p in ps:
        lo=min(lo,x-loghi(p))
        x+=down(loglo(p)/p);y+=up(loghi(p)/p)
        if p>2:t+=loghi(1+F(1,(3 if p<32 else 1)*(p-1)))
        if p>=53:
            hi=max(hi,y-loglo(p))
            top=max(top,t-loglo(max(4,loglo(p))))
    lo=min(lo,x-loghi(Q))
    assert lo>F('-1.52') and hi<F('-1.12') and top<F('-.83')
    err=F(5*45,100*16)
    loss=F(2*8,5*256)+F(257,256)*(1+loghi(256))/256
    assert err<F('.141') and loss<F('.039')
    assert x-loghi(Q)>F('-1.33') and y-loglo(Q)<F('-1.32')
    assert t-loglo(loglo(Q))<F('-.875')
    assert F('-.875')+err/loglo(Q)+F(1,Q)<F('-.83')
    print("A range and product on grid",float(lo),float(hi),float(top))
def calc(a,N,b,v=160):
    beta=F(b,10);eta=F(a,100);delta=1-2*eta
    t=eta*N/delta
    base=2**(N+1)*F('.242')*(eta+F('4.2')/v)
    slope=((eta-F('6.34')/v)-eta/(2*(sqrt_hi(2*t)-F(1,S))))/delta
    rho=slope*beta-loghi(2)
    assert rho>0 and ehi(-rho)<1
    z=t-F(1,2)-sqrt_hi(2*t)/2-F('6.34')*N/(delta*v)
    term=(N+2)*loghi(2)-F('.83')+up(einbounds(beta)[1])-beta*z
    return base+ehi(term)*delta/N/(1-ehi(-rho))
def bernoulli():
    # Enumerate all fair subsets and every thinning of the small primes.
    small=[3,5,7,11,13];big=[37,41,43,47,53]
    cnt=0
    for r in range(6):
        for s in range(6):
            if not r+s:continue
            P=small[:r]+big[:s]
            R=prod(P)
            out={};base={};kept=0;logloss=0
            for mask in range(1<<(r+s)):
                d=prod(p for j,p in enumerate(P) if mask>>j&1)
                if d*d<=R:kept+=1
                i=mask&((1<<r)-1)
                p0=F(1,2**(r+s+i.bit_count()))
                w=i
                while True:
                    lost=prod(p for j,p in enumerate(small) if w>>j&1)
                    t=d//lost
                    out[t]=out.get(t,F(0))+p0
                    if d*d<=R:logloss+=p0*loghi(lost)
                    cnt+=1
                    if not w:break
                    w=(w-1)&i
                base[d]=F(1,3**i.bit_count())
            I=F(4,3)**r*2**s
            assert kept*2==2**(r+s)
            assert out=={d:w/I for d,w in base.items()}
            assert 2*logloss<=sum(loghi(p) for p in small[:r])/4+F(1,10**12)
    print(cnt,'fair subsets with thinning PASS')
if __name__=='__main__':
    for a,n,b,h in rows:
        val=calc(a,n,b)
        print(a,n,b,float(up(val)),h/100,flush=True)
        assert val<F(h,100)
    bernoulli();prime_constants()
