from fractions import Fraction as F
from math import isqrt
from math import gcd, lcm, prod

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
    q = (104*(z+w)+F(55*x,2))*F(1,69)
    c = F(2*x,3)
    assert F(x,2)-q > 230 and x-2*q > 230 and x-q > 70
    assert F(x,32) > 100 + 10*2**33+220
    assert z >= 2**90 and F(69,100)*(s-4) >= 64
    assert F(51,10)**4*(F(11*x,190))**7 > (F(11,10)*10**12)**14
    assert w >= isqrt(z)
    assert F(123,10)**2 > F(51,50)*F(23,20)*max(128,F(25,36)*(s-1))
    beta = F(271772074279126736580-759407019371064967,10**24-291803558458345998)
    t = F(75,2**24)
    assert F(225,8)*t*F(123,10) <= F(23,4)*beta
    phi = F(193,100)*F(25,36)*(s-4)*(F(25,3)/c+F(1475,216)/c**2)
    assert phi < F(1,16)
    r = (24*(F(909,10*x34)+F(5,w)+F(5,4*z))+F(3936,25*z))*F(2500,24649)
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

low_a, low_b, low_c = F(999999,10**6),F(9989,10**4),F(24199,10**4)
d = F(141,100)
assert d + d*d/2 < low_a*low_b*low_c
assert (F(3419,1000)+F(1,10**8))/(d-F(1,10**6)) < F(243,100)
assert F(16,9)*F(243,100)**3 < (F(51,10)-F(1,10**6))**2
packing = F(51,50)+F(7,20)*F(121,100)+F(1,2)*F(100,121)
assert packing**7 * F(51,10)**4 < F(19,4)**7
assert F(190,11)**3 < F(17,2)**4
assert F(1000001,1000000)*F(133,12)*F(17,2)*F(19,20) < 90
for factor, bound in [(1,F(193,180)),(2,F(23,20))]:
    a=F(22,5)*F(1000001,1000000)*factor/64
    exp_up = sum(a**k/prod(range(1,k+1)) for k in range(7)) + a**7/(5040*(1-a/8))
    assert exp_up < bound
gate(99,224201493278458,837571817)
gate(100,224201827084073,536912073)

def factor_integer(m):
    factors=[]
    for p in range(2,isqrt(m)+1):
        while m%p==0:
            factors.append(p)
            m//=p
        if p*p>m:
            break
    return factors+([m] if m>1 else [])

ns=2730613427
modulus=216*prod((7,19,31,11,71,379,271,1567,163,811,431,827,2287))
assert ns%(216*prod((7,19,31,11,71)))==644012603
remainders=[ns-3**c-5**8 for c in (12,18)]
assert gcd(*remainders)==1
factor_rows=[factor_integer(m) for m in remainders]
assert factor_rows==[[9391,290671],[16427,142619]]
assert all(gcd(m,modulus)==1 for m in remainders)
assert all(p>=5950 and p%4==3 for r in factor_rows for p in r)
print("physical parity overlap", factor_rows)

def enumerate_bad(p, shift, depth):
    mod=p**depth
    odd=0
    unknown=0
    def v(r):
        if r==0:
            return depth
        count=0
        while r%p==0:
            count+=1
            r//=p
        return count
    for x in range(mod):
        a,b=v(x),v((x-shift)%mod)
        odd += (a<depth and a%2==1) or (b<depth and b%2==1)
        unknown += (a==depth or b==depth) and not (
            (a<depth and a%2==1) or (b<depth and b%2==1)
        )
    return F(odd,mod),F(odd+unknown,mod)

def good(p,v):
    j=F(p-1,p+1)
    for _ in range(v):
        j=F(p-1,p+1)+j/p
    return j

for p, max_depth in [(3,7),(7,5),(43,3),(947,2)]:
    for v in range(min(max_depth,4)):
        lower,upper=enumerate_bad(p,p**v,max_depth)
        assert lower<=1-good(p,v)<=upper
G=1+sum((1-good(p,v))/good(p,v) for p,v in [(43,1),(947,0)])
assert 1/G==F(19866,20381)
print("prime-power parity brackets and quadratic optimum",1/G)
