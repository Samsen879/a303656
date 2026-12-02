"""Separate exact arithmetic checks for the three Wave 337 research branches."""
from collections import Counter
from fractions import Fraction
from itertools import product
from math import floor, gcd, isqrt, lcm
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parent


def windows():
    for d, e in product(range(1, 34), repeat=2):
        L = lcm(d, e)
        values = Counter((a*(L//d)-b*(L//e)) % L for a,b in product(range(d),range(e)))
        assert len(values) == L and set(values.values()) == {gcd(d,e)}
        for a,b in product(range(d),range(e)):
            if gcd(a,d)==gcd(b,e)==1:
                assert ((a*(L//d)-b*(L//e)) % L == 0) == (a*e == b*d)
    for numerator in range(180, 380):
        X = Fraction(numerator,16)
        N = floor(2*X)-floor(X)
        assert abs(N-X)<=Fraction(1,2)
        for s in (0, 1, 2, 28, 28, 52):
            assert floor(2*X-s)-floor(X-s)==N
    exponent,d,t,m,P = 158000000,20000000,15230000,25820,118044000
    assert 120007+P<exponent
    assert m+d<exponent//2
    assert exponent//1600-3*m-400==20890
    R=max(2+t-d,32+2*t-exponent)
    rho=(R+2)//2
    raw=(26+m+d+t-exponent//2,71+rho,25+m+2*(d+t)-exponent,42+rho)
    signed=(48520+9-60000,48520+5-exponent//2,
            48520+9+58+60000+(P-exponent+1)//2,48520+2+P+d+t-exponent,48520+1+rho)
    assert raw==(-43744154,-2384927,-87514155,-2384956)
    assert signed==(-11471,-78951475,-19869413,-4677478,-2336477)
    ell_guard=Fraction(2**26,(Fraction(621,1000)*Fraction(99,100)*Fraction(693147,10**6)))
    assert floor(ell_guard)+1==157480848
    c=Fraction(99*693147*exponent,10**8)
    assert c>2**26 and c*Fraction(621,1000)>2**26
    assert (1+Fraction(20*37**2,9*2**26))*(32+Fraction(240,2**26))*Fraction(50,27)/Fraction(157,50)**2<7
    rows=(49525385103374710,1630330358738954,37951042359033602,300123035367681250,1)
    assert sum(rows)==389229793188828517
    signed_charge=isqrt(16*sum(rows)*10**18//4503**2)+2
    assert signed_charge==554193058944644
    print("denominator fibers, true endpoints, transfer exponents and signed charge",rho,raw,signed,signed_charge)


def clocks():
    p,q=199,6367
    S=lcm(4760034221002200000,99)
    J=13*S
    j,n=99+67*J,35110960+70*S
    j_stride,n_stride=p*q*J,q*S
    coarse=n+475*p*S
    assert (j,n,coarse)==(136817663614266234600099,10995679050515117110960,14859089425478202632110960)
    assert (coarse-n)%S==0 and (coarse-n)%n_stride!=0

    def target(j,n,m):
        def mul(x,y):
            return ((x[0]*y[0]+10*x[1]*y[1])%(5*m),(x[0]*y[1]+x[1]*y[0])%(5*m))
        def power(x,a):
            y=(1,0)
            while a:
                if a%2:
                    y=mul(y,x)
                x=mul(x,x)
                a//=2
            return y
        a,f=mul(power((7969,2520),j),power((39480499,12484830),n))
        b,rest=divmod(f,5)
        assert not rest
        d=(a*a-250*b*b)%m
        assert d==pow(31,2*j,m)
        H=100*b*b+18*d
        u=a*b+145136801226917022041956472894336429954*d
        return (100*b**4+36*d*b*b+5*d*d)%m,(11*u*u+2*H*u-16*d*d)%m

    for prime in (p,q):
        assert all(prime%d for d in range(2,isqrt(prime)+1))
        assert pow(11,(prime-1)//2,prime)==prime-1
    for step in (0,1,199,200):
        value,_=target(j,n+n_stride*step,p*p)
        assert value==150*p*step%(p*p)
    assert all(target(j,n+n_stride*step,q)[0]!=0 for step in range(1,p))
    assert target(j,n,q*q)[0]%q==0 and target(j,n,q*q)[0]!=0
    assert target(j,coarse,p**3)[0]==182*p*p and target(j,coarse,q**3)[0]==687*q*q
    assert target(j,coarse,128)[1]==36 and target(j,coarse,3125)[1]==1846
    assert all(target(j,coarse,m)[0]%m for m in (11,23,47))
    print("literal H91 coarse address and valuations",j,coarse,(2,2),182,687)


def d13():
    fixture=json.loads((ROOT/"fixtures-d13.json").read_text())
    N,g,H,A,sigma,F,EL,EU=(int(fixture[k],16) for k in ("N","g","H","A","sigma","F","EL","EU"))
    s=769
    rows={(i,j):(a,b,n) for s0,i,j,side,a,b,n in fixture["rows"] if s0==s and side==1}
    assert len(rows)==4

    def reads(ell,m):
        e=F*s*ell%m
        trace=(g*N*pow(e,-1,m)-13*H*e)%m
        return (sigma-trace*trace)%m,(sigma+52*A-trace*trace)%m

    def admissible(p):
        sq={i*i%p for i in range(1,p)}
        return [r for r in range(1,p) if set(reads(r,p))<=sq]
    pools={p:admissible(p) for p in (11,41,61,19)}
    assert pools[61]==[1,2,8,16,22,27,34,39,45,53,59,60]
    assert pools[19]==[1,2,4,5,6,8,9,10,11,13,14,15,17,18]
    assert len(pools[11])*len(pools[41])*len(pools[61])==960

    def offsets(a,b,primes):
        M=lcm(*primes)
        results=[]
        for targets in product(*(pools[p] for p in primes)):
            addr=sum(r*(M//p)*pow(M//p,-1,p) for r,p in zip(targets,primes))%M
            results.append((addr-a)*pow(b,-1,M)%M)
        return results,M

    def simple(a,b,n,primes):
        starts,M=offsets(a,b,primes)
        return sum((n+M-1-r)//M for r in starts)

    # Intersect the exact p-adic cylinders with the literal progression.
    # Stop at singleton addresses and evaluate their integer numerator directly.
    sq17={r*r%17 for r in range(1,17)}
    def valid_integer(x):
        assert x>0
        v=0
        while x%17==0:
            x//=17
            v+=1
        return v%2==0 and x%17 in sq17
    def count17(a,b,n,primes):
        starts,M=offsets(a,b,primes)
        max_n=max((n+M-1-r)//M for r in starts)
        good=[]
        leaves=[]
        def explore(r,m):
            if m>max_n:
                leaves.append((r,m))
                return
            for digit in range(17):
                h=r+m*digit
                left,_=reads(h,17*m)
                assert left%m==0
                v=left//m
                if not v:
                    explore(h,17*m)
                elif (len_of_power[m]%2)==0 and v in sq17:
                    good.append((h,17*m))
        len_of_power={17**j:j for j in range(20)}
        for h in range(1,17):
            left,right=reads(h,17)
            if right not in sq17:
                continue
            if left in sq17:
                good.append((h,17))
            elif not left:
                explore(h,17)
        result=0
        for r in starts:
            origin,step=a+b*r,b*M
            count=(n+M-1-r)//M
            for h,m in good:
                i=(h-origin)*pow(step,-1,m)%m
                result+=(count+m-1-i)//m
            for h,m in leaves:
                i=(h-origin)*pow(step,-1,m)%m
                if i<count:
                    e=F*s*(origin+step*i)
                    assert EL<=e<=EU
                    result+=valid_integer(sigma*e**2-(g*N-13*H*e**2)**2)
        return result
    out={}
    for key,(a,b,n) in sorted(rows.items()):
        i,j=key
        e0,e1=F*s*a,F*s*(a+b*(n-1))
        assert EL<=e0<=e1<=EU
        tested=simple(a,b,n,(11,41,61))
        if i==32:
            assert b%17==0 and set(reads(a,17))<=sq17
            ledger=simple(a,b,n,(11,41,19))
            joint=simple(a,b,n,(11,41,19,61))
        else:
            assert b%19==0 and a%19 in pools[19]
            ledger=count17(a,b,n,(11,41))
            joint=count17(a,b,n,(11,41,61))
        out[key]=tested,ledger,joint
    assert out=={(32,2):(2950388025,11051014722,2173970136),
                 (32,3):(327820884,1227890522,241552220),
                 (33,2):(2639820847,4780002405,940328338),
                 (33,3):(293313428,531111362,104480943)}
    for ell,digit in ((525759902091904897,2),(526391039606901697,6)):
        e=F*s*ell
        num=sigma*e**2-(g*N-13*H*e**2)**2
        assert EL<=e<=EU and num>0 and divmod(num,17**8)[1]==0 and num//17**8%17==digit
        assert gcd(ell,int(fixture["residuals"]["33"],16))==1
    assert 1142760433396-sum(r[1] for k,r in out.items() if k[0]==33)==1137449319629
    assert 1137449319629-sum(r[1] for k,r in out.items() if k[0]==32)==1125170414385
    print("D13 tested, original ledger, joint counts by block and phase",out)


if __name__=="__main__":
    windows()
    clocks()
    d13()
