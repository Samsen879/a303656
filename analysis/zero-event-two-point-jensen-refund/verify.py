from fractions import Fraction as F
from math import isqrt, prod

Y = 35801
prime = bytearray(b'\1')*(Y+1)
prime[:2] = b'\0\0'
for p in range(2,isqrt(Y)+1):
    if prime[p]:
        prime[p*p::p] = b'\0'*((Y-p*p)//p+1)

P = (7,19,31,11,71)
P5 = (43,127,211,631,883)
d0 = prod(F(p-1,p) for p in P)
inert = [p for p in range(7,Y+1,4) if prime[p]]
W = F(7,4)
assert d0*prod(F(p,p-1) for p in inert) < W

K = F(15007470831624601,14371504259765625)
K5 = K/prod(1+F(p-(7-i),p*p*(6-i)) for i,p in enumerate(P5))
assert K5 > 1
C,D,E = (F(n,10**24) for n in
         (271772074279126736580,759407019371064967,291803558458345998))
alpha,beta = E/(1-E),(C-D)/(1-E)
A,k = 1+alpha,beta/(1+alpha)
lo,hi = F(1095,1575)/d0,1/d0
refund = beta*k*(K5-1)/(A*A*(1+k*K5/lo)
                         *(hi*(W-1)/(W*K5-1)+k)*(W*hi+k))
gain = F(83,10**11)
assert refund > gain

r = 11
phases = [(c,d) for c in range(2) for d in range(18)
          if (1,2,2,0,1,2,0,0)[(r-3**c-5**d)%8]
          and ((r-5**d)%3 or (r-5**d)%27 in (9,18))]

def survives(c,d):
    a = [[pow(3,c+2*u,p) for p in P] for u in range(315)]
    b = [[pow(5,d+18*v,p) for p in P] for v in range(5)]
    return sum(all((x+y)%p != 3 for x,y,p in zip(i,j,P))
               for i in a for j in b)

win = max(phases,key=lambda phase: survives(*phase))
assert win == (0,5) and survives(*win) == 1341
m = F(1341,1575)/d0
J,U = K5/m,W*m
c = (U-m)/(U*J-1)
pi = (U-m)/(U-c)
assert 0 < c < m < U and pi/c+(1-pi)/U == J

def f(v):
    return v/(1+v)

old = f(alpha+beta*J)
new = pi*f(alpha+beta/c)+(1-pi)*f(alpha+beta/U)
assert old-new == beta*k*(m*J-1)/(A*A*(1+k*J)*(c+k)*(U+k))
assert old-new > gain

print(len(inert),float(refund*10**6),win,float((old-new)*10**6))
for B in (224885250841757,227577731963248):
    print(B-int(gain*10**18))
