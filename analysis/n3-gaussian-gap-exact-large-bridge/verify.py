from math import gcd, prod

Q = 25000
C, rem = divmod(
    3**540 + 5**270 + 7986363 - 3**113 - 5**200, 441*39929
)
assert rem == 0 and C.bit_length() == 832
n = Q*Q*49*39929*C
r, rem = divmod(Q*Q*(3**113-7986363) + 8*5**70 + 1, 9)
assert rem == 0 and gcd(n, r) == 1
L = n+r

def conj(z):
    return (z[0], -z[1])

def norm(z):
    return z[0]**2 + z[1]**2

def mul(x, y):
    a, b = x
    c, d = y
    return (a*c-b*d, a*d+b*c)

def sub(x, y):
    return (x[0]-y[0], x[1]-y[1])

def divrem(x, m):
    h = norm(m)
    q = tuple((2*v+h)//(2*h) for v in mul(x, conj(m)))
    return q, sub(x, mul(q, m))

def reduced_lambda(g, trace):
    m = conj(g)
    x, y, a, b = g, m, (1, 0), (0, 0)
    while y != (0, 0):
        q, rem = divrem(x, y)
        x, y, a, b = y, rem, b, sub(a, mul(q, b))
    assert norm(x) == 1
    inverse = mul(a, conj(x))
    return divrem(mul((trace, 0), inverse), m)[1]

# Positive control beyond the threshold.
g = (1, 12)
assert norm(g) == 145 > 16*8
lam = reduced_lambda(g, 44)
assert lam == (-2, -2) and norm(lam) == 8
assert mul(g, lam) == (22, -26)
assert 7**2 + 26**2 == 5*145 and 22**2 - 7**2 == 3*145

P = 114399845016951322909879911366867541743002035181
bases = (37, 41, 67362697, P)
pi = ((6,1), (5,4), (6219,5356),
      (283877313698863041618659, 183884517521374345318630))
assert tuple(map(norm, pi)) == bases
assert r == 3*1627*prod(bases)

exps = (8, 1, 10, 4)
blocks = [p**a for p, a in zip(bases, exps)]
k = prod(blocks)
X, Y = P*blocks[-1], (r//P)*prod(blocks[:-1])
assert X*Y == r*k and gcd(X, Y) == 1
assert k > 16*L and (X+Y)**2 <= 4*L*k
assert k % 8 == 1 and k % 7 in (3, 5, 6) and (X-Y) % 112 == 0

values = []
for mask in range(16):
    g = (1, 0)
    for i, (z, a) in enumerate(zip(pi, exps)):
        if (mask >> i) & 1:
            z = conj(z)
        for _ in range(a):
            g = mul(g, z)
    assert norm(g) == k
    values.append(norm(reduced_lambda(g, X+Y)))

assert min(values) > L
assert (k.bit_length(), L.bit_length(), min(values).bit_length()) == (933,882,921)
print("PASS Gaussian gap and literal mixed control")
