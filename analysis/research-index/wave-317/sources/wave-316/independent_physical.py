"""Independent directed arithmetic for both literal physical parameter tuples."""
from fractions import Fraction as F
from math import isqrt


def log_bounds(x):
    x = F(x)
    e = x.numerator.bit_length() - x.denominator.bit_length()
    if x < F(2)**e:
        e -= 1
    assert e >= 0

    def series(value):
        z = (value - 1)/(value + 1)
        assert 0 <= z <= F(1, 3)
        lower = 2*sum(z**k/k for k in range(1, 145, 2))
        return lower, lower + 2*z**145/(145*(1-z*z))

    low, high = series(x/F(2)**e)
    base_low, base_high = series(F(2))
    return low + e*base_low, high + e*base_high


def prime(n):
    return n > 1 and all(n % d for d in range(2, isqrt(n)+1))


def divisors(n):
    result = []
    for d in range(1, isqrt(n)+1):
        if n % d == 0:
            result.extend((d, n//d))
    return sorted(set(result))


def base_clock(p, b):
    if p == b:
        return None
    k = next(d for d in divisors(p-1) if pow(b, d, p) == 1)
    v = 1
    while pow(b, k, p**(v+1)) == 1:
        v += 1
    return k, v


def first_missing(p, Z):
    e = 1
    while p**e <= Z:
        e += 1
    return e


def q_exponent(p, Z, H3, H5):
    e = first_missing(p, Z)-1
    if p == 2:
        assert 2**(e-1) > max(H3, H5)
        return e
    for b, H in ((3,H3),(5,H5)):
        clock = base_clock(p,b)
        if clock is not None:
            k,v = clock
            if k <= H:
                while k*p**max(0,e+1-v) <= H:
                    e += 1
    return e


def tail_abel(P, Z, l2, u2, zl, zu):
    t = (P.bit_length()-1)*l2
    lower = (P.bit_length()-1)*u2
    error = (F(3,2)/t**2+F(1,2)/zl**2+1/t-1/zu)/840
    assert error < F(4,10**5)
    grid = 10**24
    ratio_up = F((zu*grid/lower).__ceil__()+1,grid)
    return log_bounds(ratio_up)[1]/2+error


inert = [p for p in range(7,35802,4) if prime(p)]
assert len(inert) == 1913
assert base_clock(11,3) == (5,2)
l2,u2 = log_bounds(2)
assert F(693147,10**6) < l2
assert log_bounds(105)[1] < 5
for L,Z,H3,H5,T,depths,slack_floor in (
    (2,5*2**47,3600**2,2300**2,49,(21,12),6211630109666),
    (93,2**55,4850**2,2700**2,50,(23,13),13586337792767),
):
    zl,zu = log_bounds(Z)
    K = F(167,500)*H3**2 + F(49,100)*H5**2
    C = F(693147,10**6)*L*2**50
    c = F(99,100)*C
    P = 2**T
    assert 32 < zl < zu < 39 and 3**31 <= Z and 2**24 < P < Z
    assert 2/(840*zl)+F(5,Z) < F(1,10000)
    assert F(1,1152)-1/(840*zl) > 0
    assert c >= 2**50 and c > 2*zu+140 and c*c > 9*Z
    assert F(621,1000)*c > Z and K/((Z-1)*zl) < F(1,100)
    assert F(L*2**50,2**13) > 4*60011+400
    slack = C/2-F(1001,1000)*Z-K-230*u2
    assert slack > slack_floor
    for b,a,d in ((3,F(91,100),3),(5,F(621,1000),1)):
        assert (a*c+d+1)*log_bounds(b)[1]+log_bounds(4)[1] < c
    assert (1+F(20*37**2,9*2**50))*(32+F(240,2**50))*F(50,27)*F(50,157)**2 < F(61,10)
    assert F(891,1850)*(2-zl)+F(89,375)*zl < 0
    assert F(761,100)*zu < (19*F(99,100)-F(1,10**12))**2
    assert F(15,37)*F(8*10**9,8*10**9-1)*(F(297,250)+F(86,125*22))*F(10003,10000) < F(1,2)
    bound = tail_abel(P,Z,l2,u2,zl,zu)+K/(Z*zl)
    assert bound < F(47,500)
    clock_primes = sorted(set([2,3,5,17]+inert))
    answers = [q_exponent(p,Z,H3,H5) for p in clock_primes]
    baseline = [first_missing(p,Z)-1 for p in clock_primes]
    assert tuple(answers[clock_primes.index(p)] for p in (5,17)) == depths
    assert answers == baseline
    for p,base_list in ((5,[3]),(17,[3,5])):
        for b in base_list:
            assert base_clock(p,b) == (p-1,1)
            assert (p-1)*p**(first_missing(p,Z)-1) > max(H3,H5)
    tags = tuple((r**32).bit_length()-1 for r in ((Z-1)//2,H3,H5))
    assert all(a <= b for a,b in zip(tags,(1887,960,904)))
    assert isqrt(2**(2*T)) == P and 2*T >= 40+17
    if L == 2:
        assert zl > 34
        deficit = F(2**50-Z,2)-F(2**50+Z,840*34)-K
        bad = F(9999,10000)*3**31-2**49*u2
        assert deficit > 140*10**12 and bad > 223*10**12
        psi = F(10001,10000)+35*(F(1,2**24)+F(60,2**32))
        print("L=2 old physical cutoff missing log-mass",int(deficit),
              "L=1 architecture excess",int(bad))
    else:
        assert zl > 38
        bad = F(9999,10000)*Z-92*2**49*u2
        assert bad > 126134222311256
        psi = F(10001,10000)+F(51,50)*(F(1,2**27)+F(60,2**36))
        print("L=92 architecture excess",int(bad))
    assert psi < F(1001,1000)
    print("L",L,"signed projection",T,"anchor breakpoint",50,"reservoir tags",tags,
          "marker depths",depths,"recomputed primary parts",len(answers),
          "upper terminal mass millionths",(bound*10**6).__ceil__(),"lattice slack",int(slack))

# The anchor argument uses an actual sparse support and a positive weighted sum.
anchors = [(47,F(1,10)), (71,F(1,7)), (193,F(1,11)), (263,F(1,19))]
factor, threshold = F(4,5),256
aggregate = lambda predicate: sum(w for p,w in anchors if predicate(p))
assert (aggregate(lambda p:p<=threshold)*factor+aggregate(lambda p:p>threshold)
        ==factor*aggregate(lambda p:True)+(1-factor)*aggregate(lambda p:p>threshold))

# The literal shift translates each endpoint and preserves the count, including repeats.
labels = [3**j+5**k for j in range(4) for k in range(3)]
assert labels.count(28) == 2 and len(labels)==12
for X in map(F,("101","401/4","403/4","1000003/8","1189/8","10401/2")):
    NX = (2*X).__floor__()-X.__floor__()
    assert abs(NX-X) <= F(1,2)
    for shift in labels:
        assert (2*X-shift).__floor__()-(X-shift).__floor__() == NX
    if X == F(401,4):
        assert NX==100 and X/NX==F(401,400)
print("negative full-projection control, positive actual anchor sum, both shifted floors and repeats checked")
