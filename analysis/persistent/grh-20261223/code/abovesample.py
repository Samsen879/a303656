"""Here: python3 -I -B -S code/abovesample.py | cmp - code/receipts/abovesample.txt"""
from collections import Counter
from fractions import Fraction as F
from functools import cache
from math import ceil,gcd,prod,isqrt
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from earlycaps import fk,I,divisors
from moments import fac,logbounds

@cache
def primes(e):
    return [p for p,k in sorted(fac(e).items())for _ in range(k)]

def step(e,y):
    v=1
    for t in primes(e):
        v*=t
        if v>y:return v
    raise ValueError('no crossing')

def xi(e,y):
    a=step(e,y);b=e//a
    if gcd(a,b)!=1 or any(k>1 for k in fac(b).values()):return F(0)
    return 4*I(a)*prod((I(t)-1 for t in fac(b)),start=F(1))

def compare(D,y):
    first=step(D,y)
    h=max(isqrt(D*y),first)
    weight=sum(xi(e,y)for e in divisors(D)if y<e<=h)
    assert weight>=I(D)
    return weight/I(D)

def integer_checks():
    c=Counter()
    low=(5,0,0)
    for D in range(3,16384,2):
        for y in divisors(D):
            if y==D:continue
            c['thresholds']+=1
            if step(D,y)**2>D*y:c['needs_t0']+=1
            low=min(low,(compare(D,y),D,y))
    print('odd <=16383',*sorted(c.items()),'minimum ratio, D, y',*low)
    # Tight case with four large distinct prime divisors.
    for D in (37*41*43*47*53*59,3**3*37*41*43*47*53,41**2*43**2*47*53):
        for y in divisors(D):
            if y<D:low=min(low,(compare(D,y),D,y))
    print('incl larger primes',*low)
    k=n=0
    for p in fk.inert_primes(10000001,10500000):
        n+=1;h,g=fk.periods(p);M=p//2;C=gcd(M//h,M//g)
        if C**6<=1<<23:continue
        D=M//C
        for y in sorted(set([1,37,64,D//3,D//7,D-1])):
            if 0<y<D:
                assert compare(D,y)>=1;k+=1
    print('fibrekit sample',n,k)

Z=1<<60
@cache
def logt(x):
    # Bound log(x) via log(b/2^80)+k log 2 on the leading 81 bits.
    k=x.bit_length()-1
    b=(x<<80)>>k
    return int(Z*(logbounds(F(b,1<<80),24)[0]+k*logbounds(2,24)[0])),\
           ceil(Z*(logbounds(F(b+1,1<<80),24)[1]+k*logbounds(2,24)[1]))

def walk(j,pr,quarter):
    # Synthetic n'=product of known prime powers, m0=P an odd integer.
    X=1<<j
    w=(1<<(j//2))*32
    n=1;factors=[]
    for i,t in enumerate(pr):
        e=0
        goal=w**(i+1)
        while (n*t)**len(pr)<=goal:n*=t;e+=1
        factors.append((t,e))
    P=quarter*X//(4*n)
    if P%2==0:P-=1
    assert X<2*P*n<=2*X and X<20000*P*P and P*P<X*j
    # Y=X*j/P^2, H=2^54*j^7*X^(5/6)/P.
    def small(f):return f*P**2<=X*j
    def fits(f):return (f*P)**6<=(1<<(54*6))*j**42*X**5
    def stepfits(s):return (s*j)**6*X<=(1<<(54*6))*j**42*P**6
    assert small(1) and not small(n) and all(stepfits(t)for t,_ in factors)
    power=any(not stepfits(t**e) for t,e in factors)
    count=Counter()
    lX,hX=logt(2)
    @cache
    def tree(f):
        if not small(f):return (Z,Z)if fits(f)else (0,0)
        x,y=logt(P*f);lower=j*lX-y;upper=j*hX-x
        assert 0<lower<upper
        a=b=0;rem=n//f
        for t,e in factors:
            r=rem
            d=f
            lo,hi=logt(t)
            while r%t==0:
                r//=t;d*=t
                x,y=tree(d);a+=lo*x//upper;b+=(hi*y+lower-1)//lower
                count['edges']+=1
                if not fits(d):count['miss']+=1
        assert a<=min(Z,b)
        return a,min(Z,b) # exact sum of outgoing weights is at most one
    a,b=tree(1)
    assert 12*a>=Z and b<=Z and b-a<1<<34,(j,n,P,a,b,Z)
    assert bool(count['miss'])<=power
    print(j,len(pr),quarter,int(power),tree.cache_info().misses,count['edges'],count['miss'],a*10**8//Z,ceil(F(b*10**8,Z)))

if __name__=='__main__':
    integer_checks()
    print('j primes quarters large-power nodes edges missed bounds*1e8 before x12')
    for j in (256,1024,2048,4096):
        for pr in ((3,),(3,5),(3,5,7),(3,5,7,11)):
            for r in [3,4]:walk(j,pr,r)
