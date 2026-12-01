from fractions import Fraction as F
from functools import lru_cache
from math import factorial, isqrt, lcm

G = 10**27
TICKS = 10**18
BASE = 224201585006408

def up(x):
    return -(-x.numerator // x.denominator)

def fourth(x):
    grid = 10**30
    n = isqrt(isqrt(x.numerator * grid**4 // x.denominator))
    return F(n+1, grid)

def root(x, grid=10**30, lower=False):
    k = isqrt(x.numerator * grid**2 // x.denominator)
    return F(k + (not lower), grid)

def log_core(x):
    y = 1 - 1/x
    value = sum((y**j/j for j in range(1,91)), F())
    return value, value + y**91/(91*(1-y))

l2,u2 = log_core(F(2))

@lru_cache(None)
def ln(x):
    x = F(x)
    j = x.numerator.bit_length()-x.denominator.bit_length()
    if x < F(2)**j:
        j -= 1
    a,b = log_core(x/F(2)**j)
    a += j*(l2 if j >= 0 else u2)
    b += j*(u2 if j >= 0 else l2)
    return F(-up(-G*a),G), F(up(G*b),G)

def atan_box(x):
    a = sum((((-1)**j)*x**(2*j+1)/(2*j+1) for j in range(54)), F())
    return a,a+x**109/109

p,q = atan_box(F(1,2)),atan_box(F(1,3))
pi0,pi1 = (4*(p[i]+q[i]) for i in range(2))
assert F(314159,10**5) < pi0 < pi1 < F(22,7)
assert F(693147,10**6) < l2 < u2 < F(693148,10**6)
assert F(1,420*44)+F(1,2**64) < F(1,10**4)
assert F(10001,10000)+F(51,50)*(F(1,2**32)+F(76,2**42)) < F(1001,1000)
assert F(891,1850)*(F(17,10)-44)+F(89,375)*44 < 0

def lcm_coefficient(b,h):
    return ((3/pi0**2+(ln(h)[1]+F(3,2))/h+F(1,2*h*h))*ln(b)[1]
            + F(b,(b-1)**2*h))

assert lcm_coefficient(3,10**6) < F(167,500)
assert lcm_coefficient(5,10**6) < F(49,100)
assert lcm_coefficient(3,1000)+ln(6)[1]/10**6 < F(9,25)
assert 2*ln(1000)[0]-1 > 12 and F(250637,3600000) < F(47,500)
order_lcm = 1
for h in range(1,200):
    order_lcm = lcm(order_lcm,3**h-1)
    if h >= 13:
        assert order_lcm.bit_length()*u2 < F(39,100)*h*h
assert lcm_coefficient(3,200) < F(39,100)


Z = 19*2**61
L,U = ln(Z)
h = 10**6
logh = ln(h)[1]
K = F(167,500)*57500**4+F(49,100)*52200**4+F(34,10)*10**14
assert F(2499,10000)*Z-K > F(2,25)*Z
assert F(3,840)/L < F(1,10000)
infl = K/((Z-1)*L)
cs = root(F(301,500)*U/(1-2*infl),10**6)
A0 = 1/(1-F(291803558458345998,10**24))
V = F(137,20)*(cs/(F(8,225)*A0))**2

def parity_coeff(nu):
    t = ln(3)[1]*(F(2,2**nu)/pi0**2
           +logh**2/(4*l2*h)+5*logh/(8*l2*h))
    return F(up(10**6*(t+F(3,4*2**nu*h))),10**6)

def axis(A,b,j,density):
    H = j*j
    a0,b0 = F(297,250),F(86,125)
    D = A/((density-F(1,10000))*Z)
    x = D*H*H
    hl,hu = ln(H)
    bl,bu = ln(b)
    ql,qh = b0-a0*bu,b0-a0*bl
    B = 9*a0/4
    al,au = B*hl+F(3,2)*(ql-a0),B*hu+F(3,2)*(qh-a0)
    assert 0<x<1 and al>4*B and F(H*j)/b>35801
    low = F()
    for k in range(1,65):
        r = 2*k-F(3,2)
        v = x**k/k*((al if k%2 else au)/r-B/r**2)
        low += v if k%2 else -v
    bracket = 3*a0*ln(1/D)[1]/4+qh-3*a0*pi0/4
    assert bracket > 0
    integral = b*(pi1*root(F(2))*fourth(D**3)*bracket-low/(H*j))
    factor = F(12,37)*F(Z,Z-1)*(density+F(1,10000))/L
    return up((10**18+1)*V*factor*integral)

rows = []
for nu in range(1,5):
    density = F(3,4) if nu==1 else F(1,2**(nu-1))
    rows.append((
        axis(parity_coeff(nu),F(28,9),57500,density),
        axis(F(49,100),F(16,7),52200,density)))
assert rows == [(140461723,269740655),(77986534,227275995),
                (39046523,165734722),(19576522,116769486)]

B = 100000
ok = bytearray(b"\1")*(B+1)
ok[:2] = b"\0\0"
for p in range(2,isqrt(B)+1):
    if ok[p]:
        ok[p*p::p] = bytes((B-p*p)//p+1)

num = den = 1
count = 0
for p in range(13,B+1,4):
    if not ok[p]:
        continue
    odd = p-1
    while odd%2 == 0:
        odd //= 2
    if pow(3,odd,p) != 1:
        num *= p*p-1
        den *= p*p
        count += 1

r = F(den-num,den)
assert count == 3983 and r > F(7682447236,10**12)
assert r*714049642 > 5485648
assert F(5477880)/r < 713038415
for a in (3,5):
    assert pow(a,8,17) != 1 and pow(a,16,289) != 1
assert F(241,4096)/17/(1-F(1,289)) == F(4097,1179648)
