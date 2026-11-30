from math import gcd, isqrt

def jdisc(M, u, A, t):
    K = A*A-M*(u-1)**2*t*t
    return 4*M**3*t**4+4*M*u*K*t*t-K*K

def sq(x):
    return x >= 0 and isqrt(x)**2 == x

u = 2370
C, rem = divmod(3**540+5**270+7986363-3**113-5**200, 441*39929)
M = C-u*u
r, s = u-1, u+1
assert rem == 0 and M.bit_length() == 832 and gcd(M, 4*u) == 1
i = pow(2, (M-1)//4, M)
assert (i*i+1) % M == 0
v = r*i % M
L = min(v, M-v)
m = isqrt(M)+1
assert r*m*(4*u*L*L+4*M) < L**3
assert r*(m-1)*L > 2*M+1

scale = 1 << 100
z = isqrt(M*scale*scale)
den = L*scale
for t, count in ((1, 5), (5, 19)):
    pad = t*(2*M+1)*scale
    lo = (t*r*z*L-pad+den-1)//den
    hi = (t*r*(z+1)*L+pad)//den
    candidates = [A for A in range(lo | 1, hi+1, 2) if gcd(A, t) == 1]
    assert len(candidates) == count
    assert all(not sq(jdisc(M, u, A, t)) for A in candidates)
    print(t, count, "no square discriminants")

u, M, r, s, n, d, B = 44, 373, 43, 45, 5, 2041, 101
assert r*r+16 == M*n and d == s*s+16 and B*B+4 == n*d
for Y, expected in ((4, (5, 13)), (-4, (1, 157))):
    t = n//gcd(n, r*B+2*Y)
    h = d//gcd(d, s*B+2*Y)
    A, rem_a = divmod((r*B+2*Y)*t, n)
    D, rem_d = divmod((2*r-B*Y)*t, n)
    assert rem_a == rem_d == 0 and (t, h) == expected
    assert A*Y+r*D == 2*M*t and A*A+D*D == M*d*t*t
    assert gcd(A, t) == 1 and sq(jdisc(M, u, A, t))
    print(Y, t, h, A)

