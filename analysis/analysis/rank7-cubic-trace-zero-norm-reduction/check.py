from math import gcd, isqrt

def cube_window(C, P, s, Y):
    assert s*s-C == P and gcd(s, P) == 1
    M = C**3
    low_square = M-P*Y*Y
    lo = 1+isqrt(low_square-1) if low_square > 0 else 0
    hi = isqrt(M)
    r = pow(s, 3, P)
    counts, solutions = [], []
    for b in (r, -r % P):
        count = 0
        for x in range(lo+(b-lo) % P, hi+1, P):
            z, rem = divmod(M-x*x, P)
            assert rem == 0
            y = isqrt(z)
            assert y <= Y
            if y*y == z:
                solutions.append((x, y))
            count += 1
        counts.append(count)
    return counts, solutions

def disc(a, b, c):  # X^3+a*X^2+b*X+c
    return a*a*b*b-4*b**3-4*a**3*c-27*c*c+18*a*b*c

def multiply(u, v, a, b, c):
    w = [0]*5
    for i, x in enumerate(u):
        for j, y in enumerate(v):
            w[i+j] += x*y
    for k in (4, 3):
        for j, z in enumerate((c, b, a)):
            w[k-3+j] -= w[k]*z
    return tuple(w[:3])

def control(P, s, x, y, D, h, w, gaussian):
    C = s*s-P
    assert x*x+P*y*y == C**3 and gcd(y, C) == 1
    assert sum(z*z for z in gaussian) == C
    for k in range(isqrt(4*C//P)+1):
        q = 4*C-P*k*k
        assert isqrt(q)**2 != q
    assert cube_window(C, P, s, y)[1] == [(x, y)]
    r = -x % 3
    factor = 3 if (r**3-3*C*r-2*x) % 9 == 0 else 27
    assert D == P*factor == disc(*h)
    assert disc(0, -3*C, -2*x) == 108*P*y*y
    w2 = multiply(w, w, *h)
    w3 = multiply(w2, w, *h)
    assert w3 == tuple(3*C*u+2*x*(j == 0) for j, u in enumerate(w))
    trace_basis = (3, -h[0], h[0]**2-2*h[1])
    assert sum(u*v for u, v in zip(w, trace_basis)) == 0
    assert sum(u*v for u, v in zip(w2, trace_basis)) == 6*C

control(31, 12, 1201, 4, 837, (0,-6,-1), (-12,-7,3), (7,8))
control(367, 36, 12431, 1328, 1101, (-1,-9,12), (82,1,-13), (20,23))

z = 3**540+5**270+7986363-3**113-5**200
C, r = divmod(z, 441*39929)
assert r == 0 and C.bit_length() == 832
s = isqrt(C)+452
P = s*s-C  # Uses the prior ECPP certificate for this P.
assert gcd(s, C) == 1 and 4*s < P and isqrt(C)**2 != C
assert C % 24 == 17 and P % 24 == 7 and P//s == 902
Y = isqrt(isqrt(C**3)*(P//s))
assert Y.bit_length() == 629
assert cube_window(C, P, s, Y) == ([451,451], [])
assert isqrt(isqrt(64*C*C//(9*P))).bit_length() == 311
print("Literal cube norm: 902 candidates, zero solutions in the window.")
print("Positive controls: field discriminants 837 and 1101.")
