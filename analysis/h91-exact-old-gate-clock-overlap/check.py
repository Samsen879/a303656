from fractions import Fraction
from math import gcd

w = 145136801226917022041956472894336429954
L, D = 4760034221002200000, 44609406249510973
A = (11*w*w + 36*w - 16)//4
u = 5 - 225*w
B = 11*u*u - 7900*u - 16*225**2
E = 63673178337926535237283516974548104468590971956180268895761782331831187018147270800868424261456155019789028981961461379091585847768341

def mul(x, y, m):
    a, b = x
    c, d = y
    return (a*c + 10*b*d) % m, (a*d + b*c) % m

def power(x, k, m):
    out = (1, 0)
    while k:
        if k & 1:
            out = mul(out, x, m)
        x = mul(x, x, m)
        k //= 2
    return out

assert power((3, 1), L*D*E, A*B) == (1, 0)
assert (E % 59, E % 3682787) == (19, 2358548)
assert gcd(E, 217284433) == 1

q, J, g = 3476550929, 944, 9437
assert g == 10*J-3 and 58962**2 < q < 58963**2
bounds = [Fraction(q+1+2*g*58963-b, 4*(q-1)) for b in (0, 8)]
assert bounds == [Fraction(143419331, 434568866),
                  Fraction(573677323, 1738275464)]
assert max(bounds) < Fraction(330027, 10**6)
print("PASS exact old-gate and certified split-prime clock overlap: gcd=1")
