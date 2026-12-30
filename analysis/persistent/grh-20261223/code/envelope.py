"""Here: python3 -I -B -S code/envelope.py | cmp - code/receipts/envelope.txt"""
from fractions import Fraction as F
from functools import lru_cache
from math import ceil, isqrt
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from gapcover import primes, powup, up

# Natural powers are enclosed on the grid with denominator Q.
Q=1<<176
P=1<<32

def log2up(y):
    """Return a numerator (denominator P) for the upper log2(y/Q), y>=Q."""
    assert y>=Q
    k=y.bit_length()-Q.bit_length()
    x=up(y,1<<k)
    ans=k*P
    for i in range(31,-1,-1):
        if x>=2*Q: return ans+(2<<i)
        x=up(x*x,Q)
        if x>=2*Q:
            ans+=1<<i
            x=up(x,2)
    return ans+1


@lru_cache(None)
def roots(n):
    lo,hi=Q//n,up(Q,n)
    z=[]
    for _ in range(7):
        lo=isqrt(lo*Q); hi=isqrt(hi*Q-1)+1
        z.append((lo,hi))
    return z


def inverse(n,u):
    """Enclose n^(-u/128) for 1<=u<=64."""
    lo=hi=Q
    for b,(a,c) in enumerate(roots(n),1):
        if u & (128>>b):
            lo=lo*a//Q
            hi=up(hi*c,Q)
    return lo,hi


