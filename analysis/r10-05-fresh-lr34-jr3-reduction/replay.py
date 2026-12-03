from math import gcd, lcm

T, S, I = (4, 3, 5, 4), (-4, 7, -7, 12), (1, 0, 0, 1)


def check(ok):
    if not ok:
        raise ArithmeticError("LR34 control failed")


def mul(a, b, m=0):
    c = tuple(sum(a[2*i+h]*b[2*h+j] for h in (0, 1))
              for i in (0, 1) for j in (0, 1))
    return tuple(x % m for x in c) if m else c


def power(a, k, m=0):
    if k < 0:
        a, k = (a[3], -a[1], -a[2], a[0]), -k
    b = tuple(x % m for x in I) if m else I
    while k:
        if k & 1:
            b = mul(b, a, m)
        a, k = mul(a, a, m), k // 2
    return b


def order(a, m):
    if m == 1:
        return 1
    b = I
    for h in range(1, (2 if m % 2 else 1)*m + 1):
        b = mul(b, a, m)
        if b == I:
            return h
    raise ArithmeticError("period bound failed")


def row(j):
    a, b, c, d = power(T, j)
    u, v = a+b, c+d
    return 70*u*u+4, (3*v-u)//2, (3*v+u)//2


def val(x, p):
    if not x:
        return None
    e = 0
    while x % p == 0:
        x, e = x//p, e+1
    return e


def candidates(e, k, forbidden, two):
    a = e//k+1
    d = -row(e-k*a)[2]
    q = 4*d*forbidden*(1 if two else d)
    h = order(power(S, k, q), q)
    j = e+k*(-a % h)
    return d, q, h, j, j+k*h


for j in range(11):
    n, c, d = row(j)
    check(n-34 == 20*c*d and gcd(c, d) == 1 and 0 < c < d)
    check(row(-j-1) == (n, -d, -c))
    check(row(j+2)[0] == 62*row(j+1)[0]-n-1080)

for a in (T, S, power(S, 2), (1, 1, 0, 1), (1, 2, 0, 1)):
    for m in range(1, 81):
        h = order(a, m)
        check(power(a, h, m) == tuple(x % m for x in I))

check(candidates(0, 1, 1, False) == (1, 4, 4, 3, 7))
check(row(3) == (13124234, 622, 1055) and val(row(3)[0]-34, 211) == 1)
check(candidates(0, 2, 3, True) == (10, 120, 30, 58, 118))
check(val(row(58)[0]-34, 83) == 1)
check(candidates(1080, 3, 1, True) == (79, 316, 40, 1197, 1317))
check([val(row(j)[0]-34, 79) for j in (1197, 1317)] == [2, 1])
r = -3
check([(row(r+120*t)[2]//79) % 79 for t in (0, 1, 10, 11)] == [78, 7, 0, 8])

# Both initially negative residuals become active on one matrix return.
m = lcm(4*8**2, 4*12**2)
n = row(order(T, m))[0]
check(n > 86 and (n-82+8) % 256 == 0 and (n-86+12) % 576 == 0)
check(val(n-82, 2) == 3 and ((n-82)//8) % 4 == 3)
check(val(n-86, 3) == 1)
check(3+5**2 == 3**3+1 == 28 and val(28-(3+5**2), 2) is None)
print("PASS: matrix periods, one-point and two-point controls, signed transport")
