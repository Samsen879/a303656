from fractions import Fraction as F
from math import gcd, isqrt

beta, y, D = map(F, (".115", ".380", ".470"))
lam = F(38, 53)
assert 4*beta < D and D + F(".012") < F(".493")
assert lam*(4-F(".990")/y) == 1
I = sum((1-v/y)/(v*min(3, (D-v)/beta))/1000
        for i in range(115, 380) if (v := F(i, 1000)))
assert I < F(11, 50) and lam*I < F(4, 25)
print(I*10**6//1, F(1, 4)-F(4, 25))

X = 2**67
s, t = 3**4+5**5, 3**10+5**5
C, R, e = 557*1087, 29*15889*727, 11*17
assert (s-t) % 9 == 0
h = (s-t)//9
M = 168*C*e
P = e*(127*pow(e, -1, 168) % 168)
a = (h+C*P)*pow(R, -1, M) % M
assert gcd(a, M) == 1 and R % (C*e) == h*pow(a,-1,C*e) % (C*e)
lo, hi = (X-t)//(9*R), (2*X-t)//(9*R)
r2 = 84018495079
p = (R*r2-h)//C
n = t+9*R*r2
assert lo < r2 <= hi and r2 % M == a and r2 % 4 == 3
assert p % 168 == 127 and p % e == 0 and n == s+9*C*p
assert (n % 216, n % 7) == (11, 2)
assert gcd(C,R) == gcd(C*R,h) == 1
assert all(all(v % f for f in range(2, isqrt(v)+1))
           for v in (557,1087,29,15889,727,11,17,r2))
print(M, a, lo, hi, r2, n)
