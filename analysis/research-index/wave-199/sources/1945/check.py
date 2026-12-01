from fractions import Fraction as F
from math import gcd

p, Z, M = 43, 2**40, 2**16
low = F(4*p*3900*M, 27*Z)
high = F(6*p,27*M)*(1+F(7,10)*(16+36))
euler_square = F(29)*F(41,80)*F(3,2)*F(69,131)*F(87,113)*F(10,9)
assert euler_square < F(16,5)**2
assert low+high < F(1,100)
assert F(18,5)*F(16,5)*F(101,100) < 12
assert F(12,p**3) < F(151,10**6)
assert F(12,p**3)*F(4,7) < F(87,10**6)

def crt(x,m,y,q):
    return x+m*((y-x)*pow(m,-1,q) % q)

s = 3**2352+5**8
t = 3**(1176*43)+5**3536
assert s % (p*p) == t % (p*p) == 1605
assert (t-s) % (196*p*p) == 0
H = (t-s)//(196*p*p)
a,b = crt(pow(7*p,-1,216),216,1,7),1512
assert H % 1512 == 0 and gcd(a,b) == 1
for r in (71,179):
    y = crt((54 if r == 71 else 0)*pow(7*p,-1,216)%216,216,0,7)
    v = crt(y,1512,H*pow(b,-1,a)%a,a)
    assert (H-b*v) % a == 0
    u = (H-b*v)//a
    m,z = (u+a)**2+(v+b)**2, (u-a)**2+(v-b)**2
    n = s+49*p*p*m
    assert n == t+49*p*p*z and n > max(s,t)
    assert (n%216,n%343,n%(p*p)) == (r,341,1605)
print("root budget and both square-divided native norm pairs passed")