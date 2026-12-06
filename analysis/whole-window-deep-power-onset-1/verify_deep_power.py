from collections import Counter
from fractions import Fraction as F
from math import isqrt, lcm

def factors(n):
    for d in range(2, isqrt(n) + 1):
        if d*d > n:
            break
        if n % d == 0:
            yield d
            while n % d == 0:
                n //= d
    if n > 1:
        yield n

def lift(a, p):
    k = p - 1
    for d in factors(k):
        while k % d == 0 and pow(a, k//d, p) == 1:
            k //= d
    b = 1
    while pow(a, k, p**(b+1)) == 1:
        b += 1
    return k, b

P = [p for p in range(7, 35802, 4)
     if all(p % d for d in range(2, isqrt(p)+1))]
R, S = ({p: lift(a, p) for p in P} for a in (3, 5))
assert len(P) == 1913
assert [(p,k,b) for p,(k,b) in R.items() if b>1] == [(11,5,2)]
assert [(p,k,b) for p,(k,b) in S.items() if b>1] == [(20771,10385,2)]
assert sum(F(p**b,k)/(1-F(1,p*p)) for p,(k,b) in R.items()) < 12426
assert sum(F(p**b,k)*F(1,p*p)/(1-F(1,p*p))**2
           for p,(k,b) in R.items()) < F(1,4)
for n in range(1,4):
    assert F(41,25) < F(4,2**n)*(F(6,5)*n*F(69,100)+F(8,5))

U = (F(6,5)*12426, F(74,5)*12426+F(66,20))
D = (F(32,5), F(1088,75))
T = (0, F(1107,400))
assert tuple(F(9,2)*u+6*d+3*t for u,d,t in zip(U,D,T)) == (
    F(335694,5), F(331072717,400))
assert tuple(24*u+36*d+16*t for u,d,t in zip(U,D,T)) == (
    F(1790496,5), F(110359023,25))

def orbit(a, d):
    t, v = d, 1
    while t % a == 0:
        t //= a
        v *= a
    x, out = v % d, []
    while not out or x != out[0]:
        out.append(x)
        x = x*a % d
    return out

def rho(d):
    a, b = orbit(3,d), orbit(5,d)
    n = Counter((x+y) % d for x in a for y in b)
    return F(sum(v*v for v in n.values()), (len(a)*len(b))**2)

assert rho(15) == F(1,8) and rho(63) == F(1,36)
assert rho(77) == F(403,27000) < F(1,lcm(5,6))

Z, H3, H5 = 2**48, 3900**2, 2300**2
def omitted(p):
    x, n = 1, 0
    while x <= Z:
        x *= p
        n += 1
    return n

for p in P:
    n = omitted(p)
    for h, table in ((H3,R),(H5,S)):
        k,b = table[p]
        assert n >= b and k*p**(n-b) > h
n2,n3 = omitted(2),omitted(3)
assert 2**(n2-2) > max(H3,H5) and 2*3**(n3-1) > H5
assert (omitted(5)-1,omitted(17)-1) == (20,11)
k,b = lift(3,5)
assert k*5**(omitted(5)-b) > H3

def local(p, n, u, log_upper):
    r, a = F(1,p*p), F(6,5)*log_upper
    return u*r**n*((a*n+F(8,5))/(1-r)+a*r/(1-r)**2)

B = sum(local(p,omitted(p),F(p**b,k),F(11)) for p,(k,b) in R.items())
D2 = local(2,n2,F(4),F(7,10))
D3 = F(1107,400*3**(2*n3))
assert Z**2*(F(9,2)*B+6*D2+3*D3) < 45446
assert Z**2*(24*B+36*D2+16*D3) < 242608
print("PASS", len(P), rho(15), rho(63), rho(77))
