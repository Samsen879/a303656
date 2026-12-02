from math import gcd

def pack(xs):
    return sum((v & 1) << i for i, v in enumerate(xs))

def unpack(x, n):
    return [(x >> i) & 1 for i in range(n)]

def binary_mul(a, b):
    r = 0
    while b:
        low = b & -b
        r ^= a << (low.bit_length()-1)
        b ^= low
    return r

def binary_gcd(a, b):
    while b:
        while a.bit_length() >= b.bit_length():
            a ^= b << (a.bit_length()-b.bit_length())
        a, b = b, a
    return a

def mul(a, b):
    out = [0]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i+j] += x*y
    return out

def diff(G, t, p, q, d, j):
    pp, qq, dd = [mul(v, v)+[0] for v in (p, q, d)]
    return [v+t*dd[i]-(dd[i-1] if i else 0)-pp[i]-qq[i]
            for i, v in enumerate(mul(j, G))]

def linear(cols, rhs=0):
    basis, kernel = {}, []
    for i, v in enumerate(cols):
        tag = 1 << i
        while v:
            k = v.bit_length()-1
            if k not in basis:
                basis[k] = v, tag
                break
            w, s = basis[k]
            v ^= w
            tag ^= s
        if not v:
            kernel.append(tag)
    tag = 0
    while rhs:
        k = rhs.bit_length()-1
        if k not in basis:
            return None
        w, s = basis[k]
        rhs ^= w
        tag ^= s
    return tag, kernel, len(basis)

def mod4(G, t, b):
    g = pack(G)
    k = 2*b+3-len(G)
    derivative = sum(1 << (i-1) for i in range(1, len(G), 2)
                     if G[i] & 1)
    assert binary_gcd(g, derivative) == 1 and 1 <= k and b < len(G)-1
    survivors = {}
    for j in range(1, 1 << k):
        f = binary_mul(g, j)
        d = [(f >> (2*i+1)) & 1 for i in range(b+1)]
        s = [((f >> (2*i)) & 1) ^ ((t & 1)*d[i])
             for i in range(b+1)]
        v = diff(G, t, s, [0]*(b+1), d, unpack(j, k))
        assert all(x % 2 == 0 for x in v)
        cols = [(1 << (2*i)) ^ (pack(s) << i) for i in range(b+1)]
        answer = linear(cols+[g << i for i in range(k)],
                        pack([x//2 for x in v]))
        if answer is not None:
            survivors[j] = answer[:2]
    return survivors

t = 5**10
A = 3**540-3**113+7986363
G = [A]+[0]*26+[1]
G[20] = -1
C, r = divmod(t**27-t**20+A, 441*39929)
assert r == 0 and C.bit_length() == 832
counts = [len(mod4(G, t, b)) for b in (13, 14, 15, 16)]
assert counts == [0, 0, 0, 1]
assert mod4(G, t, 16) == {48: (171397, [98304])}

p = [1,0,3,2,2,0,2,3,1,0,3,1,3,2,2,1,0]
q = [3,0,3,2,2,0,2,3,1,2,1,3,3,2,0,0,1]
d = unpack(36868, 17)
j = [2,0,0,0,1,1,0]
assert all(v % 8 == 0 for v in diff(G, t, p, q, d, j))
assert (pack(p), pack(q), pack(d), pack(j)) == (40325, 73093, 36868, 48)
assert binary_gcd(pack(d), pack(G)) == 1
columns = [x << i for x in (pack(p), pack(q), binary_mul(3, pack(d)))
           for i in range(17)] + [pack(G) << i for i in range(7)]
assert linear(columns)[2] == 34

positive = [0]*28
for degree, value in ((0,1), (10,2), (20,1), (26,1-t), (27,1)):
    positive[degree] = value
assert pack(positive) == pack(G)
p = [1]+[0]*9+[1]+[0]*3
d = q = [0]*13+[1]
assert diff(positive, t, p, q, d, [1]) == [0]*28
assert list(mod4(positive, t, 13)) == [1]
n = sum(c*t**i for i, c in enumerate(positive))
assert n == (1+t**10)**2+(t**13)**2
assert gcd(n, sum(i*c*t**(i-1) for i, c in enumerate(positive) if i)) == 1
print(counts, "degree-16 dyadic rank 34", n.bit_length())
