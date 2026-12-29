"""Here: python3 -I -B -S code/axismass.py | cmp - code/receipts/axismass.txt"""
from math import isqrt,gcd,lcm,prod
from fractions import Fraction as F
from collections import defaultdict
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from liftpower import fk,ds

def cube(z):
    a,b=0,1
    while b**3*z.denominator<z.numerator:b*=2
    while a+1<b:
        c=(a+b)//2
        if c**3*z.denominator<z.numerator:a=c
        else:b=c
    return b

def series(t,b):
    z=F(1,t)
    return z/(1-z)+3*b*z/(1-z)**2+3*b*b*z*(1+z)/(1-z)**3+b**3*z*(1+4*z+z*z)/(1-z)**4

def local(p):
    N=10000
    w=F(isqrt(p*N*N),N)
    L=series(p,2)-F(27,p)
    D=1+(1+4/(5*(w-1)))**3*series(p,F(2,3))
    e=F(cube(D*N**3),N)
    B=1+max(F(0),(F(3,2)+6/w)**3-4)/p+(F(1,2)+2/(w-1))**3*L
    E=1+max(F(0),F(15,2)*F(126,100)*e-10)/p+e*L
    return B,E

def product():
    D=10**18;B=E=D
    def up(t):
        return -(-t.numerator//t.denominator)
    for p in fk.primes_upto(65536):
        if p<3:continue
        b,e=local(p)
        B=up(B*b);E=up(E*e)
    print("small Euler factors B,E scaled",B,E,"/",D,"ceil bits",((B-1)//D).bit_length(),((E-1)//D).bit_length())

    assert B<D*2**38 and E<D*2**22
    assert F(126,100)**3>=2
    # v>=2, ratio in the tail of L is at most 343/(125*p)
    P=65536
    assert (F(3,2)+F(6,256))**3<4 and F(1,2)+F(2,255)<1
    assert 125/(1-F(343,125*P))<130
    assert (1+F(4,5*255))**3*5/(P-3)<F(1,100)
    assert F(15,2)*F(126,100)*F(101,100)<10 and F(260,P)<F(1,2)
    # Geometric sum over b, Schur constant, total budget
    assert F(7,10)**3>F(1,3)
    assert 6**2*(1+1/(1-F(7,10)))**3 < 16**3
    assert (F(4,3)*F(25*16**2*4*10000,69**2))**3*6**2 < 2**54
    assert (F(513,512)**4)**4<F(7,8)**4*2
    assert F(3,2**35*511)+F(8*2**5*512**4,2**128)<F(1,2**42)
    assert F(".000001096261885")+F(2,2**34)+F(1,2**40)+F(1,2**42)<F(".0000011")

def omega(n):
    return len(fk.factorize(n))
def tau(n):
    return prod(e+1 for e in fk.factorize(n).values())
def I(n):
    return prod((F(4,3) if p<=31 else F(2)) for p in fk.factorize(n))
def H(x,r):
    assert r%x==0
    w=F(1)
    for p,e in fk.factorize(r).items():
        u=fk.factorize(x).get(p,0)
        t=F(isqrt(10**8*p),10**4)
        w*=F(1,2)+2*u+2*sum(t**(-j) for j in range(1,e-u+1))
    return w

def rows():
    n=cnt=tests=0
    for R in (1,4,11,32,85,168,270):
        rs=list(range(R|1,2*R,2));L=1+(2*R).bit_length()
        lab={r:F(8**omega(r),I(r)) for r in rs}
        for r in rs:
            sums=defaultdict(F)
            for t in rs:
                d=gcd(r,t)
                sums[d]+=d*I(lcm(r,t))*lab[t]/lab[r]
            n+=1;u=0
            for x in ds(r):
                for w in ds(x):
                    if gcd(x//w,r//x)==1:u+=1
                cnt+=1
                a=F(0)
                for d,v in sums.items():
                    x0=gcd(x,d)
                    a+=v*F(10**4,isqrt(10**8*(d//x0)))
                    tests+=1
                b=2*R*L**7*H(x,r)
                assert a<=b
                exact=I(r)**2/F(8**omega(r))*sum(
                    F(8**omega(d),I(d))*F(10**4,isqrt(10**8*(d//gcd(x,d)))) for d in ds(r))
                assert exact <= H(x,r)
            assert u==tau(r*r)
    print('r, x, gcd rows',n,cnt,tests)

def actual():
    short=defaultdict(int);high=defaultdict(int);flow=defaultdict(lambda:defaultdict(F))
    n=miss=small=zero=0;sample=[]
    for p in fk.primes_upto(360000):
        if p%4!=3 or p<=5:continue
        h,g=fk.periods(p);D=lcm(h,g);w=gcd(h,g)
        k=D//w;C=(p-1)//(2*D);q=max(fk.factorize(D));a=fk.factorize(D)[q]
        Q=q**a;r=D//Q
        if Q<r:continue
        n+=1
        b=fk.factorize(k).get(q,0);U=q**b
        A,G=(h,g) if h%Q==0 else (g,h)
        miss+=b>0
        x=A//Q;z=r//x;s=D//G;xi=s//U
        assert A==Q*x and G*s==D and z*x==r and x%xi==0
        assert k==s*z and gcd(z,xi)==1 and s%U==0
        assert (Q//U)**6*k**4>=D**2*(k//U)**3
        for d in ds(r):
            assert gcd(w,d)<=gcd(x,d)
            assert z*gcd(x,d)>=d
            zero+=1
        if C**3*k*k<D:small+=1
        elif b and h*g<=300000 and len(sample)<20:sample.append((p,h,g,w,k,r))
        # Crude lower log, the integer floor of log2(p) times 69/100.
        m=69*(p.bit_length()-1)
        high[Q,x]+=m;short[Q,r,s]+=m
        flow[Q,r,x,xi][b]+=F(m,100*D)
    for (Q,x),A in high.items():assert A<=600*Q*x
    for (Q,r,s),A in short.items():assert A*s<=600*Q*r
    for (Q,r,x,xi),vals in flow.items():
        q=max(fk.factorize(Q));T=sum(vals.values())
        h=sum(F(cube((q**b*xi)**2*10**12),10**4)*v for b,v in vals.items())
        assert h**3<=16**3*T
    print('positions, missing, small C, zero projections, high, short, rows',n,miss,small,zero,len(high),len(short),len(flow))
    from pairdegrees import local as testlocal
    assert sample;testlocal(sample)

def thresholds():
    def up(f):
        return -(-f.numerator//f.denominator)
    for j in [12,16,20,24,32,64,128]:
        L=2**j;f=F(4,3)+F(124+22*j,L)
        print('ceil millionths',j,*(up(10**6*f/(2-F(1,a))) for a in (3,4,5,6,8,16,32)))
    for a in range(3,5001):
        f=F(4*a,6*a-3)
        assert f*(2-F(1,a))==F(4,3) and f<=F(4,5)
    print('PASS')
if __name__=="__main__":
    product();rows();actual();thresholds()
