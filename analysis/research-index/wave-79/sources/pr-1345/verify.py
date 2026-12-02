from fractions import Fraction as F
from math import isqrt

X, s = 2**48, 3**4 + 5**5
for n, a, q, p, outer in [
    (480764180700155, 557, 1087, 88227679, True),
    (290450880777395, 15017, 4099, 524287, False),
]:
    assert X < n <= 2*X and n % 216 == 11 and n % 7 == 2
    assert n-s == 9*a*q*p and a % 4 == 1 and q < p
    assert p % 4 == q % 4 == 3
    assert all(all(r % d for d in range(2, isqrt(r)+1))
               for r in (a, q, p))
    if outer:
        assert X**501 <= p**1000 <= X**990
        assert q**1000 >= X and (p*q)**100000 <= X**99999
    else:
        assert X**510 <= (p*q)**1000 <= X**998
        assert p**1000 <= X**499
    print(n, (n-s)//9)

M = 10**8
S = 0
root_delta_upper = isqrt(M*M//100000) + 1
for j in range(502, 991):
    root_lower = isqrt((999-j)*M*M//1000)
    S += 4000*(root_lower-root_delta_upper)//j

T = 0
a = F(499, 1000)
for j in range(45, 700):
    sl = 1-F(j, 1000)**2
    sr = 1-F(j+1, 1000)**2
    z = int((2*a-sl)*M/sl)
    power, log_lower = z, 0
    for k in range(64):
        log_lower += 2*power//(2*k+1)
        power = power*z*z//(M*M)
    T += int(2*(2*sr-1)*log_lower/sr)

assert F(S+T, 1000*M) > F(171, 100)
print(S, T)

