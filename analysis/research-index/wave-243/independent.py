from fractions import Fraction as F
from math import isqrt
from collections import Counter

GRID = 10**18

def ceil(value):
    return -(-value.numerator // value.denominator)

def floor_root(n, k):
    value = 1 << ((n.bit_length() + k - 1) // k)
    while True:
        next_value = ((k - 1) * value + n // value**(k - 1)) // k
        if next_value >= value:
            assert value**k <= n < (value+1)**k
            return value
        value = next_value

def gate(s, head, expected):
    x = 1 << s
    z = x // 16
    w = floor_root(z**4, 5)
    x34 = isqrt(isqrt(x**3))
    q = (104*(z+w)+25*x)*F(1,69)
    c = F(2*x,3)
    assert F(x,2)-q > 230 and x-2*q > 230 and x-q > 70
    assert F(x,32) > 100 + 10*2**33+220
    assert z >= 2**90 and F(69,100)*(s-4) >= 64
    assert 9**4*x**7 > 28**7*10**84
    assert w >= isqrt(z)
    assert F(123,10)**2 > F(51,50)*F(23,20)*max(128,F(25,36)*(s-1))
    beta = F(271772074279126736580-759407019371064967,10**24-291803558458345998)
    t = F(75,2**24)
    assert F(225,8)*t*F(123,10) <= F(23,4)*beta
    phi = F(1921,1000)*F(25,36)*(s-4)*(F(25,3)/c+F(1475,216)/c**2)
    assert phi < F(1,16)
    r = (24*(F(19291,100*x34)+F(5,w)+F(5,4*z))+F(3936,25*z))*F(2500,24649)
    r += (20000*(1+F(25*s,18))+512)/c
    f, eps = 1+F(1,GRID),F(1,2**220)
    square_ticks = GRID*f*(r+phi+3*eps)/t**2
    signed_scale = 2*GRID*f/t
    base_ticks = square_ticks+3*eps*signed_scale
    radicand = F(225,10**6)*phi
    # Algebraic comparisons certify the exact ceiling without approximating sqrt.
    for k in (expected-1,expected):
        assert k > base_ticks
    assert ((expected-1-base_ticks)/signed_scale)**2 < radicand
    assert radicand < ((expected-base_ticks)/signed_scale)**2
    signed = expected-ceil(square_ticks)
    # Compute the actual separate ceiling by a second exact bisection.
    lo, hi = 0, expected
    while hi-lo > 1:
        m = (lo+hi)//2
        cutoff = m/signed_scale-3*eps
        if cutoff > 0 and cutoff**2 >= radicand:
            hi = m
        else:
            lo = m
    assert hi in (signed,signed+1)
    cap = head+expected+2
    print(s, expected, ceil(square_ticks), hi, cap, 224202369437801-cap)

assert F(59,100)*F(159,100) < F(999,1000)*F(98,100)**2
assert F(19801,5890) < F(7,2)
assert F(16,9)*F(7,2)**3 < (9-F(1,1000))**2
assert F(187,100)**7*9**4 < 7**7
assert 28**3 < F(49,4)**4
abel = F(1000001,1000000)*F(49,3)*F(49,4)*(F(9,10)+F(16,320))
assert abel < 191
assert F(9,5)/(1-4*F(1000001,1000000)/64) < F(1921,1000)
gate(100,224201493278458,865252873)
gate(101,224201827084073,542079665)

for p, expected in [(13,(15,36,18)),(271,(5610,3051,3072)),(43,(72366,72366,72366))]:
    g,h = ({pow(base,i,p) for i in range(p-1)} for base in (3,5))
    def differences(a,b):
        return Counter((x-y)%p for x in a for y in b)
    aa,bb = differences(g,g),differences(h,h)
    assert (sum(v*v for v in aa.values()),sum(v*v for v in bb.values()),
            sum(v*bb[d] for d,v in aa.items())) == expected
    print("ordered-difference energy",p,expected)

# Independent original-coordinate norm test and unique inert stripping.
for m in range(1,5000,2):
    coordinate = any(x*x+isqrt(m-x*x)**2==m for x in range(isqrt(m//2)+1))
    r,d,p = m,1,3
    while p*p <= r:
        if p%4==3:
            while r%(p*p)==0:
                r//=p*p
                d*=p
        p+=2
    primitive = r%4==1 and all(r%j for j in range(3,r+1,4))
    assert coordinate==primitive and m==d*d*r
print("Independent odd primitive norm control passed")
