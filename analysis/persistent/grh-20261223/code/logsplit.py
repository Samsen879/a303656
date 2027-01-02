"""Here: python3 -I -B -S code/logsplit.py"""
from fractions import Fraction as F
from pathlib import Path
from itertools import product
from math import isqrt,ceil,floor,log,pi,atan,sqrt
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from complement import loglo,loghi,sqrt_hi
from split import phi,divisors,fk,root
a=F(126,125)
l=F(72,25);h=F(251)
c=F(214,125)
def arct(z,n):return sum((-1)**i*z**(2*i+1)/(2*i+1) for i in range(n))
def bounds():
    for n in (12,13):
        v=4*(arct(F(1,2),n)+arct(F(1,3),n))
        assert F('3.14')<v<F(22,7)
    assert F(11,7)-arct(F(1,9),2)<9/(1+F(9,4)**2)
    assert h>81*l and (9*l/4)**2+F(1,4)>6**2 and (4*h/9)**2+F(1,4)<112**2
    assert loghi(F(113,6))+F(1,6)+F(1,5)<loglo(32)
    x=root(2*a)[1]
    y,z=root(1/a)
    r,t=root(2)
    D=loglo(a)
    assert (x+1)/r<c
    assert (1+z)/D<h
    assert 4*(x-1)*(1-y)/(D*r)<c/l
    # Convert each endpoint in (1148) to the Poisson kernel (1147).
    r=F(9,4)
    left=9*l/(r*l)
    right=(9*h/r**2)/(h/r)
    assert left==right==4
    assert F(2,1)*9*l/(2*r*l)==left and F(2,1)*(9*h/r**2)/(2*h/r)==right
    B=c/F('3.14')*(left+right+loghi(h/(81*l)))
    assert B<F('4.402') and B*t<F('6.225')
    M=(2*a-1)*(1-1/a)/(2*D)
    N=loghi(2*a)/2
    assert M<F('.506') and N<F('.35056')
    assert F('.506')+F('6.225')/240+F(1,2**21)<F('.5322')
    assert (F('.35056')+F('4.402')/240+F(1,2**21))*(1+F(1,2**20-1))<F('.3691')
    print('directed 1e-10',*[ceil(v*10**10) for v in (M,N,B*t,B)])
def grid():
    # Extra floating smoke test only. All constants in the proof use bounds() above.
    L=float(l);H=float(h);A=9*L;B=H/9
    M=1
    for i in range(-12000,20001):
        v=10**(i/2000)
        low=A/(v*v+(9*L/4)**2)
        high=(16*H/9)/(v*v+(4*H/9)**2)
        q=(low+high+(atan(B/v)-atan(A/v))/v)*2/pi
        M=min(M,q/min(1/L,1/v,H/(v*v)))
        assert q>=min(1/L,1/v,H/(v*v))*(1-1e-12)
    print('sample comparison',32001,'PASS')
def direct():
    primes=[(p,p//2,*fk.periods(p)) for p in fk.inert_primes(7,2**17)]
    count=0;labs=0
    # Upper log for costs, lower root/log and c>=1 on the proposed bound.
    for m in (1,3,5,7,9,11,13,15,21,25,27,33,35,45,63,105):
        for u,v in product(divisors(m),repeat=2):
            d=u*v*phi(m)
            pp=[p for p,t,H,G in primes if t%m==0 and t//H%u==0 and t//G%v==0]
            for X in [F(2),F(3),F(7,2),F(7),F(11,2)]+[F(1<<j) for j in range(2,17)]:
                pos=[p for p in pp if X<p<=2*X]
                labs+=len(pos)
                s=F(7,10)*int(2*X).bit_length()
                R=root(X)[0]*loglo(64*d)
                assert len(pos)*s<=F(1,2*d)+F('.506')*X/d+F('6.225')*R
                # Round each summand to avoid a product of all prime denominators.
                t=sum((10**15+p-1)//p for p in pos)
                assert F(t,10**15)*X*s<=F(1,2*d)+F('.35056')*X/d+F('4.402')*R
                count+=1
    print('real inert with multiplicity',labs,'window tests',count,'PASS')
if __name__=='__main__':bounds();grid();direct()
