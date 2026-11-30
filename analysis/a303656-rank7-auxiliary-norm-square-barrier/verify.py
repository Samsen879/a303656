from math import gcd, isqrt

def norm_square_candidates(M, u):
    n = M + u*u
    out = []
    for x in (u*u, M-u*u, n):
        y2, rem = divmod(n*n-x*x, M)
        assert rem == 0
        y = isqrt(y2)
        if y*y == y2:
            out.append((x, y, gcd(n, x-u*y)))
    return out

# Independent negative and positive controls.
assert all(p % q for p in (89,137) for q in range(2,isqrt(p)+1))
assert norm_square_candidates(89,4)[0] == (16,11,7)
assert 105 % 49 == 7 and gcd(7,105//7) == 1
assert norm_square_candidates(137,4)[0] == (16,13,9)
assert 153 == 9*17 == 3**2+12**2

C, rem = divmod(3**540+5**270+7986363-3**113-5**200,441*39929)
assert rem == 0 and C.bit_length() == 832
u = 2370
M = C-u*u
assert M > 2*u*u and gcd(C,u) == 1
assert M % 8 == (M+2*u*u) % 8 == 5
assert norm_square_candidates(M,u) == [(M-u*u,2*u,1),(C,0,C)]
assert { (x*x+5*y*y) % 8 for x in range(8) for y in range(8) } == {0,1,4,5,6}
print("105: odd inert 7; 153: coordinates (3,12); literal C: no proper norm-C^2 split")
