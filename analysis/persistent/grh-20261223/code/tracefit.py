"""Here: python3 -I -B -S code/tracefit.py | cmp - code/receipts/tracefit.txt"""
from fractions import Fraction as F
from math import fsum,sin,cos,pi,comb,factorial
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from layers import scale
from rays import ds,mu
from moments import logbounds,expbounds

def constants():
    for j in range(4):
        # Twice the bounds on [0,1] and the integral from 1 upwards.
        a=F(2**(j+1),3)
        b=sum(F(comb(j,i)*(1+2**i)*factorial(j-i+1),3) for i in range(j+1))
        assert 2*(a+b)<=128
    d=2**40;x=F(100,d);y=F(7500,d)
    assert 16*(x+y)<1
    assert 128*((x+y)/2+(x*x+x*y)/4)<F(2**20,d)
    assert 2**20/d<.5
    assert logbounds(2)[0]>F('.693')
    assert expbounds(1)[1]<3 and expbounds(1)[0]>F(27,10)
    # H involves at most one exceptional prime. Evaluate maximum of 3(u+2)^3 exp(-u/2).
    assert 3*6**3*F(10,27)**2<90
    assert 12*3*6**3*F(10,27)**2<4096
    for k in range(20,1025):
        L=2**k
        assert L>24*k
        assert L>4*(4*k+12)
        assert L>1024+10*k
        if k>=80:
            assert 4096*100*(2**((k+3)//4))<L
            assert L>=2000
            assert F(23,100)/F(44,7)-F(1,1000)>F(1,40)
            assert 2*4096*2**((k+3)//4)<L
            assert 3*L+5000+L//2<5*L
    for a in range(1,200):
        assert (a+1)**4<=16*3**a
    print('kernel, contraction, degree and density constants PASS')

def discrepancy(N,j,alpha,freq):
    # Period-one analogue of the correction. It also works in small numerical cases.
    K=2*j
    c=[0.0]*K
    modes=range(1,K)
    old=0
    for k in range(31):
        assert sum(2*pi*v*abs(c[v]) for v in modes)<N*(1-abs(alpha))
        def V(t):
            return N*(t+alpha*sin(2*pi*freq*t)/(2*pi*freq))+fsum(c[v]*sin(2*pi*v*t) for v in modes)
        pts=[]
        for m in range(N):
            a=0.;b=1.
            for _ in range(62):
                t=(a+b)/2
                if V(t)<m+.5:a=t
                else:b=t
            pts.append(b)
        z=[0.]+[fsum(cos(2*pi*v*t) for t in pts)-(N*alpha/2 if v==freq else 0) for v in modes]
        assert max(abs(fsum(sin(2*pi*v*t) for t in pts)) for v in modes)<5e-11
        err=max(map(abs,z[:j+1]))
        if k==0:old=err
        if err<1e-11 and k>=2:break
        c=[0.]+[min(1,(K-v)/j)*(c[v]-z[v]/(pi*v)) for v in modes]
    assert err<1e-10
    return k,old,err

def compat():
    count=0;layers=0
    # Identity with arbitrary frequency data. Artificial frequencies 0,...,55.
    for t in (1,3,5,9,15):
        for z in range(56):
            def band(m):return max(2,m.bit_length()*3)
            def kernel(m):return max(0,min(F(1),2-F(z,band(m))))
            def divisors(m):return [y for y in ds(m) if y%t==0]
            def shift(m):return F(10*scale(m,t)) if m<7 and z==0 else 0
            def residual(m):
                if m>15 and z<=band(m):return 0
                return F(((z+1)*(m+2)%19)-9,50)
            def target(m):return F(1+m*(z+1)**2,13)
            def adjust(m):
                if m<=15:return 0
                return kernel(m)*sum(shift(y)+residual(y) for y in divisors(m) if y<m)
            values={}
            for m in range(t,600,2*t):
                values[m]=shift(m)+residual(m)+sum(mu(m//y)*(target(y)-adjust(y)) for y in divisors(m))
                layers+=1
                if m>15 and z<=band(m):
                    assert sum(values[y] for y in divisors(m))==target(m)
                    count+=1
    print('layers, retained frequency matches',layers,count,'PASS')

def main():
    constants()
    compat()
    for N,j,a,f in [(15,3,.44,3),(25,4,.38,4),(32,6,.35,4),(45,6,.5,6),(72,7,.29,6)]:
        i,x,y=discrepancy(N,j,a,f)
        assert x>1e-7
        print('periodic check',N,j,f,'initial >1e-7',int(x>1e-7),'final <1e-10',int(y<1e-10))
if __name__=='__main__':main()
