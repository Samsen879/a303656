from math import gcd, isqrt

def forms(K):
    def red(a, r):
        while True:
            r = (r+(a-1)//2) % a-(a-1)//2
            c, rem = divmod(r*r+K, a)
            assert rem == 0
            if a <= c:
                return a, abs(r) if a == c else r
            a, r = c, -r

    def mul(F, G):
        a, r = F
        b, s = G
        rows = ((a*b, 0), (a*s, a), (b*r, b), (r*s-K, r+s))
        d, x = a, a*s
        for u, v in rows[2:]:
            if v:
                e = gcd(d, v)
                j = pow(d//e, -1, abs(v)//e)
                x, d = j*x+((e-d*j)//v)*u, e
        A = gcd(*(u-(v//d)*x for u, v in rows))
        assert A % d == x % d == 0
        return red(A//d, x//d)

    def power(F, e):
        R = (1, 0)
        while e:
            if e & 1:
                R = mul(R, F)
            F = mul(F, F)
            e //= 2
        return R

    return red, power

def kernel(D):
    red, power = forms(4*D)
    S, T = red(8, -2), red(4, 0)
    assert power(S, 2) == T != (1, 0)
    assert power(T, 2) == (1, 0)
    return S, T

def v2(n):
    return (abs(n) & -abs(n)).bit_length()-1

def check_annihilator(D, M):
    red, power = forms(4*D)
    g, T = red(3, 1), kernel(D)[1]
    z = power(g, M)
    assert z in ((1, 0), T)
    t = v2(M)
    if z == T:
        return t+1
    z = power(g, M >> t)
    for i in range(t+1):
        if z == (1, 0):
            return i
        z = power(z, 2)
    raise AssertionError

for D, m, a, b in ((17, 4, 8, 1), (737, 10, 109, 8)):
    assert a*a+D*b*b == 3**m and a % 3
    orders = []
    for j in range(6):
        s = 2**j
        red, power = forms(D*s*s)
        g = red(3, (-s) % 3)
        if a % 2:
            L = m*2**max(0, j-v2(b))
        else:
            L = m if j == 0 else 2*m*2**max(0, j-1-v2(a))
        assert power(g, L) == (1, 0)
        for p in (2, 5):
            if L % p == 0:
                assert power(g, L//p) != (1, 0)
        orders.append(L)
    print(D, orders, check_annihilator(D, m))

C, rem = divmod(3**540+5**270+7986363-3**113-5**200, 441*39929)
assert rem == 0 and C.bit_length() == 832 and C % 48 == 17
assert kernel(C) == ((8, -2), (4, 0))
print("literal kernel", kernel(C))

for d, a, b in ((593, 1, 76), (737, 14, 66)):
    factors = ([(593, 1)] if d == 593 else [(11, 1), (67, 1)])
    factors += [(17, 2*a), (41, 2*b)]
    f = 17**a * 41**b
    D = d*f*f
    assert D.bit_length() == 832 and D % 48 == 17
    if d == 593:
        assert D == (8*f)**2+(23*f)**2
    else:
        assert D % 11 == 0 and D % 121 != 0
    kernel(D)
    count = 0
    for mask in range(1 << len(factors)):
        U = 1
        for i, (p, e) in enumerate(factors):
            assert all(p % q for q in range(2, isqrt(p)+1))
            if mask >> i & 1:
                U *= p**e
        V = D//U
        if U % 4 == 1 and all(
            pow(V if U % p == 0 else U, (p-1)//2, p)
            == pow(2, (p-1)//2, p) for p, _ in factors
        ):
            count += 1
    assert count == (4 if d == 593 else 0)
    print("fourth-power gate", d, count)
