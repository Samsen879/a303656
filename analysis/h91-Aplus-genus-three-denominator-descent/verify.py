from fractions import Fraction as F
from math import gcd, isqrt

def D(x):
    return x*x-6160*x+9487500

k = 3036
# Polynomial of degree at most three after substituting y^2=x*D(x).
for x in range(4):
    assert x*D(x)+k*k+(6160-x-k)*(x-k)**2 == k*(x+D(x))
assert D(0) == 9487500 and D(3080) == 1100

def mod(q, m):
    q = F(q)
    return q.numerator * pow(q.denominator, -1, m) % m

def vp(n, p):
    assert n
    e = 0
    while n % p == 0:
        n //= p
        e += 1
    return e

def quartics(t):
    t = F(t)
    X, Y = 1-3*t*t, 2*t+t*t
    f, g = X*X-3*Y*Y, (2*X+Y)*Y
    return (4*f-7*g)/4, f-F(17,10)*g, g, 1+t+3*t*t

def root_near_one(q, p, depth):
    root, m = 1, p
    assert mod(q, p) == 1
    for _ in range(1, depth):
        m2 = m*p
        digit = ((mod(q, m2)-root*root)//m)*pow(2*root, -1, p) % p
        root += digit*m
        assert (root*root-mod(q, m2)) % m2 == 0
        m = m2
    return root

p = 89
for t, expected in ((-10*p*p, 2), (p, 1)):
    a2, b2, g, N = quartics(t)
    assert g/(4*t) == 1+F(3,2)*t-2*t*t-F(5,4)*t**3
    a = root_near_one(a2, p, 4)  # a = A/2
    b = root_near_one(b2, p, 4)
    x = 3036*a2/b2
    y = 3036*a*N*N*F(1,b**3)
    assert mod(x, p) == mod(y, p) == 3036 % p
    for center, depth in ((3036, expected), (3125, 1)):
        diff = x-center
        assert vp(diff.numerator,p)-vp(diff.denominator,p) == depth
    normalized = b2*(1+a*b/N**2)/2/(g/(4*t))
    assert mod(normalized,p) == 1  # equals -(t/10)*J in the lift

# A dyadic control in class +1, with t = -10*4^2.
a2, b2, g, N = quartics(-160)
assert mod(a2,32) == mod(b2,32) == 1
assert mod(N,16) == 1 and mod(g/(-640),8) == 1

# Bounds at n=33, followed by the exact finite remainder.
assert 2*(33**4+1540)-1 > 1540**2+275
assert 2*(5*33**4+308)-1 > 308**2+11
assert 25+3080*33**4-11*33**8 < 0
for n in range(1,33):
    if gcd(n,110) != 1:
        continue
    for minus, plus in ((1,n),(n,1)):
        for k0 in (1,5):
            value = 3080*n**4+k0*k0*plus**8-(275//(k0*k0))*minus**8
            assert value <= 0 or isqrt(value)**2 != value

print("Translation, local controls, and unmixed denominator exclusion verified")
