from math import comb, gcd, isqrt

def mul(z, w):
    a, b = z
    c, d = w
    return a*c-b*d, a*d+b*c

def bar(z):
    return z[0], -z[1]

def norm(z):
    return sum(t*t for t in z)

def div(z, w):
    m = norm(w)
    x, y = mul(z, bar(w))
    return (x//m, y//m) if x % m == y % m == 0 else None

def val(p, x):
    y = 0
    for a in reversed(p):
        y = y*x+a
    return y

# Exact integer sign runs, using monotonic intervals from p(x+1)-p(x).
def runs(p, l, h):
    while len(p) > 1 and p[-1] == 0:
        p = p[:-1]
    if l == h or len(p) == 1:
        v = val(p, l)
        return [(l, h, (v > 0)-(v < 0))]
    d = [sum(p[j]*comb(j, i) for j in range(i+1, len(p)))
         for i in range(len(p)-1)]
    out = []
    for lo, hi, direction in runs(d, l, h-1):
        def cut(threshold):
            a, b = lo, hi+2
            while a < b:
                m = (a+b)//2
                if direction*val(p, m) >= threshold:
                    b = m
                else:
                    a = m+1
            return a
        if direction:
            x, y = cut(0), cut(1)
            parts = [(lo, x-1, -direction), (x, y-1, 0),
                     (y, hi+1, direction)]
        else:
            v = val(p, lo)
            parts = [(lo, hi+1, (v > 0)-(v < 0))]
        for a, b, sign in parts:
            if a > b:
                continue
            if out and out[-1][2] == sign and a <= out[-1][1]+1:
                out[-1] = (out[-1][0], b, sign)
            else:
                assert not out or a == out[-1][1]+1
                out.append((a, b, sign))
    return out

def recover(u, pi, a, b, D):
    F = norm(D)
    r, s = u-1, u+1
    H = b*F*F
    hits = set()
    for w in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        A, K = mul(mul(bar(w), pi), mul(D, D))
        assert K
        for c in (-2*b, 2*b):
            R = [-A*a*c*c-K*c*F, A*F-2*K*a*c, A*a]
            I = [-K*a*c*c+A*c*F, K*F+2*A*a*c, K*a]
            for e in (-1, 1):
                k = s+e*r
                p = [e*sum(I[i]*I[j] for i in range(3)
                           for j in range(3) if i+j == v) for v in range(5)]
                for j in range(3):
                    p[j] += H*k*k*R[j]
                p[0] -= H*H*k*k*r*s
                bound = 1+max(map(abs, p[:-1]))//abs(p[-1])
                for l, h, sign in runs(p, -bound, bound):
                    if sign:
                        continue
                    assert h-l < 4
                    for J in range(l, h+1):
                        y, rem = divmod(val(I, J), H*k)
                        if rem or y % 2 or gcd(y, r*s) != 1:
                            continue
                        eta = div(mul(D, (J, c)), (F, 0))
                        if eta is None:
                            continue
                        q = div((a*eta[0]+D[0], a*eta[1]+D[1]), (b, 0))
                        g = div((r, y), pi)
                        if g is None or q is None:
                            continue
                        assert mul(eta, q) == mul(w, mul(g, (s, e*y)))
                        B, t = mul(bar(eta), q)
                        assert abs(t) == 2 and B*B+4 == norm(g)*(s*s+y*y)
                        hits.add((y, abs(B)))
    return sorted(hits)

u = 2370
C, rem = divmod(3**540+5**270+7986363-3**113-5**200, 441*39929)
M = C-u*u
assert rem == 0 and M.bit_length() == 832
i = pow(2, (M-1)//4, M)
assert (i*i+1) % M == 0
v = (u-1)*i % M
L = min(v, M-v)
Q = isqrt(M)+1
U = isqrt(isqrt(M**3))+1
assert 2*u*Q*(1 << 400)+6*U*(isqrt(1 << 407)+1) < L
print("literal exclusion", L.bit_length(), 400, 407)

for a, expected in ((7, []), (8, [(4, 101)])):
    got = recover(44, (7, 18), a, 1, (-1, 0))
    assert got == expected
    print(a, got)

