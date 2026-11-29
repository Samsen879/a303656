from collections import Counter
from fractions import Fraction as F
from itertools import combinations
from math import gcd, lcm, prod

X,W = 65536,7
s,t = 3**3+5,3**5+5**3
p,q,r = 67,151,23
J,b = 432*49,1732
h = abs(s-t)//4
lo,hi = (X-b)//J+1,(2*X-b)//J
N = hi-lo+1
ns = [b+J*j for j in range(lo,hi+1)]
assert ns == [86404,107572,128740]
assert (s,t,h) == (32,368,84)
assert all(n%216==4 and (n-s)%16==(n-t)%16==4 for n in ns)
assert all((n-s)%7 and (n-t)%7 for n in ns)
assert all(((n-a)//4)%12==5 for a in (s,t) for n in ns)

def factors(n):
    out = []
    a = 2
    while a*a <= n:
        if n%a == 0:
            if a<=W or a%4!=3 or h%a==0:
                return None
            out.append(a)
            n //= a
            if n%a == 0:
                return None
        a += 1
    if n > 1:
        if n<=W or n%4!=3 or h%n==0:
            return None
        out.append(n)
    return out

m0,m1 = p*q,p*q*r
assert factors(m0)==[p,q] and factors(m1)==[r,p,q]
assert p%12==q%12==7 and m0%12==1
assert X<8*m0 and 6*m0<=X and m1>2*X

def count(m,a):
    d = m//a
    x = (s-b)*pow(J,-1,a)%a if a>1 else 0
    y = (t-b)*pow(J,-1,d)%d if d>1 else 0
    u = (x+a*((y-x)*pow(a,-1,d)%d))%m if d>1 else x%m
    z = (hi-u)//m-(lo-1-u)//m
    assert z == sum((n-s)%a==0 and (n-t)%d==0 for n in ns)
    return z

assert [count(m0,a) for a in (1,m0)] == [0,0]
assert [count(m1,a) for a in (1,r,m0,m1)] == [0,0,0,0]

def series(Y,coprime_to):
    S = F(0)
    for d in range(1,Y+1):
        ps = factors(d)
        if ps is not None and gcd(d,coprime_to) == 1:
            S += prod(F(2,a-2) for a in ps)
    return S

# Scaled weight lambda_d times V_h(Z). The common scale
# cancels in the ratio of the two remainders.
def scaled(d,Z):
    ps = factors(d)
    return (-1)**len(ps)*prod(F(a,a-2) for a in ps)*series(Z//d,d)

def coeff(m,Z):
    ps = factors(m)
    ds = [prod(S) for k in range(len(ps)+1) for S in combinations(ps,k)]
    lam = {d:scaled(d,Z) for d in ds if d<=Z}
    return sum(x*y for d,x in lam.items() for e,y in lam.items()
               if lcm(d,e)==m)

Z = 4096
assert max(p*r,q*r)<=Z<m0
ap,aq = -scaled(p*r,Z)/scaled(p,Z),-scaled(q*r,Z)/scaled(q,Z)
W0,W1 = coeff(m0,Z),coeff(m1,Z)
assert 0<ap<=1 and 0<aq<=1
assert W0>0 and W1==-W0*(ap+aq-ap*aq)<0
pure = W0*sum(F(count(m0,a))-F(N,m0) for a in (1,m0))
mixed = W1*sum(F(count(m1,a))-F(N,m1) for a in (r,m0))
assert mixed/(-pure) == (1-(1-ap)*(1-aq))/r
assert mixed/(-pure) == F(4056083431,101174317617)
print("active points",ns)
print("moduli, weight ratios, mixed refund",m0,m1,ap,aq,mixed/(-pure))

S,T = 3**3+5**7,3**5+5**5
m,n = 31*347,121180
assert X<8*m and 6*m<=X and m%12==5
assert X<n<=2*X and n%216==4 and (n-S)%16==(n-T)%16==4
assert (n-S)%7 and (n-T)%7 and (n-S)//4==m
assert all(abs(S-T)%a for a in (31,347,23))
print("control with divisor 5 mod 12",S,T,m,n)

def phase(a,step,q):
    x,out = a%q,[]
    while not out or x!=a%q:
        out.append(x)
        x = x*step%q
    return out

def rho(q):
    a,b = phase(27,9,q),phase(5,25,q)
    hist = Counter((x+y)%q for x in a for y in b)
    return F(sum(z*z for z in hist.values()),(len(a)*len(b))**2)

assert all(len(phase(a,b,49))==21 and len(phase(a,b,23))==11
           for a,b in ((27,9),(5,25)))
assert [rho(q) for q in (7,49,23)] == [F(5,27),F(5,189),F(61,1331)]
for j,want in ((0,F(37,49)),(1,F(42,49)),(2,F(43,49))):
    h7 = 7**j
    def bad(x):
        return x%7==0 and x%49!=0
    assert F(sum(not bad(x) and not bad(x+h7) for x in range(49)),49)==want
density = (37+5*rho(7)+rho(49))/49
C = density*(1-rho(23))
assert (density,C) == (F(797,1029),F(1012190,1369599))
print("low density and joint phase factor",density,C)

