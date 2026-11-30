from fractions import Fraction as Q
from math import comb, factorial, isqrt

def bc(t, i):
    return comb(t, i) if t >= 0 else (-1)**i * comb(i-t-1, i)

def certify(n, F, r, L, U, s=102, d=16):
    M, b, S = F*F, 1 << 256, 1 << 320
    mask = b-1
    a, rem = divmod(n-r*r, M)
    assert rem == 0 and 0 <= L <= U
    assert r+M*min(L, s) >= 0

    def A(t):
        return a-2*r*t-M*t*t

    def w(i):
        return max(abs(bc(L-s, i)), abs(bc(U-s, i)))

    # 插值余项。导数界必须覆盖取样节点与待测块的凸包。
    X = r+M*max(U, s+d)
    D = n-X*X
    assert D > 0
    lin, quad = Q(2*X*M, D), Q(M*M, D)
    k = d+1
    coeff, major = Q(1), Q(0)
    for j in range(1, k+1):
        coeff *= Q(abs(3-2*j), 2*j)
        if 2*j >= k:
            major += coeff*comb(j, k-j)*lin**(2*j-k)*quad**(k-j)
    E0 = Q(isqrt(n)+1, F)*major*factorial(k)*w(k)

    samples = [isqrt(S*S*A(t)) for t in range(s, s+d+1)]
    P = []
    for _ in range(d+1):
        P.append((b*samples[0]+S//2)//S)
        samples = [y-x for x, y in zip(samples, samples[1:])]
    eta = E0 + Q(sum(w(i) for i in range(d+1)), 2*b)
    eta += Q(sum(2**i*w(i) for i in range(d+1)), S)
    assert eta < Q(1, 900000)

    # Δ^i P(L)，随后只在模 b 下更新差分。
    diffs = [
        sum(P[j]*bc(L-s, j-i) for j in range(i, d+1)) & mask
        for i in range(d+1)
    ]
    best, survivors = (b, None), []
    for t in range(L, U+1):
        z = diffs[0]
        dist = min(z, b-z)
        if dist < best[0]:
            best = dist, t
        if 900000*dist <= b:
            survivors.append(t)
        for i in range(d):
            diffs[i] = (diffs[i]+diffs[i+1]) & mask
    return best, survivors

N = 3**540 + 5**270 + 7986363 - 3**113 - 5**200
C, rem = divmod(N, 441*39929)
assert rem == 0 and C.bit_length() == 832
n, F = 39929*C, 5**85
M = F*F
assert n % 5 == 1
r, m = 1, 5
while m < M:
    r += m*(((n-r*r)//m)*3 % 5)
    m *= 5
assert (n-r*r) % M == 0

best, survivors = certify(n, F, r, 0, 39999)
assert best[1] == 29576 and 150000*best[0] > 1 << 256
assert survivors == []
print("literal", best[1], survivors)

# 同高度正控，刻意改变 n，保留同一个模 M 的根及深度 85。
x = r+110*M
y = isqrt((n-x*x)//M)
y += int(y % 5 == 0)
npos = x*x+M*y*y
assert npos != n and 0 < abs(npos-n) <= M*(2*y+1) and y % 5
_, survivors = certify(npos, F, r, 0, 39999)
assert survivors == [110] and npos-x*x == (F*y)**2
print("positive", survivors, "exact depth", 85)
