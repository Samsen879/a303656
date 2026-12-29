"""Here: python3 -I -B -S code/gapcover.py | cmp - code/receipts/gapcover.txt"""
from fractions import Fraction as F
from functools import lru_cache
from math import isqrt, ceil, prod, gcd
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from moments import fk,logbounds

# J, 1000u, 1000v, 1000z, moment r, s with sigma=1/2^s
table=[
 (256,143,341,8,4,4),
 (288,146,340,15,4,4),
 (352,151,338,28,4,4),
 (512,157,334,55,5,4),
 (768,161,331,75,5,4),
 (1024,163,331,85,6,4),
 (2048,164,330,105,6,5),
 (4096,161,339,117,7,5),
 (8192,158,342,122,7,6),
 (16384,156,344,125,8,6),
 (32768,154,346,128,9,6),
 (65536,152,348,130,9,7)]
Q=1<<192
primes=fk.primes_upto(5000)[1:]
def up(a,b):return (a+b-1)//b

def rd(x):
    # least integer t with t >= Q sqrt(x/Q)
    return isqrt(x*Q-1)+1

def powup(x):
    # upper bound on 2**x
    f=ceil(x*65536)
    m,d=divmod(f,65536)
    y=2*Q;n=Q
    for j in range(15,-1,-1):
        y=rd(y)
        if d>>j&1:n=up(n*y,Q)
    return F(n<<max(m,0),Q<<max(-m,0))

def root(x,r):
    # upper dyadic relative rounding
    assert x>0 and r>=1
    a,b=x.numerator,x.denominator
    k=(a.bit_length()-b.bit_length())//r-96
    A=a<<max(-k*r,0);B=b<<max(k*r,0)
    l,h=0,1<<99
    assert h**r*B>=A
    while h>l+1:
        t=(l+h)//2
        if t**r*B>=A:h=t
        else:l=t
    return F(h<<max(k,0),1<<max(-k,0))

@lru_cache(None)
def fraction_power(l,s):
    x=Q//l;y=up(Q,l)
    for _ in range(s):
        x=isqrt(Q*x);y=rd(y)
    return x,y

@lru_cache(None)
def euler(r,s):
    # I^r, through squarefree convolution, with odd denominator
    b=2**r-1
    t=4095
    z=sum(up(fraction_power(n,s)[1],n)for n in range(1,t+1,2))
    z+=fraction_power(t,s)[1]<<(s-1)
    # fixed-point exponentiation for (1-x)^b below
    g=up(z**b,Q**(b-1))
    S=1<<768
    for p in primes:
        x,y=fraction_power(p,s)
        xl=x//p;xh=up(y,p)
        a,d=(4,3) if p<=31 else (2,1)
        w=S
        for _ in range(r):w=up(w*w*(Q-xl),S*Q)
        g=up(g*w*(Q*d**r+(a**r-d**r)*xh),S*Q*d**r)
    # round log2 to 1/64
    k=(g**64-1).bit_length()-192*64
    assert g>Q
    return F(k,64)

def harmonic():
    R=prod([2]+primes[:10]);c=F(153,1000)
    eta=prod(1-F(1,p)for p in [2]+primes[:10])
    assert eta<c
    S=F(0);x=100000
    for m in range(1,x+1):
        if gcd(R,m)==1:
            S+=F(up(Q,m),Q)
            if m>1:assert S<=1+c*F(693,1000)*(m.bit_length()-1)
    # Euler-summation error for tail
    assert S+F(4096,x)<=1+c*logbounds(x)[0]
    T=prod(1+F(5*p-1,3*p*(p-1)) for p in primes[:10])
    assert T<F(605,100)
    print("wheel",R,x,"Euler numerator/denominator",T.numerator,T.denominator)

