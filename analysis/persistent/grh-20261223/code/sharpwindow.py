"""Here: python3 -I -B -S code/sharpwindow.py"""
from fractions import Fraction as F
from math import isqrt,ceil
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from subfield import subgroups,phi,divisors,fk
from moments import logbounds
def constants():
    a,b=logbounds(2)
    assert 39*a>27
    assert logbounds(45)[1]+3<27
    assert F(1,2)/a+F(1,27)<1
    assert F(1,2)+3*b/27<1
    assert 30*27+12+120+16<40*27
    for m in range(3,1000,2):
        assert phi(m)**2>=m
    print('constants PASS')
def primes(X,length):
    a=bytearray([1])*length
    for l in fk.primes_upto(isqrt(X+length)):
        start=(-(X+1))%l
        if start<length:a[start::l]=bytes((length-1-start)//l+1)
    for i in range((3-X-1)%4,length,4):
        if a[i]:yield X+i+1
def sample(j):
    X=1<<j;n=1<<19
    pr=list(primes(X,n))
    assert all(fk.is_prime(p) and p%4==3 for p in pr)
    a,b=logbounds(2)
    R=1<<40
    lo=int(R*j*a)
    # 0<=log(1+n/X)<=n/X throughout the sample.
    hi=ceil(R*(j*b+F(n,X)))
    right=40*isqrt(X)*lo**2//R
    count=checks=active=0
    for m in (1,3,5,7,9,15,21,27,33,45,55,63,81,105):
        P=[p for p in pr if ((p-1)//2)%m==0]
        for t in divisors(m):
            for W,gen in subgroups(t).items():
                d=phi(m)*len(W)
                bases=[9**u*25**v for u,v in gen]
                eligible=[p for p in P if all(pow(v,(p-1)//t,p)==1 for v in bases)]
                active+=len(eligible)
                for start,end in ((0,1),(1,1024),(0,n//2),(n//3,2*n//3),(n//2,n),(0,n)):
                    cnt=sum(X+start<p<=X+end for p in eligible)
                    assert 2*d*(cnt*hi-right)<=R*(end-start)<=2*d*(cnt*lo+right)
                    checks+=1
                count+=1
    print('j, primes, m t W, active, subintervals',j,len(pr),count,active,checks,'PASS')
if __name__=='__main__':
    constants()
    for j in (39,44,51):sample(j)
