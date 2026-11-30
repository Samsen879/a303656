from itertools import product
from math import gcd, isqrt

H = tuple(product((1,), (1, -1), (1, -1)))
I = ((1, 0, 0), (0, 1, 0), (0, 0, 1))

def dot(a, b):
    return sum(x*y for x, y in zip(a, b))

def swap(w):
    return tuple(((j & 1) << 1) | (j >> 1) for j in w)

def words(w, depth):
    if len(w) == depth:
        rev = tuple(j ^ w[-1] for j in reversed(w))
        if w == min(w, swap(w), rev, swap(rev)):
            yield w
    else:
        for j in range(4):
            if j != w[-1]:
                yield from words(w+(j,), depth)

def frame(word):
    A = I
    d = 3**len(word)
    V = [(0, d, 0), (0, 0, d)]
    for j in word:
        h = H[j]
        k = tuple(dot(h, row) for row in zip(*A))
        A = tuple(tuple(3*u-2*h[i]*v for u, v in zip(A[i], k))
                  for i in range(3))
        d //= 3
        V.extend(tuple(d*u for u in a) for a in A[1:])
    return V

def lines(V):
    S, L, R, B, contents = set(), set(), set(), set(), set()
    for i, a in enumerate(V):
        for j in range(i+1, len(V)):
            for s in (-1, 1):
                w = tuple(x+s*y for x, y in zip(a, V[j]))
                d = gcd(*w)
                if d == 0:
                    continue
                sign = 1 if next(x for x in w if x) > 0 else -1
                p = tuple(sign*x//d for x in w)
                S.add(p)
                left, right = i < 2, j >= len(V)-2
                if left:
                    L.add(p)
                if right:
                    R.add(p)
                if left and right:
                    B.add(p)
                    contents.add(d)
    return S, L, R, B, contents

def delta(a, b):
    x, y, z = a
    u, v, w = b
    return (y*w-z*v)**2+(z*u-x*w)**2+(x*v-y*u)**2

def check(D, depth):
    seen = set()
    count = boundary = full = 0
    for word in words((0,), depth):
        count += 1
        S, L, R, B, contents = lines(frame(word))
        full += len(S)*(len(S)-1)//2
        assert all(gcd(D, d) == 1 for d in contents)
        for X, Y in ((L, R), (B, S)):
            boundary += len(X)*len(Y)
            for a in X:
                for b in Y:
                    value = delta(a, b)
                    if value and value not in seen:
                        factor = gcd(D, value)
                        if factor != 1:
                            return word, a, b, value, factor
                        seen.add(value)
    return count, boundary, full, len(seen)

C, rem = divmod(
    3**540+5**270+7986363-3**113-5**200, 441*39929
)
assert rem == 0 and C.bit_length() == 832 and gcd(C, 6) == 1
# Width zero has the two lines y+z and y-z, with determinant 4.
for depth in range(1, 10):
    result = check(C, depth)
    assert len(result) == 4, result
    if depth >= 7:
        print(depth, *result)
assert result == (1681, 12090790, 78254847, 7832705)

def sat(D, x):
    return gcd(D, pow(x, D.bit_length(), D))

v = (9, 4, 1360)
D = dot(v, v)
assert gcd(*v) == 1 and gcd(D, 6) == 1
assert D == 311**2+1324**2 and sat(D, v[1]-v[2]) == 113
assert all(len(check(D, r)) == 4 for r in (1, 2))

v = (37233, 83728, 86384)
D = dot(v, v)
word = (0, 1, 0)
a, b = (0, 1, 1), (1, -26, -5)
assert D == 15858869729 and gcd(*v) == gcd(D, 6) == 1
assert all(len(check(D, r)) == 4 for r in (1, 2))
S, _, _, B, _ = lines(frame(word))
assert a in S and b in B and delta(a, b) == 443
assert all(443 % k for k in range(2, isqrt(443)+1))
assert D % 443**2 == 443*416
assert gcd(sat(D, dot(a, v)), sat(D, dot(b, v))) == 443
assert len(check(D, 3)) == 5
for j in word:
    h = H[j]
    k, rem = divmod(dot(h, v), 3)
    assert rem == 0
    v = tuple(x-2*k*y for x, y in zip(v, h))
    assert dot(v, v) == D
