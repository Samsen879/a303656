"""Here: python3 -I -B -S code/transferbit.py
Short divisors of a smooth order, log transfer with all square powers counted.
"""
import sys
from pathlib import Path
from math import ceil,prod
from fractions import Fraction as F
from functools import lru_cache
sys.path.insert(0,str(Path(__file__).resolve().parent))
import edgeweight as ew
from edgeweight import S,top,fk
from complement import loglo,loghi
V1=F(693148,1000000)
V0=F(693147,1000000)
def constants():
    assert V0<loglo(2)<loghi(2)<V1 and V0*288>199
    # (1144) to prime harmonic masses
    assert loghi(960)<F(69,10) and loghi(F(960,199))<F(16,10)
    s=1+F(1,2**285)
    assert s*(F('.35056')+F(1,2**280))<F('.3691')*F('.95')
    assert s*F('2.221')*(F('.5')+F('1.6')/199)<F('.3691')*F('3.1')
    assert s*F('2.221')*(F(4,3)+F('6.9')/199)<F('3.05')
    assert 22**4<2**18 and F(18,512)+(2+F('.9')/22)/V0<3
    P=fk.primes_upto(2**16)[1:]
    A=[(1,F(1))]
    for p in P[:10]:
        A.extend([(v*p,q/(3*(p-1))) for v,q in A])
    d0=sum(w*max(0,F((v**8).bit_length(),4)-20) for v,w in A)
    assert d0<F('.006') and P[9]==31
    n=2**16
    y=sum(ceil(F((p**64).bit_length()*4 if p<=31 else (p**64).bit_length()*6,192*(p-1)**2)*10**14) for p in P)/F(10**14)
    # All integers beyond n: log(k)/(k-1)^2, use (k/(k-1))^2.
    y+=2*F(n+1,n)**2*(16+1/V0)/n
    assert y<F('1.06') and y+F('4.1')*d0<F('1.09')
    assert prod(1-F(2,3*p) for p in P[:10])/2+F(5,3)**10/2**15<F('.24')
    assert F('3.05')*3*F('.24')/F('.3691')<6
    assert prod(p for p in P if p<=53)*54<2**72 and 55**4>2**23
    assert 2**36>2**16 and 1414214**2>2*10**12
    print('small factors, power sum x1e10',ceil(d0*10**10),ceil(y*10**10))

class Upper:
    def __init__(self,T):
        self.T=T
    @lru_cache(maxsize=2**16)
    def error(self,i,b,u):
        # Integral of 2^(ceil(log d)-u) on the upper tail, multiplied by S.
        # Cache prefix sums of 2^k tail(k). Floor the starting threshold separately.
        z=self.T[b][i]
        return sum(z[k]<<k for k in range(min(u,ew.last+1)))+z[-1]*max(0,2**u-2**(ew.last+1))
    def coef(self,i,b,t,u,K):
        assert 0<b<=512 and 0<=t<=u
        x=self.T[b][i][min(t,ew.last)]
        if K>=60:return x
        # d>2^t except when t=0, where d=1 may also occur.
        z=(x<<t)+self.error(i,b,u)-self.error(i,b,t)
        return top(19*x*K+62*top(z,2**u),20*K)
    def bill(self,H0,H1,u,B,K=60,i=0,show=False):
        # H0 <= log2(X/C) <= H1, all endpoints integers or fractions
        # B=0 means no restriction on top, then u<=64.
        assert 36<=u and H0>2*u and H1>=H0 and i in (0,1)
        assert K>=1 and (18<=B<=64 or B==0 and u<=64)
        b=B*8 if B else u*8
        cb=self.coef
        a=base=cb(i,b,0,u,K)
        L=H0-1-2*(u-B)-20
        if not i and B and u-B>=14 and L>0:
            t=u-B
            v=cb(i,b,t,u,K)
            # Remainder from repeated factors and the primes up to 31.
            x=109*self.T[b][0][0]*K+F(600*S*H1,B)
            f=v+ceil(F((u+20)*v,1)/L+x/(100*K*L))
            a=min(base,f)
        r1=2000000 if i==0 else 1414214
        if i==0:
            start=4*a
        else:
            start=top(2*r1*a,10**6)
        P=start
        k=2
        c=2*(r1-10**6)
        while True:
            j1=8*(H1-2*u)
            h=ceil(F(j1)/(k-1))
            if h<=46:break
            h=min(b,h)
            t=max(0,u-top(h,8))
            z=cb(i,h,t,u,K)
            c=top(c*r1,10**6)
            P+=top(c*z,10**6)
            k+=1
        if show:
            return [top(x*10**7,S) for x in (base,a,start,P-start,P)]+[k-1]
        return P

def admissible(j,c,u,K):
    # c,u on a binary grid; no approximation other than the V1 upper bound
    a=F(u)+3*c-F(j,2)
    return a<0 and (K*V1*j)**a.denominator<=1<<(-a.numerator)
def demo(T):
    U=Upper(T)
    for j in (288,320,352,384,448):
        for c in (8,10):
            for K in (60,4,1):
                u=next(k for k in range(j//2,35,-1) if admissible(j,c,k,K))
                for b in (24,32,40,48,64):
                    print('j,c,u,K,b',j,c,u,K,b,'x1e7,k',*U.bill(j-c,j-c+1,u,b,K,0,True))
        for b in (0,40):
            for i in (0,1):
                c=F(j,6)-20
                u=next(k for k in range(60,35,-1) if admissible(j,c,k,60))
                print('fractional',j,b,i,u,*U.bill(j-c,j-c+1,u,b,60,i,True))
if __name__=='__main__':
    constants()
    demo(ew.tables())
