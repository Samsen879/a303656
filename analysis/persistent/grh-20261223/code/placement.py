"""Here: python3 -I -B -S code/placement.py"""
from pathlib import Path
from math import gcd,prod,lcm
from itertools import product
from fractions import Fraction as F
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from primeindex import fk,fac,divisors,logbounds,phi

def check():
    a,b=logbounds(15)
    assert 50000*a>100000 and 50001*b<150000
    assert 3*logbounds(F(3,2))[0]>1
    small=F(1,10**12)
    assert F('1.03')*(F('.13')/2+small)<F('.075')
    assert F('1.01')*(F('.02')*F('1.5')+small)<F('.031')
    assert F('1.03')*(F('.13')*F('1.5')+small)<F('.201')
    assert F('.249')-F('.031')-F('.201')-small>F('.016')
    assert F('.249')-F('.02')-F('.1326')<F('.098')
    assert min(logbounds(F(101,100))[0],logbounds(F(103,102))[0])>F('.005')+small
    assert 6*logbounds(200)[1]+3<41 and 6*logbounds(2)[1]<5
    assert F('2.024')*(1-logbounds(2)[0]-F(1,6)-F(1,20)+small)<F('.183')
    assert F('.284')-F('.183')-F('.002')-6*F('.0001')>F('.09')
    assert F('16.1')*200*3*(F(1,10**14)+F(1,10**16))/F('.009')**2<F('.0001')
    assert F(1,2)+2*F('.249')<1
    assert 100001*F(1,10**16)<F('.0001')
    print('exponents, density and losses PASS')

def gap(m):
    v=sorted(divisors(m))
    return max((F(b,a) for a,b in zip(v,v[1:])),default=F(1))
def spacing():
    n=z=0
    for r in (15,45,77,105,165,225,315,675,1155,3465,6825,7980):
        v=sorted(divisors(r))
        L=gap(r)
        for s in range(2,61):
            if s>r*L:continue
            assert gap(r*s)<=L
            n+=1
        for h in v:
            assert gap(r//h)<=L*h
            for x in sorted(divisors(r//h)):
                for y in (F(x),x-F(1,20)):
                    if y<1:continue
                    d=max(t for t in v if t<=y*h)
                    b=d//gcd(d,h)
                    assert (r//h)%b==0 and y/L<=b<=y*h
                    z+=1
    print('spacing products',n,'removals and interval checks',z)

def examples(P):
    # Small instance of exchanging a divisor of f for the smooth part of e.
    f=7*11;g=13*17;W=15;b=19
    ans=[0]*6
    handled=set();examples=[]
    for q,t in product((41,43,47,53,59,61),(23,29)):
        m=P*W*q*f*g*b
        for u in fk.primes_upto(6000):
            if u<137:continue
            e=t*u;M=m*e;p=2*M+1
            if not fk.is_inert(p):continue
            ans[0]+=1
            if fk.order(9,p)!=M or fk.order(25,p)!=M:continue
            primes=(3,5,7,11,13,17,19,q,t,u)+((P,) if P>1 else ())
            assert prod(primes)==M and len(set(primes))==len(primes)
            assert pow(3,M,p)==p-1 and pow(3,2*M,p)==1
            assert all(pow(3,2*M//s,p)!=1 for s in primes)
            assert p not in handled
            handled.add(p)
            ans[1]+=1
            z=F(m*t,m*2)
            d=max(v for v in divisors(f) if v<=z)
            D=m*t//d;C=d*u;r=D//q
            assert D*C==M and gcd(D,C)==1 and D%(W*P)==0
            assert 2*m<=D<=2*m*gap(f) and D*D>p
            assert max(fac(D))==q and D%(q*q)
            assert gap(r)<=gap(g)
            assert set(fac(C))=={d,u}
            ans[2]+=1
            for h in divisors(r):
                a=gcd(h,W);s=lcm(h,W)
                assert a*s==h*W and M%s==0
                ans[3]+=1
            # The actual bases meet the two small-power projections on the axes.
            for A in (9,25):
                for s in (3,5):assert pow(A,M//s,p)!=1
                ans[4]+=1
            if len(examples)<1:examples.append((p,q,t,u,D,C))
    ans[5]=len(handled)
    assert ans[1]==ans[2]==ans[5]>0
    print('P',P,'stages',*ans,'example',*examples,'PASS')

def count():
    checked=0
    for W in (1,15,45,225,3375):
        for t in (300,750,5000):
            a=sum(F(1,lcm(b,W)) for b in range(1,t+1))
            b=sum(F(phi(d),W*d)*sum(F(1,i) for i in range(1,t//d+1)) for d in divisors(W))
            assert a==b
            checked+=1
    print('lcm harmonic sums',checked,'PASS')
if __name__=='__main__':
    check();spacing()
    examples(1);examples(31)
    count()
