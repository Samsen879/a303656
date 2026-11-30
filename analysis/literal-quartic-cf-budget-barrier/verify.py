from math import gcd, isqrt

def convergents(x, y):
    a0, a1, b0, b1 = 0, 1, 1, 0
    while y:
        q, r = divmod(x, y)
        a0, a1, b0, b1 = a1, q*a1+a0, b1, q*b1+b0
        yield a1, b1
        x, y = y, r

def budget(B, T, Fmax, H):
    assert 0 < T <= B and B > 8*H and (B*B+4) % T == 0
    cap = isqrt(2*H*T//B)
    hits = []
    for a, b in convergents(B, T):
        if b > cap:
            break
        F, rem = divmod((b*B-a*T)**2 + 4*b*b, T)
        assert not rem
        if a > 0 and F <= Fmax and a*b*F <= H:
            hits.append((a, b, F))
    return cap, hits

u = 2370
C, rem = divmod(3**540+5**270+7986363-3**113-5**200, 441*39929)
M = C-u*u
assert not rem
i = pow(2, (M-1)//4, M)
assert (i*i+1) % M == 0
v = (u-1)*i % M
L = min(v, M-v)
H = 1 << 407
assert L**4 > M*((1 << 2490)+4)
print("literal B > 2^1245; any budget hit T > 2^837, b <= 2^204")

assert budget(101, 13, 1, 8) == (1, [(8, 1, 1)])
print("small hit", budget(101, 13, 1, 8))

x, y = 1, 0
for _ in range(900):
    x, y = x+y, x
X, Z = 3*x+2*y, 2*x+y
T, V, B = x*x+y*y, X*X+Z*Z, x*X+y*Z
assert x*x-x*y-y*y == 1 and x*Z-y*X == 2
assert T % 2 == V % 2 == 1 and gcd(T, V) == 1
assert T*V == B*B+4 and (B-2*T)**2 == 5*T*T-4
a, b = x+y//2, y//2
assert (b*X-a*x, b*Z-a*y) == (-1, 0)
assert T > 14*H and B > 1 << 1245
cap, hits = budget(B, T, 1 << 400, H)
assert not hits
print("Fibonacci", T.bit_length(), B.bit_length(), cap.bit_length(), hits)

