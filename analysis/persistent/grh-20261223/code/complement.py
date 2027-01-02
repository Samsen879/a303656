"""Here: python3 -I -B -S code/complement.py"""
import sys
from math import ceil, floor, isqrt, prod
from pathlib import Path
from fractions import Fraction as F
from functools import lru_cache
sys.path.insert(0,str(Path(__file__).resolve().parent))
from moments import logbounds, expbounds, einbounds, fac, fk, divisors

S=10**14
def up(t):return F(ceil(t*S),S)
def down(t):return F(floor(t*S),S)
@lru_cache(None)
def loglo(t):return down(logbounds(t,18)[0])
@lru_cache(None)
def loghi(t):return up(logbounds(t,18)[1])
def sqrt_hi(v):
    v=F(v)
    return F(1+isqrt(int(v*S*S)),S)
def ehi(v):
    return up(expbounds(up(v),max(60,2*ceil(abs(v))))[1])
def elementary():
    # Prime-log sum and the product over odd primes.
    A=F();J=F()
    for p in fk.primes_upto(1009):
        A+=loghi(p)/p
        assert A<=loglo(p)+F(61,100)
        if p>2:J+=loghi(F(p,p-1))
        if p>=101:
            assert J-loglo(loglo(p))<F(3,10)
        if p==101:
            lo=sum(loglo(l)/l for l in fk.primes_upto(p))
            assert J-loglo(loglo(p))+(loghi(p)+F(61,100)-lo)/loglo(p)<F(3,10)
        if p==1009:
            lo=sum(loglo(l)/l for l in fk.primes_upto(p))
            assert J-loglo(loglo(p))+(loghi(p)+F(61,100)-lo)/loglo(p)<F(17,100)
    assert F(17,100)+F(1,1009)<F(3,10)
    assert (1+loghi(1000))/1000<F(1,100)
    assert loghi(101)<5 and F(8,5)*ehi(5)<F(2,5)*640-5
    print('prime sum, endpoints 101 and 1009, support PASS')

# eta in hundredths, N, beta in tenths, final bound S_eta.
data=[(46,1,13,2),(44,2,18,3),(42,2,12,4),(40,3,15,6),
      (38,3,13,10),(36,4,14,16),(34,5,15,30),(32,6,16,64),
      (30,7,17,160),(28,9,19,460),(26,11,20,1800),(24,13,22,9500),
      (22,16,24,85000),(20,20,27,1800000)]
def costs():
    for a,N,b,lim in data:
        eta=F(a,100);beta=F(b,10);delta=1-2*eta
        t=eta*N/delta
        base=2**(N+1)*ehi(1)/2*(F(1,640)+eta/2)
        rho=beta*eta/delta*(1-1/(2*sqrt_hi(2*t)-F(2,S)))-loghi(2)
        assert rho>0 and ehi(-rho)<1
        c=F(3,10)+F(8,5)*(beta/5+up(einbounds(beta)[1]))
        term=(N+2)*loghi(2)-(t-F(1,2)-sqrt_hi(2*t)/2)*beta+c
        total=base+ehi(term)*delta/N/(1-ehi(-rho))
        print(a,N,b,'upper',float(up(total)),'bound',lim)
        assert total<lim

def check(primes,j,a,N,b,counters):
    # X=2^j, exact support. For discrete log tests use small sets.
    R=prod(primes)
    assert R<=1<<j
    k=0
    while R**50>1<<(a*j):
        k+=1;R//=primes[-k]
    ps=primes[:len(primes)-k]
    if k>N:
        counters[1]+=1
        z=(100-2*a)*j
        assert 100*(k-1)*sum(loglo(p) for p in ps)>loghi(2)*(2*a*j*(k-1)-z)
        assert all(100*(k-1)*loghi(p)<loglo(2)*z for p in ps)
    else:counters[0]+=1
    if len(ps)>13:return
    ds=[1]
    for p in ps:ds.extend([p*d for d in ds])
    left=[d for d in ds if d**100<=1<<(a*j)]
    assert 2*len(left)>=len(ds)
    # D and R/D are complementary, count the minimum twice.
    assert 2*sum(d for d in left)>=sum(min(d,R//d) for d in ds)
    w=[(p,int(S*loglo(p))) for p in ps]
    assert sum((2*sum((i%p==0)*u for p,u in w)-sum(u for p,u in w))**2 for i in ds)==len(ds)*sum(u*u for p,u in w)
    counters[2]+=1

def tests():
    counters=[0,0,0];p=fk.primes_upto(1800)[1:]
    for a,N,b,lim in data:
        for n in range(1,600,2):
            check(sorted(fac(n)),n.bit_length(),a,N,b,counters)
        for l in range(1,100,2):
            ps=p[:l]
            check(ps,prod(ps).bit_length(),a,N,b,counters)
    print('prefix short, long and complement tests',counters)
    assert min(counters)>0
if __name__=='__main__':elementary();costs();tests()
