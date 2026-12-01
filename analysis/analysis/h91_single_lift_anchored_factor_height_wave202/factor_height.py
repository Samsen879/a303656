from fractions import Fraction as F
from hashlib import sha256
from math import gcd, isqrt
from runpy import run_path
from sys import argv

f = run_path(argv[1])
E,S,BASE,pell = (f[k] for k in ("E","S","BASE","pell"))
assert sha256(repr((E,S,BASE)).encode("ascii")).hexdigest() == (
    "9b254a4e3e28856666a9993ff6d4da89c555ead21e78852a1a4f4af3fe936d31")
assert 24641**2 < 24640**2+70400 < 24642**2

def prime(p):
    return p>1 and all(p%d for d in range(2,isqrt(p)+1))

def leg(a,p):
    r = pow(a%p,(p-1)//2,p)
    return -1 if r==p-1 else r

def crt(a,m,b,n):
    assert gcd(m,n)==1
    return a+m*((b-a)*pow(m,-1,n)%n),m*n

t,m = 0,1
for p,b,u in ((7,31,1),(23,5028,8)):
    assert prime(p) and p%4==3 and leg(5,p)==leg(10,p)==-1
    assert pell(E,p*p)==pell(S,p*p)==(1,0)
    assert pell(E+S*b,p**6)==(1,u*p**5)
    assert pell(S*p**4,p**6)==(1,0)
    t,m = crt(t,m,b,p**4)
assert (t,m)==(48137680,671898241)

p = 213247
assert prime(p) and leg(10,p)==-1
a = (p*p-E)*pow(S,-1,p**3)%p**3
t,m = crt(t,m,0,2)
t,m = crt(t,m,a,p**3)
assert (t,m)==(8784575327176108268279124,
                13031136386507535077855486)
assert pell(S*m,p**4)==(p**4-1,0)
assert pell(E+S*t,p**4)[0]==53794*p**3
for q,u in ((7,1),(23,8)):
    assert pell(E+S*t,q**6)==(1,u*q**5)
    assert pell(S*m,q**6)==(1,0)

k,y0 = F(-56,325),F(43192,325)
assert (180+k)**2+y0*y0==50000 and (11-3*127)%5==0
a,b = -k.numerator,k.denominator
A,B,C = 17600*b*b+2*a*b,a*(2*b-a),356*a*b
assert 43192**2==A+B+C
r = (C-A-B)%p
assert r==99472 and leg(r,p)==-1 and leg(r*pow(10,-1,p),p)==1
print("native class",t,m,"forced V divisor",7**5*23**5,
      "forced U divisor at k=-56/325",p**3)

# Auxiliary degenerate control.
x,z = pell(4)
U,V = 3*x,5*z
A,B,C = 4,1,4
assert U*V==5*(A-B)*x*z
assert U*U+10*V*V==A+B+C+500*(A+B)*z*z
assert C*C==4*A*B and gcd(U,x)==x and gcd(V,z)==z
assert x>2**26 and z>2**26