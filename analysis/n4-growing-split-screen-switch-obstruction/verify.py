from decimal import Decimal as D, getcontext
from fractions import Fraction as F
from math import gcd, lcm

getcontext().prec = 40

def dec(x):
    return D(x.numerator) / D(x.denominator)

def primitive(line, x):
    if line is None:
        return -1 / dec(x)
    a, b = line
    return -2 / dec(a) * dec((a-b*x)/x).sqrt()

bline = (F(10,11), F(17,22))
pieces = [
    (F(0), F(2,5), (1,1), (1,F(1,2))),
    (F(2,5), F(24,49), (1,1), (2,3)),
    (F(24,49), F(1,2), (1,1), bline),
    (F(1,2), F(20,39), None, bline),
]
def endpoint(x, low, high):
    return primitive(low,x)-primitive(high,x) if x else D(0)

mass = sum(endpoint(hi,l,t)-endpoint(lo,l,t)
           for lo,hi,l,t in pieces)
assert abs(mass-(D(2).sqrt()+D(1)/4-D(39).sqrt()/5)) < D("1e-37")

def crt(a,m,b,n):
    h = gcd(m,n)
    if (b-a) % h:
        return None
    P = lcm(m,n)
    return (a+m*((b-a)//h*pow(m//h,-1,n//h) % (n//h))) % P, P

W,a,s,t = 695533608,644012603,449674,922066
r1,r2,Q = 23,47,7*23
N,_ = crt(*crt(a,W,s,r1),t,r2)
u,v = (N-s)//r1,(N-t)//r2
c,P = crt(*crt(a,W,s+r1*(u%Q),r1*Q),t+r2*(v%Q),r2*Q)
assert (N,c,P) == (428397181523,428397181523,17293052095704)
assert P == lcm(W,Q)*r1*r2
h = gcd(W,Q)
assert sum((s+r1*i-t-r2*j)%Q == (s+r1*i-a)%h
           == (t+r2*j-a)%h == 0
           for i in range(Q) for j in range(Q)) == Q//h == 23

def count(lo,hi):
    return 0 if hi <= lo else (hi-c)//P-(lo-c)//P

assert count(N-1,N) == 1 and count(N,N+1) == 0
lo = max(N-1,s+r1*u,t+r2*(v-1))
hi = min(N+1,s+2*r1*u,t+2*r2*(v-1))
assert (lo,hi) == (N,N+1) and count(lo,hi) == 0
