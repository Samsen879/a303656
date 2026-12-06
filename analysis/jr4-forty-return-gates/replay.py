from collections import Counter
from math import gcd, isqrt, lcm, prod
from pathlib import Path

T, I = (4, 3, 5, 4), (1, 0, 0, 1)
SHIFTS = (2, 6, 10)
OLD_GATE = (29, 53, 239)


def check(condition, subject):
    if not condition:
        raise ArithmeticError(subject)


def mul(a, b, m):
    return tuple(sum(a[2*i+t]*b[2*t+j] for t in range(2)) % m
                 for i in range(2) for j in range(2))


def power(j, m):
    a, result = T, I
    while j:
        if j & 1:
            result = mul(result, a, m)
        a, j = mul(a, a, m), j // 2
    return result


def nmod(j, m):
    a, b, _, _ = power(j, m)
    return (70*(a+b)**2+4) % m


def prime(p):
    return p >= 2 and all(p % d for d in range(2, isqrt(p)+1))


def prime_divisors(n):
    d = 2
    while d*d <= n:
        if n % d == 0:
            yield d
            while n % d == 0:
                n //= d
        d += 1
    if n > 1:
        yield n


def merge(a, m, b, n):
    g = gcd(m, n)
    check((b-a) % g == 0, ("incompatible", a, m, b, n))
    q = n // g
    t = 0 if q == 1 else ((b-a)//g)*pow(m//g, -1, q) % q
    return a+m*t, lcm(m,n)


def address(p, h, a):
    return p*(a*pow(p,-1,h) % h)


def local(s, p, h, a, d):
    check(prime(p) and p % 4 == 3, ("prime", p))
    check(0 < a < h and 0 < d < p and gcd(p,h) == 1, ("data", p, h, a, d))
    j0 = address(p,h,a)
    check(j0 % h == a and j0 % p == 0, ("base CRT", p, h))
    m = p*p
    sign = power(p*h, m)
    check(sign in (I, (m-1,0,0,m-1)), ("signed period", p, h))
    check((nmod(j0,m)-s) % m == p*d, ("valuation", s, p, j0))
    return sign == I


def joint(k, row):
    e, D = 0, k
    for s, (p,h,a,d) in zip(SHIFTS, row):
        e,D = merge(e,D,address(p,h,a),p*h)
    check(0 <= e < D and e % k == D % k == 0, "joint return clock")
    for s, (p,h,a,d) in zip(SHIFTS, row):
        m = p*p
        check(D % (p*h) == 0, "keep the whole witness progression")
        check((nmod(e,m)-s) % m == p*d, ("joint valuation", s, p))
    return e,D


def order_on_prime(p):
    bound = p-1 if pow(15,(p-1)//2,p) == 1 else p+1
    check(power(bound,p) == I, ("prime order bound", p))
    for d in list(prime_divisors(bound)):
        while bound % d == 0 and power(bound//d,p) == I:
            bound //= d
    check(power(bound,p) == I and all(power(bound//d,p) != I
          for d in prime_divisors(bound)), ("exact prime order", p))
    return bound


rows = [[tuple(map(int, item.split("/"))) for item in line.split()]
        for line in Path(__file__).with_name("table.txt").read_text().splitlines()]
check(len(rows) == 39 and all(len(row) == 3 and all(len(x) == 4 for x in row)
                             for row in rows), "39 triples")
H = [h for row in rows for _,h,_,_ in row]
check(all(prime(h) for h in H+list(OLD_GATE)), "gate primes")
check(len(set(H)) == 117 and not set(H).intersection(OLD_GATE),
      "117 distinct new gate primes")
signs = Counter()
for row in rows:
    check(len({x for p,h,_,_ in row for x in (p,h)}) == 6,
          "no p/h overlap within a row")
    for s, (p,h,a,d) in zip(SHIFTS, row):
        signs[local(s,p,h,a,d)] += 1
    # A control for arbitrary high witness-prime powers in k. It is not an M.
    synthetic_k = 2**8*prod(p**3 for p,_,_,_ in row)
    check(all(gcd(synthetic_k,h)==1 for _,h,_,_ in row), "clear synthetic gate")
    joint(synthetic_k, row)
check(signs == {True:60,False:57}, "signed period counts")

# Independent CRT realization of the old gate, with its necessary even address.
old = [(211,106,56,92),(479,239,10,221),(59,29,11,20)]
for s, (p,h,a,d) in zip(SHIFTS, old):
    local(s,p,h,a,d)
check(all(gcd(p*h,r*s)==1
          for i,(p,h,_,_) in enumerate(old) for r,s,_,_ in old[:i]),
      "old CRT moduli")

# Genuine M=59, outside the old gate. The full matrix order really is 58.
M, k = 59, 58
check(power(k,M) == I and power(29,M) != I and power(2,M) != I, "ord_59")
check(gcd(k,prod(OLD_GATE)) == 29, "old gate closed")
for row in rows:
    e,D = joint(k,row)
    check(power(e,M) == I and power(D,M) == I, "actual full matrix returns")
e,D = joint(k,rows[0])
check((e,D)==(13897866053528270105241834,26026001352422703547557742),
      "actual M=59 seed and step")

# An actual modulus on which no one of these forty gates applies.
mins = [min(OLD_GATE)]+[min(h for _,h,_,_ in row) for row in rows]
B = prod(mins)
check(10**129 < B < 10**130 and B.bit_length() == 429, "decimal and bit threshold")
M_adverse = B*B
local_orders = []
for p in mins:
    t = order_on_prime(p)
    check(power(t,p*p) != I and power(p*t,p*p) == I, ("native lift", p))
    local_orders.append(p*t)
k_adverse = lcm(*local_orders)
check(k_adverse % B == 0 and power(k_adverse,M_adverse)==I,
      "actual order blocks all forty gates")
check(k_adverse <= 2*M_adverse and
      k_adverse//(k_adverse & -k_adverse) <= M_adverse, "native order bounds")

print("117 signed periods and exact valuations: +I=60, -I=57")
print("39 actual M=59 progressions and 39 synthetic clock controls: PASS")
print("M=59 first joint seed/step:", e,D)
print("B =",B)
print("actual blocked-gate modulus B^2: digits",len(str(M_adverse)),
      "exact order digits",len(str(k_adverse)))
