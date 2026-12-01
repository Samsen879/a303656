from fractions import Fraction as F
from math import gcd, isqrt

W, a = 695533608, 644012603
s, t = 3**10 + 5**8, 3**12 + 5**8
X, N, u, v = 56138631462834, 109782973165715, 36631603, 39954919

def iroot(n, k):
    lo, hi = 0, 1 << ((n.bit_length() + k - 1) // k)
    while hi - lo > 1:
        mid = (hi + lo) // 2
        if mid**k <= n:
            lo = mid
        else:
            hi = mid
    return lo

assert X < N <= 2*X and N % W == a
assert (N-s) % u == (N-t) % v == 0
assert X**550 < u**1000 <= X**551
assert X**552 < v**1000 <= X**553
assert gcd(u*v, W) == gcd(u, v) == 1
assert all(p % 4 == 3 and all(p % d for d in range(2, isqrt(p)+1))
           for p in (u, v))
assert X < 2**10000 and u**1000 > X**500  # M=W here
cut, grid = [iroot(X**n, 1000) for n in (340, 300)]
assert (cut, grid) == (47287, 13328)

def hits_center(j, q):
    for r in range(2, cut+1):
        h = (r*j + q//2)//q
        m = r*j - h*q
        if 0 < h < r and gcd(h, r) == 1 and 0 < r*abs(m) <= cut:
            return r, h, r*abs(m)
    return None

def check(outer, inner, shift0, shift1, j):
    for b in (j, j-1):
        z = W*b % outer
        assert gcd(b, outer) == 1 and min(b, outer-b) > cut
        assert min(z, outer-z) > grid
    assert 2*cut < outer and hits_center(j, outer) is None
    assert hits_center(j-1, outer) == (3, 1, 47283)
    assert 3*abs(3*j-outer) == 47292 > cut
    k = outer*inner//X
    delta = shift1-shift0
    assert k == 26 and gcd(k*delta*pow(W, -1, outer), outer) == 1
    j0 = (a-shift0)*pow(outer, -1, W) % W

    def floor_at(T):
        phase = (F(T-shift1, W*outer*inner)
                 + F(delta*pow(inner, -1, W*outer), W*outer)
                 - F(j0*pow(inner, -1, W), W))
        return phase.__floor__()

    assert floor_at(N)-floor_at(N-1) == 1
    assert floor_at(N+1)-floor_at(N) == 0
    print(outer, j, j-1)

check(u, v, s, t, 12215789)
check(v, u, t, s, 13323561)

w = [F(2, 7), F(3, 5), F(1, 9), F(13, 17), F(1, 19)]
running, signed = F(0), []
for x in w:
    y = -x if running > 0 else x
    signed.append(y)
    running += y
    assert abs(running) <= 1
c = [(x-running/len(w))/2 for x in signed]
assert sum(c) == 0 and max(map(abs, c)) <= 1
assert sum(abs(abs(2*y)-x) for y, x in zip(c, w)) <= abs(running)
