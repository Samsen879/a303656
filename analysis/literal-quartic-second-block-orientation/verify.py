from fractions import Fraction as Q
from math import gcd, isqrt

def disc(M, u, A, t):
    s = u+1
    K = M*A*A-s*s*t*t
    return (4*M*A*t)**2-4*K*(s*s*K+4*(M+u*s*s)*t*t)

def sq(n):
    return n >= 0 and isqrt(n)**2 == n

u = 2370
C, rem = divmod(3**540+5**270+7986363-3**113-5**200, 441*39929)
M = C-u*u
r, s = u-1, u+1
assert rem == 0 and M.bit_length() == 832
i = pow(2, (M-1)//4, M)
assert (i*i+1) % M == 0
v = r*i % M
L = min(v, M-v)
m = isqrt(M)
assert 2*s*(4*u*L*L+4*M) < m*L**3
assert 15*(m+1) < s*L

z = isqrt(M << 200)
lo, hi = Q(z, s << 100), Q(z+1, s << 100)
E = Q(3*M, s*s*L)
left, right = lo-E, hi+E
a, b = lo.limit_denominator(619), lo.limit_denominator(186)
assert (a.denominator, b.denominator) == (619, 186)
assert a < left < right < b
assert b.numerator*a.denominator-a.numerator*b.denominator == 1

def fractions(a, b, cap):
    stack = [(a, b)]
    while stack:
        a, b = stack.pop()
        d = a.denominator+b.denominator
        # Between Farey neighbors, every interior denominator is >= d.
        if d > cap:
            continue
        q = Q(a.numerator+b.numerator, d)
        if q > left:
            stack.append((a, q))
        if q < right:
            stack.append((q, b))
        if left <= q <= right:
            yield q

allq = list(fractions(a, b, 8192))
good = [q for q in allq if q.numerator % 4 == 1 and q.denominator % 2]
assert len(allq) == 51
assert sorted(q.denominator for q in good) == [
    805, 2043, 2787, 5263, 6007, 6501, 7739, 7989
]
assert all(not sq(disc(M, u, q.denominator, q.numerator)) for q in good)
assert 8193*left > 1 << 417
print(len(allq), len(good), "no square discriminants; each right flip > 2^417")

for A, t, D, Y in ((29, 13, 2, -4), (349, 157, -38, 4)):
    assert A*Y+45*D == -2*t and A*A+D*D == 5*t*t
    assert gcd(A, t) == 1 and sq(disc(373, 44, A, t))
assert 13*157 == 45**2+4**2 and 5*2041 == 101**2+4
assert not sq(disc(373, 44, 1, 2041))
print("control", [(29, 13), (349, 157)])

