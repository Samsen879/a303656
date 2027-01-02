"""Here: python3 -I -B -S code/chargedcheck.py"""
from math import isqrt,prod,ceil
from fractions import Fraction as F
from random import Random
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from charged import fk,top,Edge,V0,V1,S,G,exp2,divisor,mass,endpoint
from complement import loghi,loglo,ehi
from bandprice import geo
from edgecheck import sample
def euler7():
    Q=10**16
    def root5(p):
        w=isqrt(isqrt(Q**4//(p**5)))
        assert w**4*p**5<=Q**4<(w+1)**4*p**5
        return F(w,Q),F(w+1,Q)
    q=2047
    U=sum(root5(i)[1] for i in range(1,q+1,2))+2*q*root5(q)[1]
    v=127*loghi(U)
    for p in fk.primes_upto(1000)[1:]:
        lo,hi=root5(p)
        b=F(4,3) if p<=31 else 2
        v+=127*loghi(1-lo)+loghi(1+(b**7-1)*hi)
    print('odd Euler7 upper 1e10',ceil(v*10**10))
    assert v<F('31.66')
    assert V0<loglo(2)<loghi(2)<V1
    assert 288*V0>199 and loghi(960)<F('6.9')
    z=1+F(1,2**285)
    assert z*(F('.35056')+F(1,2**280))<F('.351')
    assert z*F('2.221')*(F('.5')+F('6.9')/199)<F('1.19')
    assert F(3,4)==1-(2-F(1,4))/7
    assert F(3,4)/6-F(1,28)==F(5,56)
    assert F(3,7)-F(1,28)-(2-F(5,28))/6==F(5,56)
def hi67(q):
    p=q**6
    x=10**14
    l=0;h=2*x
    assert p<128
    while l+1<h:
        m=(l+h)//2
        if m**7*p.denominator>=p.numerator*x**7:h=m
        else:l=m
    return F(h,x)
def far7(J):
    w=F(5,56)
    a=F('.648')*F(4,3)+F('.00002')
    p=a*2**12*hi67(F('.351')/(J*V0))
    r=hi67(F('1.19'))
    # Avoid large negative Taylor arguments and keep the 2^-n factor exactly.
    d,t=divmod(w*J,1)
    z=5*geo(w)*ehi(F('31.66')/7-t*V0)/2**d
    return z*p,z*r

def strips():
    N=2**20
    phi=list(range(N+1))
    for p in range(3,N,2):
        if phi[p]==p:
            for d in range(p,N,2*p):phi[d]-=phi[d]//p
    n=0
    for step in [15,24,30,60,120]:
        for k in range(6*G,20*G,step):
            m=endpoint(k);v=endpoint(k+step)
            x,y=mass(k,k+step)
            a=b=0
            for d in range(m+1,v+1):
                if d%2:
                    t=top(S,d*phi[d]);a+=t
                    if d%3==0:b+=t
            assert a<=x and b<=y
            n+=1
    for j in range(288,768):
        for l in (G*6+3,(j-96)*(G//6),G*17,(j-96)*(G//6)-17):
            e=exp2(j)-3*l;k,r=divmod(e,G)
            for w in [0,1,2,3,4,6,8]:
                u=k-w
                if u<36:continue
                d=divisor(r,w)
                assert d>=1 and (j*V1*d)**G<=2**(j*G//2-u*G-3*l)
                n+=1
    print('totient and cutoff comparisons',n)
def branch():
    P=fk.primes_upto(2**16)
    R=Random(303656)
    n=de=0
    for z in range(70):
        f={p:1 for p in R.sample(P[100:],8)}
        if z%2:f[3]=2
        if z%3:f[5]=1
        B=max(f).bit_length()
        H=prod(p**a for p,a in f.items()).bit_length()
        A=sample(f,12)
        for u in (36,40,44):
            assert H>2*u
            total=0
            for d,a,b,h,p,c in A:
                if d>2**u:continue
                k=0
                if d*2**B>2**u:
                    k=1
                    while max(p,1)**k<=1<<(H-2*u) and d**k*2**(H-2*u)>2**(u*k) and 4*(H-2*u)>23*k:
                        k+=1
                total+=a*2**(k+1)
                de=max(k,de)
            assert total>=sum(d[1] for d in A)
            n+=1
    print('first branch tests, depth',n,de)
def divisors(both=False):
    U=Edge(both)
    mult=3**10
    a=[(1,F(mult))]
    tests=0
    for p in fk.primes_upto(43)[1:]:
        a.extend([(x*p,w/((3 if p<=31 else 1)*(p-1))) for x,w in a])
        h=max(47,(p**8).bit_length())
        for u in (36,41,72):
            for t in (0,1,4,9,16,23,33,36):
                d3=d0=d1=F()
                for x,f in a:
                    if not(2**t<=x<=2**u):continue
                    d0+=f
                    if x%3==0:d3+=f
                    d1+=f*x
                for K in (1,8,60,75):
                    v,w=U.coef(h,t,u,K)
                    price=F('3.15' if both else '3.11')*d1/(K*2**u)
                    m=F('.95')*d0+price
                    if K>=60:m=min(m,d0)
                    g=min(m,F('.475')*(d0+d3)+price)
                    assert v*mult>=S*m and w*mult>=S*g
                    tests+=1
    assert tests==len(fk.primes_upto(43)[1:])*96
    print('signed finite sums',tests,'PASS')
if __name__=='__main__':
    euler7()
    for j in (288,320):
        p,r=far7(j)
        print('late',j,'1e12',*(ceil(t*10**12) for t in (p,r,p+r)))
    strips()
    branch()
    divisors()
