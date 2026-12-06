from fractions import Fraction as F
from hashlib import sha256
from runpy import run_path
from sys import argv

f = run_path(argv[1])
E,S,BASE,pell = (f[k] for k in ("E","S","BASE","pell"))
assert sha256(repr((E,S,BASE)).encode("ascii")).hexdigest() == (
    "9b254a4e3e28856666a9993ff6d4da89c555ead21e78852a1a4f4af3fe936d31")
assert E%64 == S%64 == 0 and BASE[0]%2 == 1 and BASE[1]%2 == 0
assert pell(E,5) == (1,3) and pell(S,5) == (1,0)

def val(x,p):
    x = F(x)
    a,b = x.numerator,x.denominator
    assert a
    n = 0
    while a%p == 0:
        a //= p
        n += 1
    while b%p == 0:
        b //= p
        n -= 1
    return n

def red(x,m):
    x = F(x)
    return x.numerator*pow(x.denominator,-1,m)%m

def param(s):
    return (20*(1-10*s-19*s*s)/(1+s*s),
            100*(1+4*s-s*s)/(1+s*s))

def Q(k,x):
    return 17600*x*x-2*k*(x*x+178*x+1)-k*k

base = F(-603,971)
assert param(base) == (F(-44240,26129),F(-3525640,26129))
assert val(param(base)[1],5) == 1 and red(base,25) == 7

M = 53**2*79*83*107
N = 5*M
A = red(base,M)
B = 1000*N+1
for j,want in ((0,877495463305),(1,879466254896)):
    c = A+M*((j-A)*pow(M,-1,5)%5)
    a = c+N*((9*B//100-c)//N)
    s = F(a,B)
    assert a == want and B == 9853957955001 and red(s,5) == j
    k,y0 = param(s)
    assert -2<k<0 and (k+180)**2+y0*y0 == 50000
    assert val(y0,5) == 2 and val(k,53) == -1
    assert pell(2*S,53) == (1,0) and pow(52,26,53) == 1

    for p,r,point in ((79,31,(9,51)),(83,1,(56,75)),(107,6,(59,32))):
        assert (r*r-250)%p == 0
        assert pell(2*S,p) == (1,0) and pell(2*E,p) == point
        x,z = point
        assert all(pow(red(Q(k,(x+e*r*z)%p),p),(p-1)//2,p)==1
                   for e in (-1,1))

    for t in (0,1):
        x,z = pell(E+S*t,5**5)
        assert (x%5,z%5) == (1,3)
        C = 17600-4*k-k*k
        constant = y0*y0+C*500*z*z
        radical = (17600+k*k)*2*x*z
        assert val(radical,5) == 3
        assert red(constant/625,5) == (0 if j==0 else 3)
    print(s, "old four gates pass; 5-adic residue", 0 if j==0 else 3)