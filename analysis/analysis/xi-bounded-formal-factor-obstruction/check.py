from math import gcd, lcm

H, B, E = 31824, 1 << 240, 1 << 24

def mul(z, w):
    a, b = z
    c, d = w
    return a*c-b*d, a*d+b*c

def cj(z):
    return z[0], -z[1]

def sub(z, w):
    return z[0]-w[0], z[1]-w[1]

def norm(z):
    return z[0]**2+z[1]**2

def div(z, w):
    a, b = mul(z, cj(w))
    n = norm(w)
    assert a % n == b % n == 0
    return a//n, b//n

z = (13, 4)
assert mul((2, 1), (6, -1)) == z
assert mul(z, z) == (153, 104)
assert H == lcm(306, 208) and H//306 == 104 and H//208 == 153
assert H % 9 == 0 and H % 27 != 0
pi5 = (2, -1)
assert norm(pi5) == 5 and norm(cj(z)) == 185
assert div(cj(z), pi5) == (6, 1)
assert any(v % 5 for v in mul(z, cj(pi5)))
assert [(j,k) for j in range(71) for k in (0,1,2)
        if j+108*k == 143] == [(35,1)]
assert 3**15 <= E < 3**16

def bounds(x):
    # Evaluation dominance and separation for the two-sided box.
    assert x > 4*B+1
    assert H*287*2*B*B + E*E*153 < x
    assert x*x > 64*104**2*(4*B)**2
    assert x*x > 16*E*E
    # One-sided pseudo-remainder, 286 - 143 + 1 steps.
    assert 4*E*185*9**144 < x

def coefficient_box(z, denominator):
    assert max(map(abs, z)) <= B and 1 <= denominator <= E

def control(n):
    x = 3**n
    bounds(x)
    b, c, T = x**143, x**35, x**108
    A, B0 = (b*b-c*c)//2, (b*b+c*c)//2
    assert A%104 == B0%153 == 0
    xi = (B0//153, -(A//104))
    plus = (13*(T+1), 4*(T-1))
    minus = (13*(T-1), 4*(T+1))
    raw = (104*(x**216+1), -153*(x**216-1))
    assert mul((H,0), xi) == mul((x**70,0), raw)
    assert mul((0,-1), mul(plus,minus)) == raw

    # Known norm-353 Gaussian factor, used only as a control.
    pi = (8,-17)
    assert norm(pi) == 353
    a, d = mul((32,8),pi), (104,-26)
    for coefficient in (z,tuple(-v for v in cj(z))):
        coefficient_box(mul(coefficient,cj(a)),3*norm(a))
    for coefficient in (z,cj(z)):
        numerator = mul((0,-1),mul(mul(coefficient,pi),cj(d)))
        coefficient_box(numerator,3*norm(d))

    gbar = div(mul((x**35,0),minus),mul((3,0),a))
    f = div(mul((0,-x**35),mul(plus,pi)),mul((3,0),d))
    g = cj(gbar)
    assert mul(gbar,f) == xi
    D = norm(g)
    U,r = divmod(185**2*D+norm(f),2)
    assert r == 0 and b**4 < U*U <= 2*b**4+25
    assert U%64 == 27 and U%3**(2*(35*n-15)) == 0
    for t,direction in ((b,(-153,104)),(c,(153,104))):
        w = mul(direction,g)
        coordinate = div(sub(mul(w,w),mul(f,f)),(2,0))
        assert norm(coordinate) == U*U-t**4

    primes = (73,1181,29,5501,53,956353,5301533)
    labels = (20748,45220,13260,184756,15708,20020,12540)
    hits = tuple(p for j,p in enumerate(primes,1) if all(
        (v%p==0)==bool((i&j).bit_count()%2) and v!=0
        for i,e in enumerate(labels,1)
        for v in [(U*U-pow(3,e,p*p))%(p*p)]))
    assert not hits
    print("genuine height control",n,D.bit_length(),U%3,U%64,hits)

control(323)
M = lcm(H,3*1088*353,3*(104**2+26**2))
while M%3 == 0:
    M //= 3
period = next(k for k in range(1,20000) if pow(3,108*k,M)==1)
assert period == 1144
control(323+2*period)
