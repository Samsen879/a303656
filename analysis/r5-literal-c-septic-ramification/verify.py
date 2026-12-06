from math import gcd, comb

P = 39929
a, b, c = 3**113, 5**200, 7986363
w = c - a - b
U, V = 3**61, 5**10
N = a*U**7 + b*V**7 + w
C, rem = divmod(N, 441*P)
assert rem == 0 and C.bit_length() == 832
assert N == 3**540 + 5**270 + c - 3**113 - 5**200
assert gcd(C, 42*P*a*b*U*V*w) == 1 and C%5 == 4

def val(n,p):
    assert n
    e = 0
    while n%p == 0:
        n //= p
        e += 1
    return e

assert (val(a,5), val(b,5), val(w,5)) == (0,200,1)
assert w%25 == 15

def line(a,b,w,U,V,u,v):
    return [a*U**7 + b*V**7 + w] + [
        comb(7,j)*(a*U**(7-j)*u**j + b*V**(7-j)*v**j)
        for j in range(1,8)
    ]

f = line(a,b,w,U,V,1,-1)
assert f[0] == 441*P*C and f[-1] and gcd(C,f[1],f[2]) == 1

# The q² upper bound is attained on a model with the same 5-adic residues.
A, B, W, n = 1, 625, -505, 121
assert (val(A,5), val(B,5), val(W,5)) == (0,4,1)
assert gcd(n,42*A*B*W) == 1
f = line(A,B,W,1,1,2,1)
g = line(A,B,W,1,1,22,11)
assert f[0] == g[0] == n
assert gcd(n,*f) == 1 and gcd(n,*g) == gcd(22,11)**2 == 121

# Coinciding valuation residues can allow a linear factor.
bad_w = -a-b*V**7
g = line(a,b,bad_w,U,V,1,0)
assert val(bad_w,5) == 0 and g[0] == a*(U**7-1) != 0
assert sum(v*(1-U)**j for j,v in enumerate(g)) == 0

print("PASS: literal ramification inputs, content bound, and sharp controls")
