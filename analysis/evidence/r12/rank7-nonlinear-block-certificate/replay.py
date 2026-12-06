from fractions import Fraction as Q
from math import comb, factorial, isqrt

def bc(t, i):
    return comb(t, i) if t >= 0 else (-1)**i * comb(i-t-1, i)

def verify(n, F, r, left, W, d, b, p):
    M, scale = F*F, 2**320
    s, k = (W-d)//2, d+1
    x0 = r+M*left
    a0, rem = divmod(n-x0*x0, M)
    assert rem == 0 and x0 >= 0 and 0 <= d < W < p and b > 0
    assert all(p % q for q in range(2, isqrt(p)+1))

    def A(j):
        return a0-2*x0*j-M*j*j

    def weight(i):
        return max(abs(bc(-s, i)), bc(W-s, i))

    X = x0+M*W
    D = n-X*X
    assert D > 0
    lin, quad = Q(2*X*M, D), Q(M*M, D)
    coeff, major = Q(1), Q(0)
    for j in range(1, k+1):
        coeff *= Q(abs(3-2*j), 2*j)
        if 2*j >= k:
            major += coeff*comb(j, k-j)*lin**(2*j-k)*quad**(k-j)
    interp = Q(isqrt(n)+1, F)*major*factorial(k)*weight(k)

    samples = [isqrt(scale*scale*A(j)) for j in range(s, s+d+1)]
    P, rounding = [], Q(0)
    for i in range(d+1):
        v = samples[0]
        c = (b*v+scale//2)//scale
        P.append(c)
        rounding += Q(weight(i)*(abs(b*v-scale*c)+b*2**i), scale)
        samples = [v-u for u, v in zip(samples, samples[1:])]
    err = b*interp+rounding
    assert err < 1

    def pol(j):
        return sum(c*bc(j-s, i) for i, c in enumerate(P))

    roots = [j for j in range(p) if (pol(j)**2-b*b*A(j)) % p == 0]
    return int(10**5*(1-err)), roots, [j for j in roots if j <= W]

N = 3**540 + 5**270 + 7986363 - 3**113 - 5**200
C, rem = divmod(N, 441*39929)
assert rem == 0 and C.bit_length() == 832
n, F = 39929*C, 5**85
M = F*F
r, m = 1, 5
assert n % 5 == 1
while m < M:
    r += m*(((n-r*r)//m)*3 % 5)
    m *= 5
assert (r*r-n) % M == 0

literal = verify(n, F, r, 100, 20, 16,
    702322807506974211885642733086022492409077335773264924591148518030996, 31)
assert literal == (7593, [], [])

x = r+110*M
y = isqrt((n-x*x)//M)
if y % 5 == 0:
    y += 1
npos = x*x+M*y*y
assert y % 5 and npos != n and abs(npos-n) <= M*(2*y+1)
positive = verify(npos, F, r, 100, 20, 16,
    168433561108769630111123147711365278477566575822782689950735304008815, 31)
assert positive == (35684, [10], [10])
print("literal", literal)
print("positive", positive, "exact depth", 85)
