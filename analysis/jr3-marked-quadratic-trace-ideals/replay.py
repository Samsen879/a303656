from itertools import combinations
from math import gcd, isqrt, lcm


def check(condition, name):
    if not condition:
        raise ArithmeticError(name)


def is_prime(p):
    return p > 1 and all(p % d for d in range(2, isqrt(p) + 1))


def add(a, b):
    return a[0] + b[0], a[1] + b[1]


def scale(c, a):
    return c * a[0], c * a[1]


def mul(a, b, square):
    x, y = a
    z, w = b
    return x * z + square * y * w, x * w + y * z


def lam(j, modulus):
    power, base = (1, 0), (4, 1)
    while j:
        if j % 2:
            power = tuple(x % modulus for x in mul(power, base, 15))
        base = tuple(x % modulus for x in mul(base, base, 15))
        j //= 2
    return power


def res(shift, j, modulus):
    x, y = lam(j, modulus)
    return (70 * (x + 3 * y)**2 + 4 - shift) % modulus


def U(m, modulus=None):
    check(m > 0 and m % 2 == 1, "positive odd trace label")
    previous, current = (1, 0), (-25, -6)
    if m == 1:
        return previous
    for _ in range(3, m, 2):
        following = add(mul((-32, -6), current, -55), scale(-49, previous))
        if modulus is not None:
            following = tuple(v % modulus for v in following)
        previous, current = current, following
    return current


def norm(a):
    x, y = a
    return x*x + 55*y*y


def int_trace(m, trace, modulus=None):
    a, b = 2, trace
    for _ in range(m):
        following = trace*b - 49*a
        a, b = b, following if modulus is None else following % modulus
    return a


def K(m, modulus=None):
    value = int_trace(m, 56, modulus) - int_trace(m, -8, modulus)
    return value if modulus is None else value % modulus


def ideal_columns(a):
    # Basis (1,w) of the maximal order, w=(1+r)/2, w*w=w-14.
    x, y = a
    return [(x-y, 2*y), (-28*y, x+y)]


def ideal_sum_index(a, b):
    columns = ideal_columns(a) + ideal_columns(b)
    return gcd(*(x*w-y*z for (x, y), (z, w) in combinations(columns, 2)))


def vp(n, p):
    check(n != 0, "nonzero valuation input")
    depth = 0
    while n % p == 0:
        n //= p
        depth += 1
    return depth


def order_certificate(modulus, order, primes):
    check(lam(order, modulus) == (1 % modulus, 0), "full return")
    rest = order
    for q in primes:
        check(is_prime(q) and q != 1 and rest % q == 0, "order factor")
        check(lam(order // q, modulus) != (1 % modulus, 0), "exact order")
        rest //= q**vp(rest, q)
    check(rest == 1, "complete order support")


def glue(e, d, a, h):
    g = gcd(d, h)
    check((a-e) % g == 0, "compatible CRT")
    k = h // g
    t = ((a-e)//g * pow(d//g, -1, k)) % k if k > 1 else 0
    return e+d*t, d*k


def crt(congruences):
    e, d = 0, 1
    for a, h in congruences:
        e, d = glue(e, d, a, h)
    return e, d


def main():
    p, root = 1187, 124
    check(is_prime(p) and p % 4 == 3, "1187 inert over Q(i)")
    for radicand in (15, -33):
        check(pow(radicand, (p-1)//2, p) == p-1, "quadratic nonsquare")
    r2 = root + p * ((-(root*root + 55)//p)*pow(2*root, -1, p) % p)
    check((r2*r2+55) % (p*p) == 0 and r2 == 1221547, "marked root lift")
    beta = -4*pow(7,-1,p) % p, root*pow(35,-1,p) % p
    check(beta == lam(43, p) and (beta[0], -beta[1] % p) == lam(551, p),
          "actual oriented orbit")
    order_certificate(p, 297, (3, 11))
    check(297//gcd(297, 21) == 99 and 297//gcd(297, 275) == 27,
          "different marked orders")
    roots = [j for j in range(297) if res(10, j, p) == 0]
    check(roots == [21, 275], "all ordinary shift-10 addresses")

    fixture = {9: (1026795,1202745), 27: (935489,614866),
               99: (1346058,951296)}
    for m in (1, 3, 9, 27, 99, 297, 27*p, 99*p):
        q = p**(2+vp(m,p))
        a, b = U(m, q if m > 297 else None)
        values = tuple((a+b*v) % (p*p) for v in (r2, -r2))
        if m in fixture:
            check(values == fixture[m], "marked entries")
        exact_depths = ((1+vp(m,p))*(m % 99 == 0), (1+vp(m,p))*(m % 27 == 0))
        # One Hensel update lifts from p^2 to p^3 when needed.
        local_root = r2 - (r2*r2+55)*pow(2*r2, -1, q)
        check((local_root*local_root+55) % q == 0, "deeper marked root")
        deeper = tuple((a+b*v) % q for v in (local_root, -local_root))
        check(tuple(vp(v,p) for v in deeper) == exact_depths, "marked depth")
        if m <= 297:
            check(norm((a,b))*64 == K(m), "exact norm normalization")
        else:
            check(norm((a,b))*64 % q == K(m,q), "lifted norm residue")
    check(ideal_sum_index(U(27),U(99)) == norm(U(9)),
          "marked gcd index in the maximal order")
    check(vp(gcd(K(27),K(99)),p)-vp(K(9),p) == 1, "integer norm excess")
    check(min(vp(K(m,p**3),p) for m in (27*p,99*p))-vp(K(9*p,p**3),p) == 2,
          "integer norm excess at added p-depth")
    print("1187 marked valuations (m=9,27,99): (0,0), (0,1), (1,0)")
    print("maximal-order ideal gcd and rational excess 1,2: verified")

    check(res(10, 327612, p*p) == 236*p and lam(297*p,p*p) == (1,0),
          "original shift-10 witness and holding period")
    M = 2**11 * 29**2 * 47**2
    check(M == 3804710912, "native modulus")
    k = 10467840
    order_certificate(M, k, (2,3,5,29,47))
    locked = [(56,106),(0,211),(48645,48921),(0,97843)]
    j, period = crt([(0,k), *locked, (21,297), (0,p)])
    check((j,period) == (19957768089026388943065600,21948515196167894366799360),
          "shared native index and digit parity")
    check(lam(j,M) == lam(period,M) == (1,0), "shared full returns")
    for shift, prime, unit in ((2,211,92),(6,97843,47538),(10,p,236)):
        check(is_prime(prime) and prime % 4 == 3, "original inert witness")
        check(res(shift,j,prime*prime) == unit*prime, "original exact depth one")
    full_period = lcm(period, 44732, 48921*97843, 297*p)
    for prime in (211, 97843, p):
        check(lam(full_period,prime*prime) == (1,0), "full matrix digit lock")
    print("original common full return: units 92,47538,236, all depth one")

    ka = 31403520
    order_certificate(27*M, ka, (2,3,5,29,47))
    ja, _ = crt([(0,ka), *locked])
    check(lam(ja,27*M) == (1,0) and res(2,ja,211**2) == 92*211
          and res(6,ja,97843**2) == 47538*97843, "adverse original return")
    check(all(a % gcd(ka,297) != 0 for a in roots), "neither 1187 phase survives")
    print("adverse 27*M: exact return with both old locks, neither 1187 root")


if __name__ == "__main__":
    main()
