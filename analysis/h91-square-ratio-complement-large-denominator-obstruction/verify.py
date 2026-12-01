from math import gcd, isqrt, prod
E = 41727590255994152395974896627574877627334902128267611928100312006972419171644145624342111054124697470840560847081467102869533985119617563953294681093048555220373247636426289208091293312252469726466717984530135124420184919406786112
S = 13557249243835102654962881365632741397328975010041762070714200611984906169383349094956902657776044416463154170255389980017340162916018631246658692694005310771719697159385652706447427305437608487430478111241299753405663208700172108483460174400
BASE = (39480499, 2496966)
def mul(a,b,m=None):
    x,y=a; u,v=b
    p,q=x*u+250*y*v,x*v+y*u
    return (p,q) if m is None else (p%m,q%m)
def pell(k,m=None):
    base=BASE; r=(1,0)
    for b in reversed(bin(k)[2:]):
        if b=='1':
            r=mul(r,base,m)
        base=mul(base,base,m)
    return r
def W(z):
    return 100*z**4+36*z*z+5
D = 1439**2 * 2017
t0, L = 957018684, 3030034285770047
p = 3061
assert all(q % d for q in (1439, 2017, p) for d in range(2, isqrt(q)+1))
assert gcd(D, p) == 1 and p % 4 == 1
t, step = t0 + 262*L, L*1531*p
assert (t, step) == (793868983828770998, 14199925406524176330377)
for q, value in ((1439**3, 1232*1439**2), (2017**2, 1186*2017),
                 (p*p, 1303*p)):
    assert pell(S*step, q) == (1, 0)
    assert W(pell(E+t*S, q)[1]) % q == value
assert pow(44, (p-1)//4, p) == p-1
assert pow(3, (p-1)//2, p) == 1
assert W(pell(E+205*S, 1439**2)[1]) % 1439**2 == 276*1439
assert pell(E, 11) == pell(S, 11) == (1, 0)

X1, Z1 = BASE
assert E >= 2 and W(2*X1*Z1)//D > (25*D)**2 * 10**27

# Actual centered auxiliary, with unequal norm squareclasses.
z, d, u, h, r = 22, 1233, 19013, 2390, 6741
c, k = 50*z*z+9, 25*d+4*h
assert W(z) == d*u and r*r == 11+h*u and 0 < 2*r < u
assert (c, 2*r) == (97*193+98*56, 98*193-97*56)
assert u*k == c*c+4*r*r and isqrt(u*k)**2 != u*k
assert 348**2+10821**2 == 5*W(z)

# Exact square-ratio auxiliary outside the centered interval.
z, d, u, r, s, s1 = 30, 2190065, 37, 56272500, 9, 225090009
c = 50*z*z+9
assert d*u == W(z) and s*s1 == c*c and s1-s == 4*r
h, rem = divmod(r*r-11, u)
assert rem == 0 and (s+s1)**2 == 4*u*(25*d+4*h)
assert 2*r > u