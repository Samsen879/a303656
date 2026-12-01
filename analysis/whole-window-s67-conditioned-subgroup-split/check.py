from fractions import Fraction as F
from functools import cache
from math import ceil, gcd, isqrt, prod

def log_unit(x):
    y = 1-1/x
    s = sum(y**j/j for j in range(1,81))
    return s, s+y**81/(81*(1-y))

l2,u2 = log_unit(F(2))
def ln(n):
    k = n.bit_length()-1
    lo,hi = log_unit(F(n,2**k))
    return lo+k*l2, hi+k*u2

Z = 19*2**61
L,U = ln(Z)
W = isqrt(Z)
_,LW = ln(W)
scale = 148619*10**18
beta = F(5,4)-F(502294012804831,768000000000000)
C = F(4501365707669,4000000000000)

fresh = ceil(scale*C*F(41,25)*2**16*F(10003,10000)/(Z*L))
power = ceil(scale*beta*F(169,168)**2*
    (F(W*(W+1),2*Z*Z)*(F(6,5)*U+F(8,5))
     +(F(3,5)*LW+F(11,10))/W**2))
assert (fresh,power,27545774-fresh-power) == (9074803,87161,18383810)

p,q,r = 43811017175060311549,3650918097921692629,175244068700241246193
cert = {
    p:(2,[2,2,3,q]), r:(5,[2,2,2,2,3,q]),
    q:(2,[2,2,3,83,3665580419600093]),
    3665580419600093:(2,[2,2,7,7,2713,6893454079]),
    6893454079:(3,[2,3,3,3,7,18236651]),
    18236651:(2,[2,5,5,29,12577]),
    12577:(10,[2,2,2,2,2,3,131]),
}
@cache
def prime(n):
    if n<10000:
        return n>=2 and all(n%d for d in range(2,isqrt(n)+1))
    a,fs = cert[n]
    return (prod(fs)==n-1 and all(prime(d) for d in fs)
            and pow(a,n-1,n)==1
            and all(gcd(pow(a,(n-1)//d,n)-1,n)==1 for d in set(fs)))

assert prime(p) and prime(r) and q>10**14 and gcd(p*r,2*3*5*17)==1
for b,P,k,fs in [(3,p,3*q,(3,q)),(5,p,q,(q,)),
                  (3,r,2*q,(2,q)),(5,r,48*q,(2,3,q))]:
    assert pow(b,k,P)==1 and all(pow(b,k//d,P)!=1 for d in fs)
