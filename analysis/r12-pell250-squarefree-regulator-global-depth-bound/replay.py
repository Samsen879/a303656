from fractions import Fraction
from math import isqrt, prod

R = 325711910198085528830610062016471656069548792375596036800256126308953374926215221730060151779947206951341890575036256
M = 1094676699539239024746596407024893750462971190055258714090303594983547356450906265233693200632403762672822004586418400
p = 79
beta = (39480499, 2496966)

def mul(a, b, D):
    x, y = a
    u, v = b
    return x*u+D*y*v, x*v+y*u

def power(a, n, D, mod=None):
    def step(x, y):
        xy = mul(x, y, D)
        return xy if mod is None else tuple(t % mod for t in xy)
    b = (1, 0)
    while n:
        if n & 1:
            b = step(b, a)
        a = step(a, a)
        n //= 2
    return b

def pell_unit(D):
    a0 = isqrt(D)
    m, den, a = 0, 1, a0
    x0, x, y0, y = 0, 1, 1, 0
    while True:
        x0, x, y0, y = x, a*x+x0, y, a*y+y0
        if x*x-D*y*y == 1:
            return x, y
        m = den*a-m
        den = (D-m*m)//den
        a = (a0+m)//den

def A(k, n):
    y, _ = power(beta, 2*(R+M*k), 250, n)
    return (y*y+74)*pow(75, -1, n) % n

for h, d, factors in ((1, 157, (157,)), (2, 12481, (7,1783))):
    q = p**h
    e = 158 if h % 2 else 2
    x = p**(h//2)
    assert e*x*x-1 == d == prod(factors)
    assert len(set(factors)) == len(factors)
    assert all(all(f%i for i in range(2,isqrt(f)+1)) for f in factors)
    eps = (4*q-1, 2*x)
    assert pell_unit(e*d) == eps
    a, b = power(eps, (p-1)//2, e*d)
    xn = x*a+d*b
    v = h//2+1
    assert xn % p**v == 0 and xn % p**(v+1) != 0 and xn > p**v

    k = 0
    for j in range(2*h):
        n = p**(j+2)
        wanted = 54*q*q if j == 2*h-1 else 0
        digit, = [b for b in range(p) if A(k+b*p**j,n) == wanted]
        k += digit*p**j
    assert A(k,p*q*q) == 54*q*q
    print("native h,d,k:", h,d,k, "auxiliary fundamental unit:", eps)

assert 2**387 < R < 2**388 and 388*7 < 2720
assert Fraction(7,5)*30**6*81*Fraction(7,4)*16*Fraction(12,5) < 6*10**12
assert 4*6*10**12*Fraction(26,25)+1 < 3*10**13
assert 8*9 < 13**2 and 632*9 < 13**4
assert 3**2*8 < 9**2 and 5**2*632 < 126**2
assert 3*10**13*2*(2+20*126) < 16*10**16
assert 3*10**13*2*(2+20*9) < 11*10**15
assert 16*10**16*10**92*272**3 < R
assert 11*10**15*10**93*272**3 < R
assert 2*79**2 > 100**2
assert 6*10**13*79**50*(5*50+3)*(6*50+3)*272 < R

g,n = 1209556,4259**2
assert R%g == 40 and M%g == 0 and power(beta,g,250,n) == (1,0)
z = power(beta,80,250,n)[1]
assert (2*(500*z**4+180*z*z)+73)%n == 4259*4017
print("uniform margins and frozen e=73 verified")
