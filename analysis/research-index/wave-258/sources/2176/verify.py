from itertools import product
from math import gcd, isqrt, prod

Q = 25000
C, rem = divmod(
    3**540 + 5**270 + 7986363 - 3**113 - 5**200, 441*39929
)
assert rem == 0 and C.bit_length() == 832
n = Q*Q*49*39929*C
r, rem = divmod(Q*Q*(3**113-7986363) + 8*5**70 + 1, 9)
assert rem == 0 and gcd(n, r) == 1
assert n % 128 == 64 and r % 8 == 1
assert n % 49 == 0 and n//49 % 7 == 2 and r % 7 == 3

p, q, s, P = 37, 41, 67362697, (
    114399845016951322909879911366867541743002035181
)
bases = (p, q, s, P)
S = p*q*s
D = S*P
assert r == 3*1627*D
H = 4*n + 2*r
assert S*P**3 > H//D**2
assert P > S*S and P**9 > H*S**14

def powers(base, limit):
    x = base
    while x <= limit:
        yield x
        x *= base

def eligible(k):
    return k % 8 == 1 and k % 7 in (3, 5, 6)

def check_square(X, Y, k, counts):
    assert X*Y == r*k and gcd(X, Y) == 1
    if (X-Y) % 112:
        return
    counts[2] += 1
    v2 = n*k - ((X-Y)//2)**2
    if v2 >= 0:
        counts[3] += 1
        assert isqrt(v2)**2 != v2

same = [0]*4
for h in (1, 3, 1627, 4881):
    d = h*D
    cap = H//d**2
    for z in powers(P, cap//S):
        for x in powers(p, cap//(z*q*s)):
            for y in powers(q, cap//(z*x*s)):
                for w in powers(s, cap//(z*x*y)):
                    same[0] += 1
                    k = z*x*y*w
                    if eligible(k):
                        same[1] += 1
                        check_square(d*k, r//d, k, same)
assert same == [31155, 7887, 1303, 1303]

divisors = [P*h for h in (1, 3, 1627, 4881)]
for base in (p, q, s):
    divisors += [base*d for d in divisors]

mixed = [0]*4
for f in range(1, 7):
    for a, b, c in product(range(1, 2*f+1), repeat=3):
        blocks = (p**a, q**b, s**c, P**f)
        k = prod(blocks)
        mixed[0] += 1
        if not eligible(k):
            continue
        mixed[1] += 1
        for d in divisors:
            if d % D == 0:
                continue
            X = d*prod(x for base, x in zip(bases, blocks) if d % base == 0)
            check_square(X, r*k//X, k, mixed)
assert mixed == [3528, 882, 4118, 619]
print("PASS same-side and mixed exponent-region exclusions")
