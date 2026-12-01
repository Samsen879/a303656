"""P1 independent exact certificate; Python standard library only.

This checks numerical hypotheses, not the infinite mathematics.  The proof is
in the accompanying report.  Unlike the first verifier, logarithms use the
positive -log(1-t) series and pi uses Machin's identity.
"""
from fractions import Fraction as F
from math import gcd, isqrt


def logbox(x):
    x, e = F(x), 0
    while x >= 2:
        x /= 2
        e += 1
    while x < 1:
        x *= 2
        e -= 1

    def reduced(y):
        t = 1 - 1/y
        lo = sum((t**j/j for j in range(1, 121)), F())
        return lo, lo + t**121/(121*(1-t))

    lo, hi = reduced(x)
    a, b = reduced(F(2))
    return lo+e*(a if e >= 0 else b), hi+e*(b if e >= 0 else a)


def atanbox(x):
    lo = sum(((-1)**j*x**(2*j+1)/(2*j+1) for j in range(40)), F())
    return lo, lo+x**81/81


a, b = atanbox(F(1, 5)), atanbox(F(1, 239))
pi_lo, pi_hi = 16*a[0]-4*b[1], 16*a[1]-4*b[0]
assert F(157, 50) < pi_lo < pi_hi < F(22, 7)

# Elementary rank-two and one-axis packing constants, with explicit rounding.
rank = F(391, 100)
assert F(6, 5)**2*6*logbox(3)[1]*logbox(5)[1] < rank**2
for base, lower, coefficient in [
        (3, F(3339, 10000), F(167, 500)),
        (5, F(4891, 10000), F(49, 100))]:
    h = 10**6
    lb = logbox(base)[1]
    error = lb*(h*logbox(h)[1]+F(3, 2)*h+F(1, 2))
    error += F(base*h, (base-1)**2)
    assert 3*lb/pi_lo**2 + error/h**2 < coefficient
    assert 3*logbox(base)[0]/pi_hi**2-error/h**2 > lower

# Integer-parameter subgroup-intersection proof: all constants are rational.
assert F(793, 1000)**3 < F(1, 2) < F(4, 5)**3
assert 125**3 < 4*99**3
intersection_coefficient = F(15625, 19602)+F(2000, 1249)
assert F(12, 5)-intersection_coefficient == F(196651, 122414490)
assert 2*(F(63, 40)+F(40000, 39999)*F(53, 50)) < F(53, 10)

Z, H3, H5 = 19*2**61, 38000**2, 35000**2
E, A3, c = F(9999, 10000)*Z, F(167, 500), F(12, 5)
r0, aa, bb, alpha = F(15, 37), F(297, 250), F(86, 125), F(7, 9)
Llo, Lhi = logbox(Z)
assert 44 < Llo < Lhi < 52 and Z > 2**64
assert F(1, 420*44)+F(1, 2**64) < F(1, 10000)
assert F(51, 50)*(F(1, 2**32)+F(76, 2**42)) < F(9, 10000)
assert F(45226, 1000) < Llo < Lhi < F(45227, 1000)
K = F(22114, 10**6)
assert F(Z, Z-1)*F(10001, 10000)/Llo < K

# Closed 7/9 Tauberian integral: cap before applying its monotone envelope.
C9 = c**9*A3**3*rank**4/E**7
Clo, Chi = F(16139, 10**19), F(1614, 10**18)
assert Clo**9 < C9 < Chi**9
assert Chi**3 < c**3/max(H3, H5)**4 < F(1, 35801)**3
B = F(41152, 1000)
assert aa*logbox(1/Clo)[1]+bb < B
x = F(157, 225)
assert x-x**3/6 > F(16, 25)  # sin(2pi/9)>16/25
main = K*r0*Chi*(B*F(275, 56)+aa/alpha)

# The zero-difference diagonal is paid separately, not replaced by 1/p.
Cd2 = A3/(min(H3, H5)**2*E)
Cdlo, Cdhi = F(71279, 10**24), F(7128, 10**23)
assert Cdlo**2 < Cd2 < Cdhi**2 < F(1, H3*H5)**2
Bd = F(53065, 1000)
assert aa*logbox(1/Cdlo)[1]+bb < Bd
diagonal = K*r0*Cdhi*(Bd*F(22, 7)+2*aa)
assert logbox(H3)[1] < F(21091, 1000)
powers = F(53, 10)*r0*(aa*F(21091, 1000)+bb)/(
    H3*isqrt(Z)*F(45226, 1000))
baseline = F(9, Z)
# A direct Abel bound even gives <3/Z here; retain the looser frozen payment.
assert 3*r0*F(Z, Z-1)*(aa+bb/40)*F(10003, 10000) < 3 < 9
tail = main+diagonal+powers+baseline
assert tail < F(3, 10**15)

# Native, infinite mixed-family obstruction to a uniform order-ratio discount.
p = 53*2**61+1
assert pow(3, p-1, p) == 1
assert all(gcd(pow(3, (p-1)//q, p)-1, p) == 1 for q in (2, 53))
for base in (3, 5):
    assert pow(base, p-1, p) == 1
    assert all(pow(base, (p-1)//q, p) != 1 for q in (2, 53))
    assert pow(base, 16, 17) == 1 and pow(base, 8, 17) != 1
assert [pow(base, 16, 17**2) for base in (3, 5)] == [171, 205]
assert p > Z and p-1 > max(H3, H5)

print('PASS: independent exact tail certificate')
print('tail_upper_rational =', tail)
print('tail_upper_decimal_display_only =', float(tail))
print('main, diagonal, retained_powers, prime_baseline =',
      *(float(x) for x in (main, diagonal, powers, baseline)))
print('native_omitted_prime =', p)