@lru_cache(None)
def euler_input(u):
    t=4095
    z=sum(up(inverse(n,u)[1],n) for n in range(1,t+1,2))
    z+=up(64*inverse(t,u)[1],u)
    data=[]
    for p in primes:
        l,h=inverse(p,u)
        z=up(z*(Q-l//p),Q)
        data.append((p,up(h,p)))
    assert z>=Q
    return log2up(z),data


@lru_cache(None)
def euler(w,u):
    """Upper bound for log2(Omega) rounded up on 1/4096."""
    v,terms=euler_input(u)
    total=v*((1<<w)-1)
    for p,h in terms:
        a,b=(4,3) if p<=31 else (2,1)
        z=Q+up(h*(a**w-b**w),b**w)
        total+=log2up(z)
    k=max(total-w*P,log2up(Q*18**w))+P
    return F(up(k*4096,P),4096)


def exponent(w,u,b):
    return F(1,2)-2*b-(F(1,2)-b+(1-b)*F(u,128))/w


def curve(J,w,u):
    S=F(u,128)
    t=1-(1+S)/w
    a=(1-F(1,w))/3-5*S/(6*w)
    K=euler(w,u)
    peak=a-(F(log2up(Q*128*J*(J-1)*(J+16)),P)+K/w)/J
    return peak,(peak+t/6)/(1+t)


def level(J,w,u,b):
    nu=exponent(w,u,b)
    assert nu>0
    return F(11,2)*powup(euler(w,u)/w-J*nu)/(1-powup(-nu))


# J, moment, 128 sigma, exponent in units of 1/100000
rows=[
    (352,8,40,16760),
    (384,8,38,17150),
    (416,8,36,17500),
    (448,8,36,17800),
    (480,8,34,18050),
    (512,8,34,18300),
    (576,8,32,18700),
    (640,8,30,19020),
    (704,8,28,19300),
    (768,8,28,19530),
    (896,8,26,19910),
    (1024,8,24,20200),
    (1280,8,20,20640),
    (1536,8,18,20950),
    (1792,8,16,21180),
    (2048,8,16,21360),
    (2560,9,20,21640),
    (3072,9,18,21840),
    (4096,9,16,22110),
    (6144,9,12,22420),
    (8192,9,10,22600),
    (16384,10,9,22950),
    (32768,11,9,23210),
    (65536,12,9,23410),
    (131072,12,5,23570),
    (1048576,14,3,23895),
    (8388608,17,3,24103),
]


def constants():
    # .087 follows from (2507) for C<=a. For C>a use (2508).
    assert F('1.014')*F('1.36')*(F(1,256)+F('.694')/12)<F('.087')
    assert F('.087')**5<F('.14')**6
    assert 3*F(5,6)>2
    assert (1+F(2,2**42))**2/4<F('.251')
    assert F(14,100)+F('3.54')*F('.251')+F('3.65')*F('.001')<=F('1.05')
    assert F('.694')*(F('.14')/12+F('3.65')/24)<F('.115')
    assert F('1.05')<F('.12')*16
    assert (1+F(2,2**42))**2/(2*F(7,4))<F('.30')
    assert 5*F('3.65')*F('.30')<F('5.5')
    # Check grid rounding of x^{-u/128} independent of euler_input.
    cases=0
    for n in range(1,1024,2):
        for u in (1,3,5,9,19,37,48,61,64):
            l,h=inverse(n,u)
            assert l**128*n**u<=Q**128<=h**128*n**u
            cases+=1
    print('root tests',cases,'constants PASS')
    # Compare base 2 logs against rational series for atanh (lower and upper).
    from moments import logbounds
    a,b=logbounds(2,72)
    tests=0
    for y in [Q,2*Q-1,2*Q,2*Q+1]+[Q*n//13 for n in range(13,8193,31)]:
        z=F(log2up(y),P)
        l,h=logbounds(F(y,Q),72 if abs(y-2*Q)<=1 else 32)
        assert h/a<=z and z-l/b< F(3,P)
        tests+=1
    print('log grid tests',tests,'PASS')


def profiles():
    print('J R u K4096 b_1e5 spent_1e12 peak_down_1e6 break_down_1e6')
    total=0
    lastJ=0; lastb=F(1,6)
    for J,w,u,b in [(256,8,48,0),(288,8,44,0),(320,8,42,0)]+rows:
        assert J>lastJ and 6<=w<=J.bit_length()-1 and 1<=u<=64
        lastJ=J
        K=euler(w,u)
        assert (4096*K).denominator==1
        cost=0
        if b:
            assert lastb<F(b,100000)<F(1,4)
            lastb=F(b,100000)
            cost=level(J,w,u,lastb)
            total+=cost
        peak,br=curve(J,w,u)
        print(J,w,u,int(4096*K),b,ceil(cost*10**12),int(10**6*peak),int(10**6*br))
    head=F(5*12,100*128*255)
    print('peak,steps,total x1e12',*(ceil(v*10**12) for v in (head,total,head+total)))
    assert head<=F('.000018382353') and total<=F('.000037002502')
    left=F('.000065835227')*F(7,8)-head-total
    print('after 1/8 W saved x1e12',int(left*10**12))
    assert left>F('.00000222')
    s2=F(3780219886853324,10**24)
    fresh=F('.000057489457350')+F('.000061484')+head+total
    assert F('.000061484')**2>s2
    print('direct fixed part x1e12',ceil(fresh*10**12))
    # The spare amount appears in the linear part of (2615).
    gain=F('.000192225784')-fresh
    print('gain,new direct allowance x1e12',int(gain*10**12),
          int((F('.101267939787')+gain)*10**12))
    assert gain>F('.00001786')


def small():
    # Small-window analogues using the exact two orders. Test the common
    # envelope identity and sums with three moments, with a<=X^1/4.
    from moments import fk,fac
    from math import gcd
    samples=0
    rows_seen=0
    pmax=1<<19
    pp=fk.primes_upto(pmax)
    for j in range(6,19):
        X=1<<j
        tab={}
        for p in pp:
            if p<=X or p%4!=3:continue
            if p>=2*X:break
            M=p//2
            def order(a):
                x=M
                for l in fac(M):
                    while x%l==0 and pow(a,x//l,p)==1:x//=l
                return x
            h=order(9);g=order(25)
            D=h*g//gcd(h,g); C=M//D
            if C**4>X:continue
            fs=list(fac(D))
            assert fs
            q=max(fs)
            K=F(4,3) if q<=31 else F(1)
            for l in fs:
                if l!=q:K*= F(4,3) if l<=31 else F(2)
            v=tab.setdefault(C,{})
            assert D not in v
            v[D]=K
            samples+=1
        for C,v in tab.items():
            y=F(X,C)
            assert all(y/2<=D<=y for D in v)
            l=sum(K/F(C*D) for D,K in v.items())
            n=sum(F(1,C*D) for D in v)
            for w in (6,8,11):
                m=sum(K**w/F(C*D) for D,K in v.items())
                assert l**w<=m*n**(w-1)
                rows_seen+=1
    print('local labels and moment tests',samples,rows_seen)


if __name__=='__main__':
    constants()
    profiles()
    small()
