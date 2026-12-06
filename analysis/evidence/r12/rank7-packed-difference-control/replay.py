from fractions import Fraction as Q
from math import comb, factorial, isqrt
from time import perf_counter

def bc(t, i):
    return comb(t, i) if t >= 0 else (-1)**i * comb(i-t-1, i)

def packed(delta, k, W, K):
    b, d = 1 << k, len(delta)-1
    assert W >= 1 and 0 <= K < b//2
    B = k + sum(comb(W-1, i) for i in range(d+1)).bit_length()
    z, V = 1 << B, 1 << (B*W)
    one = (V-1)//(z-1)
    D = (1-z)**(d+1)
    J = sum((a % b)*z**i*(1-z)**(d-i) for i, a in enumerate(delta))
    v = pow(2, B*W, abs(D))
    c = -J*pow(v, -1, abs(D)) % abs(D)
    T, rem = divmod(J+c*V, D)
    assert rem == 0

    R = (T & (V-1)) & (one*(b-1))
    G = one << k
    H = (((G+one*K)-R) | ((G | R)-one*(b-K))) & G
    hits = []
    while H:
        bit = H & -H
        hits.append((bit.bit_length()-1)//B)
        H ^= bit
    return B, hits

def serial(delta, k, W, K):
    b = 1 << k
    row, hits = [v % b for v in delta], []
    for t in range(W):
        if min(row[0], b-row[0]) <= K:
            hits.append(t)
        for i in range(len(row)-1):
            row[i] = (row[i]+row[i+1]) & (b-1)
    return hits

def seed(n, F, r, W):
    b, S, M, s, d = 1 << 256, 1 << 320, F*F, 102, 16
    assert W > s+d and (n-r*r) % M == 0
    X = r+M*(W-1)
    D = n-X*X
    assert D > 0
    a, c = Q(2*X*M, D), Q(M*M, D)

    def w(i):
        return max(abs(bc(-s, i)), bc(W-1-s, i))

    k = d+1
    e, f = Q(0), Q(1)
    for j in range(1, k+1):
        f *= Q(abs(3-2*j), 2*j)
        if 2*j >= k:
            e += f*comb(j, k-j)*a**(2*j-k)*c**(k-j)
    e *= Q(isqrt(n)+1, F)*factorial(k)*w(k)
    e += Q(sum(w(i) for i in range(d+1)), 2*b)
    e += Q(sum(2**i*w(i) for i in range(d+1)), S)
    assert e < Q(1, 900000)

    values = [isqrt(S*S*((n-(r+M*t)**2)//M))
              for t in range(s, s+d+1)]
    P = []
    while values:
        P.append((b*values[0]+S//2)//S)
        values = [y-x for x, y in zip(values, values[1:])]
    return [sum(P[j]*bc(-s, j-i) for j in range(i, d+1))
            for i in range(d+1)]

# 常值、模首尾环绕、带负差分三种独立小控件。
for a, k, W, K in (([0], 4, 12, 0), ([14, 1], 4, 12, 2),
                    ([-22, 7, -13, 32], 7, 97, 5)):
    assert packed(a, k, W, K)[1] == serial(a, k, W, K)

N = 3**540 + 5**270 + 7986363 - 3**113 - 5**200
C, rem = divmod(N, 441*39929)
assert rem == 0 and C.bit_length() == 832
n, F = 39929*C, 5**85
M = F*F
r, m = 1, 5
while m < M:
    r += m*(((n-r*r)//m)*3 % 5)
    m *= 5
assert (n-r*r) % M == 0

W, K = 40000, (1 << 256)//900000
assert (2*K+1).bit_length()-1 == 237

# 改变 n 构造同尺度正控，保留根类和恰好深度 85。
x = r+110*M
y = isqrt((n-x*x)//M)
y += int(y % 5 == 0)
npos = x*x+(F*y)**2
assert npos != n and y % 5 and abs(npos-n) <= M*(2*y+1)

for label, target, want in (("literal", n, []), ("positive", npos, [110])):
    delta = seed(target, F, r, W)
    t0 = perf_counter()
    brute = serial(delta, 256, W, K)
    t1 = perf_counter()
    B, hits = packed(delta, 256, W, K)
    t2 = perf_counter()
    assert B == 457 and hits == brute == want
    print(label, B, hits, round(t1-t0, 3), round(t2-t1, 3))
