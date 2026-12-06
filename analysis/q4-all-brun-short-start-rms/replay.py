from fractions import Fraction as F
from math import gcd

P, L = 216 * 65, 864 * 65
B, M = 10**56, 50 * L

def lift(n, k):
    return n + (k - n) % M

c1, c2, t0 = lift(8*B, 7), lift(B**18, 7), lift(5*B, 1088817)
a = t0*c1*c2 - 8
b = (a+c1)//2
q, X = a*a+b*b, 25*a*a
assert X < 32*q <= 2*X and gcd(a, b) == 1 and a % 125 == 25
assert 13**2000 <= X < 17**2000
c = (-4*pow(b, -1, a)) % a
e = (4+b*c)//a
assert a*e-b*c == 4
residues = tuple(z % L for z in (a,b,c,e))
weights = {1:F(1), 5:-F(2,3), 13:-F(14,25), 65:F(28,75)}

def height(t, a, b, c, e):
    C, E = c+a*t, e+b*t
    if C % 2 or E % 2:
        return None
    return (36*(a*a+b*b)+C*C+E*E-48)//4

for phase in (73, 181):
    direct, rebuilt = [F(0)]*P, [F(0)]*P
    for t in range(P):
        m = height(t, *residues)
        if m is not None and m % 216 == phase:
            w = F(1, 3) if m*(m+24) % 5 == 0 else F(1)
            direct[t] = w * (F(11,25) if m*(m+24) % 13 == 0 else 1)
    counts = []
    for d, coefficient in weights.items():
        period, count = 216*d, 0
        for t in range(period):
            m = height(t, *residues)
            if m is not None and m % 216 == phase and m*(m+24) % d == 0:
                count += P//period
                for j in range(t, P, period):
                    rebuilt[j] += coefficient
        counts.append(count)
    assert direct == rebuilt and counts == [130,78,40,24]
    t = direct.index(F(11,75))
    m = height(t, a,b,c,e)
    x = F(a*(c+a*t)+b*(e+b*t), 2*q)
    assert m == 9*q-12+F(4,q)+q*x*x
    for lo, hi in ((m-1,m), (m,m+1)):
        symmetric = int(lo<m<hi) + F(int(m==lo)+int(m==hi), 2)
        atom = F(int(m==hi)-int(m==lo), 2)
        assert symmetric + atom == int(lo<m<=hi)
    print(phase, counts, t, direct[t])

assert 1-F(1,40)-F(1,5) == F(31,40)
assert F(3,4)+(1-2*F(1,40))/2 == F(49,40)
for s, saving in ((F(33,40), F(1,160)), (F(5,6), F(1,80))):
    assert -max(-F(1,40), F(49,40)-3*s/2)/2 == saving
