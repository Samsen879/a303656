from math import gcd, isqrt

def reduce_form(a, r, K):
    while True:
        r = (r+(a-1)//2) % a-(a-1)//2
        c, rem = divmod(r*r+K, a)
        assert rem == 0
        if a <= c:
            return a, abs(r) if a == c else r, c
        a, r = c, -r

def anchor(x, y, z):
    M = x*x+y*y
    D = M+z*z
    assert D % 24 == 17 and z % 2 == 0
    assert gcd(x, y) == gcd(z, M) == 1
    i = x*pow(y, -1, M) % M
    R = 2*z*i % M
    assert (i*i+1) % M == (R*R+4*D) % M == 0
    return D, M, R

def mul(z, w):
    a, b = z
    c, d = w
    return a*c-b*d, a*d+b*c

def gp(z, n):
    w = (1, 0)
    for _ in range(n):
        w = mul(w, z)
    return w

def ggcd(z, w):
    while w != (0, 0):
        a, b = z
        c, d = w
        N = c*c+d*d
        q = ((2*(a*c+b*d)+N)//(2*N), (2*(b*c-a*d)+N)//(2*N))
        e, f = mul(q, w)
        z, w = w, (a-e, b-f)
    return z

def recover(D, M, R, z, X, Y, u):
    assert M*X*X+2*R*X*Y+((R*R+4*D)//M)*Y*Y == u*u
    # Discard the full prime powers of D that meet the denominator.
    E = D//gcd(D, pow(u, D.bit_length(), D))
    assert E > 1
    rho = (M*X+R*Y)*pow(z*u, -1, E) % E
    assert (rho*rho+1) % E == 0
    a, b = ggcd((E, 0), (rho, 1))
    assert a*a+b*b == E and gcd(a, b) == 1
    return E, sorted(map(abs, (a, b)))

C, rem = divmod(3**540+5**270+7986363-3**113-5**200, 441*39929)
assert rem == 0 and C.bit_length() == 832 and C % 48 == 17
z = 2370
M = C-z*z
r = pow(2, (M-1)//4, M)
assert r*r % M == M-1
a, b = M, r
while b*b > M:
    a, b = b, a % b
c = isqrt(M-b*b)
D, M, R = anchor(b, c, z)
assert D == C and M % 3 == 2 and gcd(M, C) == 1
A = reduce_form(M, R, 4*C)[0]
assert A.bit_length() == 417
for B, k in ((1, 262), (4, 261), (8, 260)):
    assert B*3**k < A <= B*3**(k+1)
print("literal", C.bit_length(), A.bit_length(), (262, 261, 260))

f = 5**15*13**103
x, y = mul(gp((2, 1), 30), gp((3, 2), 206))
D, M, R = anchor(x, y, 4)
assert D.bit_length() == 832 and D % 48 == 17 and M == f*f
assert recover(D, M, R, 4, 1, 0, f) == (D, [4, f])
print("positive", D.bit_length(), D % 48)

f = 17**14*41**66
x, z = mul((2, 2), mul(gp((4, 1), 28), gp((5, 4), 132)))
D, M, R = anchor(x, 27*f, z)
assert D.bit_length() == 832 and D % 48 == 17
assert D % 11 == 0 and D % 121 != 0
assert pow(M, 5, 11) == 10
print("negative", D.bit_length(), D % 48, M % 11)

D, M, R = anchor(10, 27, 2)
assert D == 833 == 7**2+28**2 and (M, R) == (829, 155)
assert recover(D, M, R, 2, 2, 1, 63) == (17, [1, 4])
print("nonunit denominator", D, 63, 17)
