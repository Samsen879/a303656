"""Exact full-quantile mixed-tail certificate at clean s66 parameters.

No floating-point arithmetic or numerical quadrature enters the assertions.
Monotone left sums cover a finite q-range; explicit positive bounds cover
both omitted ranges. This certifies only the complete limiting mixed tail.
"""
from fractions import Fraction as F
from math import isqrt
from time import monotonic
import sys

G=10**30
ACC=10**65

def ceilq(x):return -(-x.numerator//x.denominator)
def ceildiv(n,d):return -(-n//d)

def icbrt(n):
    x=1<<((n.bit_length()+2)//3)
    while True:
        y=(2*x+n//(x*x))//3
        if y>=x:
            while (x+1)**3<=n:x+=1
            while x**3>n:x-=1
            return x
        x=y

def sqrt_lower(x):return F(isqrt(x.numerator*G**2//x.denominator),G)
def sqrt_upper(x):return sqrt_lower(x)+F(1,G)
def cube_lower(x):return F(icbrt(x.numerator*G**3//x.denominator),G)

def log_unit_box(x):
    z=(x-1)/(x+1)
    lo=2*sum((z**(2*j+1)/(2*j+1) for j in range(40)),F())
    return lo,lo+2*z**81/(81*(1-z*z))

L2,U2=log_unit_box(F(2))

def logarithm_box(x):
    x=F(x);e=x.numerator.bit_length()-x.denominator.bit_length()
    if x<F(2)**e:e-=1
    y=x/F(2)**e;lo,hi=log_unit_box(y)
    return lo+e*(L2 if e>=0 else U2),hi+e*(U2 if e>=0 else L2)

def unitlog_upper_fixed(x):
    # Positive atanh series with every operation rounded upward.
    z=ceilq(G*(x-1)/(x+1));zz=ceildiv(z*z,G)
    power=z;value=0;n=12
    for j in range(n):
        value+=ceildiv(2*power,2*j+1)
        power=ceildiv(power*zz,G)
    value+=ceildiv(2*power*G,(2*n+1)*(G-zz))
    return value

LOG2_UP=ceilq(G*U2)
def log_upper(x):
    x=F(x);e=x.numerator.bit_length()-x.denominator.bit_length()
    if x<F(2)**e:e-=1
    assert e>=0
    y=x/F(2)**e
    return F(unitlog_upper_fixed(y)+e*LOG2_UP,G)

Z=37*2**59
H3,H5=59000**2,1000**2
H=max(H3,H5)
A3,A5=F(167,500),F(49,100)
B3,B5=F(3339,10000),F(4891,10000)
RANK,INTER=F(391,100),F(12,5)
E=F(9999,10000)*Z
r0,a0,b0,alpha=F(15,37),F(297,250),F(86,125),F(7,9)
Llo,Lhi=logarithm_box(Z)
K=F(Z,Z-1)*F(10001,10000)/Llo
assert max(H3,H5)>=10**9 and min(H3,H5)>=10**6 and Llo>40

def phi_upper(x):
    assert 0<x<=F(1,35801)
    return x*(a0*log_upper(1/x)+b0)

def amplitude(q,retained=True):
    if retained:
        x3=max(F(H3),sqrt_lower((q+B3*H3**2)/A3))
        x5=max(F(H5),sqrt_lower((q+B5*H5**2)/A5))
        b=max(x3,x5)
        h=max(b,cube_lower((q/RANK)**2))
    else:
        b=sqrt_lower(q/A3)
        h=cube_lower((q/RANK)**2)
    return INTER/cube_lower((b*h)**2)

def main(bins=256):
    started=monotonic()
    assert bins>0 and bins&(bins-1)==0 and bins<=2**32
    q0,q1=2**32,2**104
    low=phi_upper(INTER/cube_lower(F(H)**4))*F(q0)/E
    acc=0
    for j in range(32,104):
        step=2**j//bins
        assert step*bins==2**j
        for k in range(bins):
            q=2**j+k*step
            probability=amplitude(F(q))
            delta=F(step)/(E+q)
            # Odd alternating polynomial is an upper bound for log(1+delta).
            weight=delta-delta**2/2+delta**3/3
            acc+=ceilq(ACC*phi_upper(probability)*weight)
    # For q>=q1, probability<=D*q^(-7/9). Use 1/(E+q)<=1/q.
    prob=amplitude(F(q1),False)
    far=prob/alpha*(a0*log_upper(1/prob)+b0+a0)
    main_term=K*r0*(low+F(acc,ACC)+far)
    # Diagonal: use full two-axis quantiles, then u3>=H3,u5>=sqrt(q/A5).
    cd=sqrt_upper(A5/(H3**2*E))
    assert cd<F(1,H3*H5)<F(1,35801)
    diagonal=K*r0*cd*((a0*log_upper(1/cd)+b0)*F(22,7)+2*a0)
    powers=F(53,10)*r0*(a0*log_upper(H3)+b0)/(H3*isqrt(Z)*Llo)
    baseline=F(9,Z)
    total=main_term+diagonal+powers+baseline
    cap=F(2880,10**18)
    print('bins_per_dyadic_shell',bins)
    print('component_ticks_1e21',[ceilq(x*10**21) for x in (main_term,diagonal,powers,baseline)])
    print('total_ceiling_1e24',ceilq(total*10**24))
    print('display_only',float(total),'elapsed_seconds',monotonic()-started)
    assert total<cap
    print('PASS: full mixed tail <2880/10^18')

if __name__=='__main__':
    main(int(sys.argv[1]) if len(sys.argv)>1 else 256)
