from math import gcd

def h(j):
    return 3**j + 1

M, rem = divmod(h(4104)*h(72), h(1368)*h(216)*34226703361)
assert rem == 0 and M.bit_length() == 4074
assert gcd(M, 34226703361) == 1

W = 2
sieve = bytearray(12001)
for p in range(3, 12001, 2):
    if sieve[p]:
        continue
    for i in range(p*p, 12001, 2*p):
        sieve[i] = 1
    power = p
    while power*p <= 1060369870272:
        power *= p
    W *= power
assert W.bit_length() == 50783

def check(m, expected):
    def mul(a, b):
        c = [0] * m
        for i, x in enumerate(a):
            for j, y in enumerate(b):
                k = i+j
                c[k % m] += x*y*(3 if k >= m else 1)
        return tuple(x % M for x in c)

    def sub(a, b):
        return tuple((x-y) % M for x, y in zip(a,b))

    two = (2,) + (0,)*(m-1)
    T = (M-4,) + (M-2,)*(m-1)
    a, b = two, T
    for bit in bin(W)[2:]:
        middle = sub(mul(a,b), T)
        if bit == "0":
            a, b = sub(mul(a,a), two), middle
        else:
            a, b = middle, sub(mul(b,b), two)
    z = sub(a, two)
    if m == 4:
        z = mul(z, tuple((-x if i % 2 else x) for i,x in enumerate(z)))
        assert z[1] == z[3] == 0
        z = z[0], z[2]
    norm = (z[0]**2-3*z[1]**2) % M
    assert gcd(norm,M) == 1 and norm % 2**64 == expected

check(2, 6287836712685674550)
check(4, 4932131768166986056)

L, U = 616035366399731492266849, 629284043240904691815553
B, d, step = 296728550909, 16416, 279072
for r, cap in ((8,71101961267), (9,71101970171)):
    residue = 1+d*((r-1)*pow(d,-1,17)%17)
    p0 = B+(residue-B)%step
    total = p0+U//p0
    assert total//34 == cap
    den = d*d*cap
    assert (L-total+den)//den == 32151
assert 71101970171//(12007*12011) == 493
print("PASS: both exact owner-33 Lucas stock norms and both native reciprocal-label bounds")
