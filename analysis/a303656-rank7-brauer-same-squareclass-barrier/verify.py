from fractions import Fraction as Q
from math import gcd

C, rem = divmod(3**540 + 5**270 + 7986363 - 3**113 - 5**200, 441*39929)
u = 2370
M = C-u*u
assert rem == 0 and M % 8 == 5
assert gcd(M, 2*u*(u*u-1)*(2*u-1)) == 1

def chi(z):
    r = pow(z % M, (M-1)//2, M)
    assert r in (1, M-1)
    return 1 if r == 1 else -1

# 普通剩余类反控，两个分支异号。
assert [chi(2*(s*u+15)) for s in (1,-1)] == [1,-1]

# 例外剩余类正控：割线给出的字面有理 t。
t = u-Q(2*(u+M),M+1)
s = 1+t-u
assert t not in (u,-u) and t*t+M*s*s == C
assert (t.numerator+u*t.denominator) % M == 0
assert s.numerator % M and chi(-s.numerator**2) == 1
assert ((M+1)//2) % 4 == 3

ell = (s-1)/(t-u)
nu = 1-ell*u
assert ell == 1 and ell*t+nu == s
for x in (0,1,2):  # 核对二次多项式恒等式
    assert Q(x*x-C,M)+(ell*x+nu)**2 == (Q(1,M)+ell*ell)*(x-t)*(x-u)

# 同处例外剩余类，但单位部分为非平方，故异号。
t_bad = u+M*(3*pow(2*u,-1,M) % M)
assert (t_bad*t_bad-C) % (M*M) == 2*M and chi(2) == -1
print("普通反控、例外正反控、字面常数族全部通过")
