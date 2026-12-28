"""Here: python3 -I -B -S code/exactsieve.py | cmp - code/receipts/exactsieve.txt"""
from pathlib import Path
from fractions import Fraction as F
from math import gcd,lcm,prod,ceil
from functools import cache
from itertools import product,combinations
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from exacttap import s,eta,primes,S,slopes,direct
from charged import fk

@cache
def phi(n):
    assert n>0 and n%2
    v=n;u=3
    while u*u<=n:
        if n%u==0:
            v-=v//u
            while n%u==0:n//=u
        u+=2
    return v-v//n if n>1 else v

def constants():
    v=1+F(1,2**220)
    assert (64*15)**10*20**5<2**121
    assert v*(F('.35056')+F(1,2**224))<F('.3691')*F('.95')
    assert v*F('2.221')<F('.3691')*F('6.02')
    assert v*F(4*224,2**112)<F('.3691')/10**12
    assert F('6.02')*(F(1,2)+F('5.1')/224)+F(1,10**12)<F('3.15')
    assert F('6.02')*F(3,2*224)<F('.041')
    assert F('6.02')/224<F('.027')
    assert F('.693147')*224>128
    print('archimedean and bad-prime constants PASS')

@cache
def fraction(m,b):
    # Direct enumeration of the cyclotomic coordinates mod 60.
    bits=[r for r in range(1,60,2) if gcd(60,r)==1 and (r-1)%gcd(60,m)==0 and r%4==3]
    def ok(r):
        val=(r%3==1) if b==3 else (r%5 in [2,3]) if b==5 else (r%3==1)^(r%5 in [2,3])
        return b==0 or val
    u=F(sum(map(ok,bits)),len(bits))
    assert u==({0:1,3:(1 if m%3==0 else F(1,2)),5:(0 if m%5==0 else F(1,2)),
              15:(1 if m%15==0 else F(1,2))}[b])
    return u
@cache
def terms(i,g):
    p=primes(i)[:g]
    return [(prod(a),(-1)**t) for t in range(g+1) for a in combinations(p,t)]
def filters():
    states=terms_used=0
    for C,d in product([1,3,5,7,9,11,13,15,21,25,27,33,39,105],[1,3,5,7,9,11,13,15,17,25,35,39,49,55,77,81,165,255]):
        for i,b in [(0,0),(1,3),(1,5),(1,15),(2,0),(3,3)]:
            if not [C%3==0 and d%3,C*d%3,d%3==0,C*d%3][i]:continue
            m=C*d
            assert F(phi(m),m)<=eta[i]
            for g,(u,t,q) in enumerate(slopes(i)):
                J=F(0)
                for a,sign in terms(i,g):
                    mm=C*lcm(d,a)
                    assert mm==lcm(m,C*a)
                    deg=F(a*a*phi(mm),phi(m))
                    assert deg.denominator==1 and deg<=a**3
                    J+=sign*fraction(mm,b)/deg
                    terms_used+=1
                assert 0<=J and F('.95')*J<=F(u,S) and J<=1
                # Average true logarithms of all divisors by pairing a and R/a.
                r=prod(primes(i)[:g])
                L=0 if not g else r.bit_length()
                v=sum(1 for a,_ in terms(i,g) if r%a==0)
                assert v==1<<g and prod(a for a,_ in terms(i,g))**2==r**v
                err=(F('6.02')*(F(1,2)+(F('5.1')+F(3*L,2))/224)+F(1,10**12))*F(phi(m),m)*v
                assert err<=F(t,q)
                states+=1
    print('main terms',states,'divisors',terms_used,'PASS')
def fieldtests():
    # r^k is the prime power at which the logarithmic derivative is evaluated.
    # Use actual roots through the cyclic-group test rather than an order gcd.
    n=hits=positive=cases=lp=0
    for r in fk.inert_primes(7,1024):
        h,g=fk.periods(r)
        for k in (1,2,3,5,7):
            w=r**k
            for C,d in product([1,3,5,7,9,15],[1,3,5,9,11,15]):
                for i,b in [(0,0),(1,3),(1,5),(1,15),(2,0),(3,3)]:
                    if not [C%3==0 and d%3,C*d%3,d%3==0,C*d%3][i]:continue
                    R=prod(primes(i))
                    if gcd(r,30*C*d*R)!=1:continue
                    m=C*d
                    cnt=0
                    for a,mu in terms(i,5):
                        m1=C*lcm(a,d)
                        if w%4!=3 or (w-1)%m1:continue
                        if b and pow(-b,(w-1)//2,r)!=1:continue
                        t=(w-1)//(a*C)
                        if pow(9,t,r)==pow(25,t,r)==1:
                            cnt+=mu;hits+=1
                    T=(w-1)//lcm(h,g)
                    exact=(w%4==3 and (w-1)%m==0 and T%C==0 and gcd(T//C,R)==1 and
                           (not b or pow(b,r//2,r)==r-1))
                    assert cnt==int(exact)
                    if k==1:
                        if C==r//2//lcm(h,g) and (r//2//C)%d==0 and (not b or pow(b,lcm(h,g),r)==r-1):
                            assert cnt==1;lp+=1
                        cases+=1
                    n+=1;positive+=cnt
    print('local tests',n,'positive',positive,'split terms',hits,'primes',cases,'exact prime contributions',lp)
    assert lp>0 and hits>positive>0
if __name__=='__main__':constants();filters();fieldtests()
