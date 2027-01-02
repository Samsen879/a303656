"""Here: python3 -I -B -S code/adapt.py | cmp - code/receipts/adapt.txt
Upper certificates for the one-round bound. All pricing uses integers.
"""
from fractions import Fraction as F
from math import isqrt,factorial
from bisect import bisect_left
from itertools import accumulate

P=8192
L=5_000_000
Y=F(1537,100)
R=32 # units of logarithm to base 4
N=R*64
Q=1<<224
W=1<<600
T=1024
SHADOW=12
def up(n,d):
    return (n+d-1)//d
def ceil(x):
    return up(x.numerator,x.denominator)
def report(x,t=12):
    return ceil(F(x)*10**t)
def upper_exp(x):
    # 0<=x<=32. exp(x/32) upper, then five squares.
    assert 0<=x<=32
    a=x/32
    v=F(1);s=v
    for i in range(1,32):v*=a/i;s+=v
    r=ceil((s+v/16)*Q)
    for _ in range(5):r=up(r*r,Q)
    return F(r,Q)
def small_ex(x,unit,top=False):
    # x is a nonnegative numerator in [0,unit]. Return directed exp(x/unit).
    assert 0<=x<=unit
    v=unit;s=v
    for i in range(1,24):
        if top:v=up(v*x,i*unit)
        else:v=v*x//(i*unit)
        s+=v
    return s+up(v,20) if top else s
