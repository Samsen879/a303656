"""Here: python3 -I -B -S code/radialsubset.py | cmp - code/receipts/radialsubset.txt"""
from fractions import Fraction as F
from math import ceil,isqrt,factorial
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from radialhaar import fk,norm,T,m,k,invI
from functools import cache
SCALE=2**102
A=2**24
N=20
QT=F('.018303938049052')
@cache
def data(l):
    i=1/invI(l);a=1+i/(l-1);b=T(l,1,0)
    return i,a,b,a*a+b/(l+1)
@cache
def weight(l,a):
    return 1/F((invI(l) if a else 1)*l**a)
@cache
def mu(l,a):
    _,A,B,C=data(l)
    return A*weight(l,a)+(m(l,1,a-1)/(l+1) if a else 0)
@cache
def K(l,a,b):
    return weight(l,a)*weight(l,b)+(k(l,1,a-1,b-1)/(l+1) if min(a,b) else 0)
@cache
def R(l,a,b):
    return K(l,a,b)-mu(l,a)*mu(l,b)/data(l)[-1]
def pos(G):
    n=len(G)
    for a in range(n):
        assert isinstance(G[a][a],F) and G[a][a]>0
        for b in range(a+1,n):
            for c in range(a+1,n):G[b][c]-=G[b][a]*G[a][c]/G[a][a]
def local():
    print('prime, ceil l*g x1e9, worst row (9=tail)')
    for l in fk.primes_upto(97)[1:]:
        i,a,b,d=data(l);c=F(isqrt(l*10000),100)
        assert 1<c<l and d==a*a+b/(l+1)
        def trial(j):
            u=c/(c-1)+c/(l-c)
            if j<9:
                u-=c**(1-j)*(1/(c-1)+i/(l-c))
                assert u==sum(c**(r-j)for r in range(1,j+1))+c/(l-c)-i*c**(1-j)/(l-c)
            return l*d*u/((l+1)*a*a*(a+(j-(i-1)/(l-1))/(l+1)))
        x,j=max((trial(j),j) for j in range(1,10))
        assert x<F(123,100)
        print(l,ceil(x*10**9),j)
    cnt=0
    for l in fk.primes_upto(251)[1:]+[997,65537]:
        i,a,b,d=data(l);y=F(123,100*l)
        for r in range(10):
            assert mu(l,r)+(F(l,l+1)*m(l,1,r-1)if r else F())==m(l,0,r)
            for t in range(10):
                assert k(l,0,r,t)==K(l,r,t)+(F(l,l+1)*k(l,1,r-1,t-1) if min(r,t) else 0)
        pos([[R(l,r,t)for t in range(10)]for r in range(10)])
        pos([[y*(mu(l,r)*int(r==t)-mu(l,r)*mu(l,t)/d)-R(l,r,t)for t in range(10)]for r in range(10)])
        cnt+=2
    assert 255255>2**16*F(123,100)**6
    assert 2**16*F(123,100)**5<F(184504)
    print('strict PSD blocks',cnt,flush=True)
def recurrence():
    t=[SCALE]+[0]*N;u=[0]*(N+1);lower=SCALE
    for l in fk.primes_upto(A)[1:]:
        if l>97:
            d=(l-1)**2
            u=[z+(v+d-1)//d for z,v in zip(u,t)]
        a,b=(4,3) if l<=31 else (2,1)
        d=(l-1)**2*(l+1)*b*b
        f=d+a*b*(3*l-1)*(l+1)
        g=a*l*((l+1)*b-a)
        lower=lower*f//d
        assert d<=f-g and g>0
        if l<256:
            assert F(f,d)==norm(l) and F(g,d)==T(l,1,0)*F(l,l+1)
        t=[(f*t[0]+d-1)//d]+[((f-g)*x+g*y+d-1)//d for x,y in zip(t[1:],t)]
    assert lower>516764*SCALE
    print('weight lower x2^102',lower)
    assert u[0]<F('2.049721')*SCALE
    return list(map(lambda x:F(x,SCALE),t)),list(map(lambda x:F(x,SCALE),u))
def tail(t,u):
    print('K. ceiling x1e18 for Q=2^24, 28, 32, 40')
    for j in range(9,N+1):
        row=[j,ceil(u[j]*10**18)]
        for n in (28,32,40):
            # log(n/24) upper from 2 atanh and geometric tail
            x=F(n-24,n+24)
            d=4*(sum(x**k/k for k in range(1,40,2))+x**41/(41*(1-x*x)))+F('6.22')/(24*F('.693'))
            e=sum(t[j-r]*d**r/factorial(r)for r in range(j+1))/516764
            row.append(ceil((u[j]+QT*e)*10**18))
        print(*row)
if __name__=='__main__':
    local()
    t,u=recurrence()
    print('weight and integral x2^102',int(t[0]*SCALE),int(u[0]*SCALE))
    tail(t,u)
    print('PASS')
