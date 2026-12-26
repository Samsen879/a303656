"""Here: python3 -I -B -S code/crossing.py"""
from pathlib import Path
from fractions import Fraction as F
from functools import lru_cache
from math import floor,ceil,gcd,prod,lcm
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from complement import S,loglo,loghi,up,down,sqrt_hi,ehi,fk
from moments import fac,divisors
from bandprice import geo
from early import ex

@lru_cache(None)
def euler(s):
    # Sixth moment of I. Only odd n. 1000 is the correction cutoff.
    z=63*loghi(1+1/(2*s))
    for l in fk.primes_upto(1000)[1:]:
        lo=0;hi=S;d=s.denominator;h=l**(d+s.numerator)
        while hi-lo>1:
            m=(lo+hi)//2
            if m**d*h<S**d:lo=m
            else:hi=m
        i=F(4,3) if l<=31 else 2
        z+=63*loghi(1-F(lo,S))+loghi(1+(i**6-1)*F(hi,S))
    return z

def bounds():
    assert ehi(1)<F('2.72')
    # P30 on log x>=30, small primes split at x^.7.
    assert 30*ex(-9)+(1+F('.45')*ex(-F(21,4)))*(1+F('1.2')/30)<F('1.05')
    assert F('.2')*21>F('2.4')
    assert (1+F('.45')*5*ex(-F(15,2)))/(1-ex(-30))<F('1.02')
    assert F('.5')+ex(-46)<F('.501')
    assert F(1,1)/F('4.4')+ex(-46)<F('.228')
    assert F(1,1)/F('2.8')+ex(-46)<F('.36')
    assert F('1.05')**2/2+F('1.05')*30*ex(-30)/2<F('.56')
    assert F('1.36')*(F('.5')+ex(-F(8,3)))+F(8,3)*ex(-F(8,3))<1
    assert loghi(F('1.6'))<F('.002')*400
    assert 9*(F('.59')+loghi(60*F('1.6')**4)/400)<6
    assert 9*(F('.622')+loghi(60)/400)<6
    assert 9*(F('.5')+loghi(60)/400)<5
    assert 9*(2+loghi(60)/400)<19
    assert F('1.451')*F('1.02')+F('5.25')*400*ex(-20)<F('1.6')
    assert F('2.05')*F('1.26')+2*ex(-F(400,12))<3 and F('1.26')**3>2
    assert F('1.32')*400>loghi(4*300**3)
    assert 6*F('1.05')*F('.228')<F('1.44')
    assert 2*F('3.4')*F('1.02')*F('1.3')/400*ex(-8)<F('.06')
    assert 13>F('12.5')*F('1.01') and 8*F('1.02')*(19+F('2.1')/400)<160
    print("elementary inequalities PASS")

def powhi(b,a):
    return ex(a*loghi(up(b)))
def pieces(j,k,S0=7,S1=9,S3=14):
    a=F(k,1000);b=F(1,6)-2*a/3
    d=F(5,6);c=F('1.6');T=F('.2435')-a/2;t=min(F('.167'),2*b-F('.01'))
    v=floor(j*loglo(2))
    assert v==floor(j*loghi(2)) and v>=400 and 115<=k<=134
    assert b*v>=30 and a<t<T<F('.2')
    assert 2*a+3*b==F('.5') and 2*a+4*b<=F('.59')
    assert b+F('.4')*a+F('.002')<=F('.138')<t
    assert 2*(a+T)<=F('.622') and 2*a+t+T>=F('.52')
    assert 2*a+t+b<=F('.49') and T/t<F('1.3') and 2*b>a
    # First crossing and one medium prime.
    h=1 if k==115 else 2
    if h==1:assert v*(b-2*a/3)>=F(16,3)
    B=2*F('1.36')*(F('3.4')*h+1+F('1.02')/(b*v))/(v*c)
    B+=6*c**2*(F('1.75')*ex(-F('.24')*b*v)+F('.36')*F('.56')/(b*v)**2)
    B+=F('1.5')*ex(-F('.01')*v)/(t*v)
    def first(gain,price,si,factors=()):
        s=F(si,100);n=len(factors)
        z=euler(s)
        if not n:
            # q<=31.  kappa*I(r) <= (4/3)^10
            assert 6*loghi(2*F(4,3)**10)<z+s*v+loglo(F('.01'))
            z+=loghi(F('1.01'))
        for y in factors:
            z+=loghi(F('1.02')/(v*s*y))
        gain-=s*(1-sum(factors))/6
        assert gain>0
        return 2**n*price*ex(z/6-v*gain)*geo(gain)
    small=first((a+b)*d-a,powhi(B,d),S0)
    def size(x):return powhi(F('1.6')/(x*v*v),d)
    few=first(t*d-F(1,12),3*size(t),S1,(t,))
    z=(2*a+F('1.076')-1)/3
    assert (2*a+4*T+F('.276')-1)/3==F(1,12) and z>=F(1,12)
    few+=first(T*d-z,3*size(T),S1,(T,))
    one=first(F('.2')*d-a,size(F('.2')),S1,(F('.2'),))
    many=first((F('.5')-a-T)*d-a,powhi(F('1.5')/(T*v),d),S3,(t,t,t))
    many+=first(T*d-a,size(T),S3,(t,t,t))
    r=F(5,12)-2*a-F('.02')
    big=13*F(v*v,v-1)*powhi(F(160,v),F(2,3))*ex(F(83,3)-r*v)*geo(r-F(4,3*v))
    return small,few,one,many,big