def bound(row):
    J,u,v,z,r,s=row
    u,v,z=(F(t,1000)for t in (u,v,z))
    l=F(693,1000)*J
    assert J>=256 and F(14,100)<=u<=F(167,1000) and 2*u<=v
    assert v>=F(1,4)+F(3,4)*z and F(329,1000)<=v<F(36,100)
    assert z>0 and (u-z)*J>2 and v*l>30
    t=min(u,F(1,2)-2*u,F(1,2)-v)
    sigma=F(1,2**s)
    exp=euler(r,s)
    m=18**r+powup(exp+sigma*J-r)
    f=F(r-1,r)*t-sigma/r-z
    assert f>0
    R=powup(-u*J)/l+F(32,10)*powup((2*u-F(1,2))*J)
    R+=20*powup((v-F(1,2))*J)/l
    first=F(21,2)*powup(z*J)*root(m*R**(r-1),r)/(1-powup(-f))
    h=F(153,1000)*F(694,1000)*J*(1-v)
    H=1+3*h+F(3,2)*h*h+h**3/6
    ratio=(1+F(1,J))**4*powup(u+z-v)
    assert 0<ratio<1
    square=F(134,10)*F(605,100)*H*min(F(J,255),1/v)/v
    square*=powup((u+z-v)*J)/(1-ratio)
    return exp,first,square

def constants():
    l,u=logbounds(2)
    assert F(693,1000)<l<u<F(694,1000) and logbounds(320)[1]<F(33,1000)*256*l
    assert F(1403,1000)* (F(136,100)*(F(1,2)+F(1,2**17))+F(3,2)*(F(1,256)+F(1,2**26)))<1
    assert F(8885,1000)*(F(33+4*167,1000))*F(50001,100000)<F(32,10)
    assert F(8885,1000)*(2+F(33,329))*F(105,100)<20
    assert 4*(1+F(1,2**256))*(F(1,2**257)+F(35056,100000))<F(1403,1000)
    assert 4*(1+F(1,2**256))*F(2221,1000)<F(8885,1000)
    assert 256*140>35000 and 256*(250-167)>4000
    assert F(25*21*102,4*10*100)<F(134,10)
    assert F(4,3)**10<18 and 300001>50**3
    assert 94270813941<94337679105
    print('constants PASS')

def branches():
    from moments import fac,divisors
    import random
    rng=random.Random(2491)
    # Exact boundary cases in much smaller intervals, using both parameters.
    cases=[0]*4
    for j,u,v,z,r,s in table:
        xu=powup(F(u*j,1000))
        assert xu>=2**35
        for _ in range(850):
            # The small integers lo and hi stand for U,V in the divisor step.
            lo=rng.randrange(3,61);hi=rng.randrange(lo**2,lo**2+200)
            a=rng.randrange(1,hi+1,2)
            b=rng.randrange(max(a,lo+2)|1,hi*77+hi,2)
            if rng.randrange(2):
                a=rng.randrange(1,lo+1,2)
            hit=False
            for t in (a,b):
                if any(lo<d<=lo*lo for d in divisors(t)):cases[0]+=1;hit=True;break
                if any(lo*lo<l<=hi for l in fac(t)):cases[1]+=1;hit=True;break
            if hit:continue
            l=max(fac(b))
            assert a<=lo and l>hi and b//gcd(a,b)%l==0
            cases[2+(gcd(a,b)>1)]+=1
    assert all(cases)
    print('small divisor tests',*cases)
def main():
    constants()
    branches()
    harmonic()
    print('J u v z r s k64 first_up_1e12 norm_up_1e12')
    a=b=F(0)
    for row in table:
        k,x,y=bound(row)
        print(*row,int(k*64),ceil(x*10**12),ceil(root(y,2)*10**12))
        a+=x;b+=y
    assert ceil(a*10**12)<=174896193 and ceil(root(b,2)*10**12)<=95917748
    print("total up 1e12",ceil(a*10**12),ceil(root(b,2)*10**12),
          ceil((a+root(b,2))*10**12))
if __name__=='__main__':main()
