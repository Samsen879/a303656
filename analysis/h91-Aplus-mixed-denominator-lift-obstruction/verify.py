from fractions import Fraction as F
from math import isqrt

k = 3036
def D(x):
    return x*x - 6160*x + 9487500

# Degree-four sign identity.
for x in range(5):
    assert (x+k)**2*D(x) - x*(88*x-90*k)**2 == (
        (x-k)**2*((x-880)**2+8713100)
    )
squares16 = {x*x % 16 for x in range(16)}
assert all(D(x) % 16 not in squares16 for x in (0, 1, 100, 121, 12100))

minus, plus = 2, 31*89
n = minus*plus
R0, R1 = 275*minus**8, plus**8
K = R1-R0+3080*n**4
X, W = F(K,n**4), F(R1+R0,n**4)
assert W*W == D(X)
assert isqrt(K)**2 != K
assert K % 16 == 1  # exactly the 2-adic unit fourth-power class
for p in (5, 11, 31, 89):
    # Unit roots lift because the derivative 4*m^3 is a unit.
    assert any(m**4 % p == K % p for m in range(1,p))

def mod(q, p):
    q = F(q)
    return q.numerator * pow(q.denominator, -1, p) % p

def secant_values(m):
    t = F(n*n,m*m)  # 1/r in the local lift
    h = (W/X-t)/(1-k/X)
    M = -((1+k/X)*h+89*t)/(1-k/X)
    return h, M

m = next(m for m in range(1,128,2) if (m**4-K) % 128 == 0)
h, M = secant_values(m)
assert mod(M,32) == 31
assert mod(1-44*(h*h-1),32) == 1

for p, passes in ((31,False), (89,True)):
    m = next(m for m in range(1,p) if m**4 % p == K % p)
    h, M = secant_values(m)
    C, R = -M, 1-44*(h*h-1)  # W > 0 fixes the global sign
    guard = mod(F(2200)/(C*(C-R)),p)
    assert mod(C,p) == p-1 and mod(R,p) == 1
    assert guard == 1100 % p
    assert (pow(mod(C,p),(p-1)//2,p) == 1) == passes
    assert (pow(guard,(p-1)//2,p) == 1) == passes

print("Mixed A+ lift controls verified")