def negexp(x):
    # x lower, denominator W, use a reciprocal of a lower bound
    assert 0<=x<512*W
    v=small_ex(x//512,W)
    for _ in range(9):v=v*v//W
    return up(W*W,v)
def subst():
    assert 2**16<=L and 47**4<L
    assert upper_exp(F(15424,1000))<=L
    d=F(45,100)*(5+F(4,15))/(47*15)
    assert Y*upper_exp(d)<F(15424,1000)
    assert 5+F(4,15)<F(53,10)
    # derivative bound for the argument on a harmonic interval
    assert sum(F(16**j,factorial(j)) for j in range(36))>L and small_ex(W//L+1,W,True)*16<=17*W
    # geometric bound for the contribution with j>=2
    a=F(4,P)
    assert 32*(F(5)/(1-a)+2*a/(1-a)**2)<161
    # The tail after w=3 is bounded using f(t)<=sqrt(t).
    # sum_{j>=0} (2j+1)x^j=(1+x)/(1-x)^2.
    for p in (3,5):
        z=F(2,p)
        assert 1+2*((1+z)/(1-z)**2-1)<50
    assert 4*(3-F(2,7))/(1-F(2,7))**2<26
    assert sum(F(8**j,factorial(j)) for j in range(20))>2500
    assert sum(F(3**j,factorial(j)) for j in range(16))>20
    assert 10**12 * 3 < 2*139 * sum(F(32**j,factorial(j)) for j in range(80))
    # lambda=12, Y>15; -150+31.5+2*log(50)+26*3 < -32
    assert -150+F(63,2)+8+26*3<-32
    assert L>P>=37 and L<2**24
def primes():
    a=bytearray(L+1)
    for i in range(2,isqrt(L)+1):
        if not a[i]:a[i*i::i]=bytes([1])*len(a[i*i::i])
    return [p for p in range(3,L+1,2) if not a[p]]
def lists(ps):
    K=Q;k0=Q;ah=ae=ad=0
    for p in ps:
        i,g=(4,3) if p<=31 else (2,1)
        n=g*(p-1)**2;d=n+i*(3*p-1)
        K=up(K*d,n)
        if p>P:
            k0=up(k0*n,d);ae+=up(6*Q,p);ad+=up(161*Q,p*p)
        ah+=up(Q,p)
    assert ah<3*Q
    C=F(K,Q)*upper_exp(F(8,L))/Y**3
    weight=F(k0,Q)*upper_exp(F(ad,Q))
    print('odd primes, sum reciprocal up x1e12',len(ps),report(F(ah,Q)))
    print('K, normalization, medium harmonic and constant up x1e12',report(F(K,Q)),
          report(C),report(F(ae,Q)),report(weight))
    return C,weight,ae
def local(p):
    i,g=(4,3) if p<=31 else (2,1)
    D=g*(p-1)**2+i*(3*p-1)
    yield 0,up(Q*g*(p-1)**2,D)
    j=1;pw=p
    while True:
        if pw>2**92:
            # Exact tail sum from exponent j inclusive.
            yield N,up(Q*i*p*((2*j+1)*(p-1)+2),D*pw)
            break
        num=g*((j+1)**2*(p-1)**2+(2*j+1)*(p-1)+2*p)
        # T<=4^j, round R*log_4(T) up.
        assert D<=num<=D<<(2*j)
        r=up(num**R,D**R)
        h=((r-1).bit_length()+1)//2
        assert h>=1 and 4**(h-1)*D**R<num**R<=4**h*D**R
        yield min(h,N),up(Q*i*(2*j+1)*(p-1)**2,D*pw)
        j+=1;pw*=p
def initial(ps):
    v=[Q]
    for p in ps:
        if p>P:break
        b=list(local(p));m=sum(a for _,a in b)
        assert Q<=m<Q+len(b)
        w=[0]*(N+1)
        tot=sum(v)
        for j,z in b:
            if j==N:w[N]+=z*tot;continue
            stop=min(len(v),N-j)
            for k in range(stop):w[k+j]+=z*v[k]
            w[N]+=z*sum(v[stop:])
        v=[up(z,Q) for z in w]
    assert Q<=sum(v)<=Q+(1<<64)
    print('small prime probability up x1e20, absorbing tail up x1e20',report(F(sum(v),Q),20),report(F(v[-1],Q),20))
    return v
class Evaluator:
    def __init__(self,v):
        assert R==32 and len(v)==N+1
        g=[]
        for j in range(R):
            x=(Q**16)<<j
            t=isqrt(isqrt(isqrt(isqrt(x))))
            assert t**16<=x<(t+1)**16
            g.append(t+(t**16<x))
        self.G=[g[j%R]<<(2*(j//R)) for j in range(N)]
        self.A=list(accumulate((w*y for w,y in zip(v,self.G)),initial=0))
        self.B=list(accumulate(v[::-1],initial=0))[::-1]
        self.C=list(accumulate([w*Q//y for w,y in zip(v,self.G)][::-1],initial=0))[::-1]
        self.v=v
    def calc(self,x):
        assert x>=1
        k=bisect_left(self.G,up(Q*W,2*x))
        # f(x/W * 4^(j/R)) <= f(x/W * G[j]/Q)
        return up(x*self.A[k],W*Q)+self.B[k]-(W*self.C[k]//(4*x))
def integral(v,ae):
    ev=Evaluator(v)
    assert ae<4*Q and SHADOW==12 and T&(T-1)==0
    # The exponential series above degree 127, uniformly at 6w+eta<22.
    rem=up(4*Q*22**128,factorial(128))
    assert rem*10**34<Q
    s=0
    for i in range(3*T):
        a=i*W//T
        y=small_ex(a//4,W);y=y*y//W;y=y*y//W
        y=y*Y.numerator//Y.denominator
        z=up(negexp(y-3*a),4)
        m=ae+6*(i+1)*Q//T
        sm=0;c=Q
        for n in range(128):
            sm+=c*ev.calc(z<<(2*n))
            c=up(c*m,(n+1)*Q)
        s+=negexp(3*a)*(sm+rem*Q)
    val=F(3*s,T*W*Q*Q)
    print('upper integral x1e12',report(val))
    return val
def main():
    subst()
    ps=primes()
    C,w,ae=lists(ps)
    v=initial(ps)
    Z=integral(v,ae)
    h=C*(1+F(SHADOW,25)+upper_exp(F(181,L))*(w*Z+F(1,10**12)))
    print('one round coefficient x1e12',report(h))
    assert h<F(290)
if __name__=='__main__':main()
