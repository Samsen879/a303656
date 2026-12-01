from fractions import Fraction as F
from math import isqrt
from itertools import product

def logbounds(a,b,N=128):
    # -log(1-t) with t=1-b/a.
    t=1-F(b,a)
    low=sum(t**k/k for k in range(1,N+1))
    return low,low+t**(N+1)/((N+1)*(1-t))
def atan(q,n):
    return sum(F((-1)**k,(2*k+1)*q**(2*k+1)) for k in range(n))
# 2 atan(1/2) - atan(1/7) = pi/4.
pi_low=8*atan(2,42)-4*atan(7,43)
pi_hi=8*atan(2,43)-4*atan(7,42)
assert F(314159,100000)<pi_low<pi_hi<F(22,7)
l1615=logbounds(16,15)
l83=logbounds(8,3)
l98=logbounds(9,8)
def integral(i):
    return (l1615[i]-F(1,16))/2+(l83[i]+25*l98[i]-F(15,4))/200
cap=(5*pi_low*integral(0),5*pi_hi*integral(1))
assert 0<cap[0]<cap[1]<F(17,500)
assert 6*F(22,7)*(F(1,1024)+(l83[1]-F(105,128))/200)<F(17,500)
box=pi_hi*F(3,320000)*logbounds(3,2)[1]*logbounds(13,12)[1]
assert box<F(1,10**6)
survival_inv=1/(1-F(22689,10**8))
assert pi_low/2-survival_inv>F(5705,10**4)
print('direct integral interval (scaled floors)',int(cap[0]*10**12),int(cap[1]*10**12))
print('box upper scaled floor',int(box*10**12))

# Establish finite depth exact local norms plus the geometric remainder
# for several inert primes independently of the Euler-product rounding.
for p in (7,11):
    k=4
    m=p**k
    def val(a):
        if not a:
            return k
        j=0
        while a%p==0:
            j+=1
            a//=p
        return j
    vals=[val(a) for a in range(m)]
    for j in range(k):
        h=p**j
        zz=F(sum(u==0 and vals[(a-h)%m]==0 for a,u in enumerate(vals)),m)
        ee=F(sum(u<k and u%2==0 and vals[(a-h)%m]<k and vals[(a-h)%m]%2==0
                 for a,u in enumerate(vals)),m)
        if j%2==0:
            ee+=F(2*p,(p+1)*m)
        assert zz==1-F(2-(j>0),p) and ee==F(p,p+1)*(1-F(1,p**(j+1)))
        assert 1<=ee/zz<=F(p*(p-1),(p+1)*(p-2))
N=20000
s=bytearray([1])*(N+1)
s[:2]=b'\0\0'
for p in range(2,isqrt(N)+1):
    if s[p]:
        s[p*p::p]=bytes((N-p*p)//p+1)
primes=[p for p in range(7,N+1,4) if s[p]]
for skip,goal,center,primitive in (
      (0,F(1089,1000),F(442,1000),F(4815,10000)),
      (7,F(10371,10000),F(514,1000),F(5334,10000))):
    x=N-1
    r=F(1)
    for p in primes:
        if p!=skip:
            r*=1+F(2,(p+1)*(p-2))
    r/=1-(F(2,x*x)+F(1,2*x))
    assert r<goal
    assert pi_low/(2*goal)-survival_inv>center
    assert pi_low/2-goal*survival_inv>primitive
    print('Euler product and residual requirements',skip,
          int(r*10**10),int((pi_low/(2*goal)-survival_inv)*10**8),
          int((pi_low/2-goal*survival_inv)*10**8))