table=[(j,115,7,9,14) for j in (580,600,640,680,720,760,800,900,960,1024,1280)]
table+=[(960,118,7,9,13),(1024,120,6,8,12),(1152,122,6,8,11),(1280,124,6,7,10),
        (1536,126,5,7,9),(1792,128,5,6,8),(2048,130,5,5,7),(2560,132,4,5,6),(3072,134,4,4,5)]

caps=[51279,38028,20312,11078,6161,3563,2056,573,275,132,8,1120,1678,1714,2251,1671,1940,3589,3789,9746]

def display():
    assert len(table)==len(caps)
    for row,cap in zip(table,caps):
        z=pieces(*row);v=sqrt_hi(sum(z[:4]))+sqrt_hi(z[-1])
        assert v<F(cap,10**6)
        print(*row, *('%.4g'%float(sqrt_hi(x)) for x in z), 'N',float(v),ceil(v*10**6),flush=True)

def sample():
    from random import Random
    from collections import Counter
    rng=Random(118843)
    kinds=Counter()
    def check(u,items,L):
        v=1
        for j,l in enumerate(sorted(items,reverse=True)):
            if l>=L:continue
            prev=v;v*=l;g=gcd(u,v)
            assert prev**3<L**3*gcd(u,prev)
            if v**3<L**3*g:continue
            assert v**3<=L**6*g
            if v**75>L**132*g**25:
                assert g==1 and v==max(i for i in items if i<L)*l and l**25>L**19
                kinds["edge"]+=1
            elif g>1:kinds["common"]+=1
            else:kinds["small"]+=1
            return
        kinds["no"]+=1
    for L in (12,23,37,91,147,211):
        P=fk.primes_upto(L-1)[1:]
        for _ in range(2500):
            tags=[rng.choice(P) for _ in range(rng.randrange(1,9))]
            u=rng.choice(tags+[1])*rng.randrange(1,100,2)
            check(u,tags,L)
    def I(m):return prod(F(4,3) if p<=31 else F(2) for p in fac(m))
    prizes=0
    for p in fk.inert_primes(11,2**18):
        h,g=fk.periods(p);M=p//2;D=lcm(h,g);q=max(fac(D))
        r=D//q**fac(D)[q]
        u=M//max(h,g);B=M//min(h,g)
        items=[l for l,e in fac(B).items() for _ in range(e)]
        check(u,items,11)
        if q>31:
            assert 2*I(r)<=I(M)
        else:assert F(4,3)*I(r)<=F(4,3)**10
        exs=[l for l in items if l>max(31,u)]
        for k in range(1,len(exs)+1):
            block=prod(exs[:k])
            assert D%block==0 and q>=max(exs[:k])
            assert I(r)<=2**(k-1)*I(M//block)
            prizes+=1
    assert min(kinds.values())>100 and len(kinds)==4 and prizes>100
    print('greedy',sorted(kinds.items()),'high-prime products',prizes)
if __name__=="__main__":
    bounds();sample()
    display()
