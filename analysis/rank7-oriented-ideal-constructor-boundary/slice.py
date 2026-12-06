from math import gcd, isqrt

def slice_block(v):
    x, y, z = v
    N = x*x + y*y + z*z
    assert N % 2 and gcd(x, y, z) == 1
    G = gcd(N, x)
    if G == 1:
        return 1, 1, 0
    assert gcd(G, y*z) == 1
    r = z * pow(y, -1, G) % G

    D = G
    while (step := gcd(D, N//D)) > 1:
        D *= step

    m = G
    while m < D:
        step = gcd(m, D//m)
        q, rem = divmod(r*r+1, m)
        assert step > 1 and rem == 0
        r += m * (-q * pow(2*r, -1, step) % step)
        m *= step
    assert (r*r+1) % D == 0 and gcd(D, N//D) == 1
    return G, D, r

assert slice_block((5,2,6)) == slice_block((5,1,3)) == (5,5,3)
assert 65 == 1**2+8**2 and 35 % 49 == 35
assert slice_block((5,12,16)) == (5,25,18)

C, rem = divmod(3**540+5**270+7986363-3**113-5**200, 441*39929)
u = 2370
M = C-u*u
assert rem == 0 and C.bit_length() == 832
r = pow(2, (M-1)//4, M)
assert (r*r+1) % M == 0
a, x = M, r
while x*x > M:
    a, x = x, a % x
y = isqrt(M-x*x)
assert x*x+y*y+u*u == C and gcd(x,y,u) == 1
out = [slice_block(v) for v in ((x,y,u), (y,u,x), (u,x,y))]
assert out == [(1,1,0)]*3
print(out)
