"""ARITHMETIC §3 (P-WD3-09): primitive prime factors of A_d = gcd(Phi_d(9), Phi_{2d}(5)).

For odd d <= NMAX (exact big-integer arithmetic, independent of the author's GMP code):
 (a) if d is squarefree and d > P^+(d)^2, no prime factor l > 3 of A_d divides d;
 (b) every inert l | A_d with l not dividing 2d has ord_l 9 = d and ord_l 5 = 2d
     (equivalently h = g = d and 5^d = -1);
 (c) conversely every inert l <= LMAX with h_l = g_l = d <= NMAX and 5^d = -1 divides A_d;
 (d) d = 21: 7 | A_21 although h_7 = g_7 = 3 (the non-primitive case that (a) excludes);
 (e) reproduce REPORT §4 counts for 1 < d <= 2001:  pairs l | B_d = gcd(Phi_d(9),Phi_d(25)) with
     l > d;  inert ones;  inert and l | A_d.   (author: 253 / 208 / 106)
"""
import sys, os, signal
sys.path.insert(0, os.path.dirname(__file__))
from math import gcd
import sympy
from nt import cyclotomic_value, factor, primes_upto, mult_order

NMAX = 2001
LMAX = 2_000_000
SMALLP = primes_upto(200000)


class TO(Exception):
    pass


def _alarm(*a):
    raise TO


signal.signal(signal.SIGALRM, _alarm)


def prime_factors(n):
    fs = set()
    for p in SMALLP:
        if p * p > n:
            break
        if n % p == 0:
            fs.add(p)
            while n % p == 0:
                n //= p
    if n == 1:
        return fs, True
    if sympy.isprime(n):
        fs.add(n)
        return fs, True
    signal.alarm(60)
    try:
        f = sympy.factorint(n)
        signal.alarm(0)
        fs |= set(f)
        return fs, True
    except TO:
        return fs, False


def has_order(a, l, n):
    """ord_l(a) == n exactly (n | l-1 not assumed)"""
    if pow(a, n, l) != 1:
        return False
    return all(pow(a, n // q, l) != 1 for q in factor(n))


okA = okB = okC = True
unfactored = []
pairs = inert = inert_neg = 0
nonprim = []
Aprimes = {}
for d in range(3, NMAX + 1, 2):
    c9 = cyclotomic_value(d, 9)
    Bd = gcd(c9, cyclotomic_value(d, 25))
    Ad = gcd(c9, cyclotomic_value(2 * d, 5))
    assert Bd % Ad == 0
    fsB, done = prime_factors(Bd)
    if not done:
        unfactored.append(d)
    fd = factor(d)
    sqf = all(e == 1 for e in fd.values())
    for l in fsB:
        if l <= 3:
            continue
        isA = Ad % l == 0
        if l > d:
            pairs += 1
            if l % 4 == 3:
                inert += 1
                inert_neg += isA
        if isA and l % 4 == 3:
            Aprimes.setdefault(d, set()).add(l)
            if d % l == 0:
                nonprim.append((d, l, mult_order(9, l), mult_order(25, l)))
                if sqf and d > max(fd) ** 2:
                    okA = False
            elif (2 * d) % l != 0:
                if not (has_order(9, l, d) and has_order(5, l, 2 * d)):
                    okB = False
                    print("only-if failure", d, l)
print(f"odd 3<=d<={NMAX}: B_d pairs l>d = {pairs}, inert = {inert}, inert & l|A_d = {inert_neg}  "
      f"(author: 253 / 208 / 106)  {'MATCH' if (pairs, inert, inert_neg) == (253, 208, 106) else 'DIFFER'}")
print("unfactored B_d:", unfactored if unfactored else "none")
print("(a) squarefree d > P^+(d)^2 has no non-primitive inert factor:", "PASS" if okA else "FAIL")
print("    non-primitive inert factors found (d, l, h_l, g_l):", nonprim[:12], f"... total {len(nonprim)}")
print("(b) inert l | A_d, l not | 2d  =>  ord 9 = d, ord 5 = 2d:", "PASS" if okB else "FAIL")
ex = [t for t in nonprim if t[0] == 21]
print("(d) d=21 example:", ex, "PASS" if ex and ex[0][1] == 7 and ex[0][2] == ex[0][3] == 3 else "FAIL")
# (c) converse from the prime side
cnt = 0
for l in primes_upto(LMAX):
    if l <= 3 or l % 4 != 3:
        continue
    h = mult_order(9, l)
    if h > NMAX or h == 1:
        continue
    g = mult_order(25, l)
    if g == h and pow(5, h, l) == l - 1:
        cnt += 1
        if l not in Aprimes.get(h, set()):
            okC = False
            print("if-direction failure", l, h)
print(f"(c) inert l <= {LMAX} with h=g=d<={NMAX}, 5^d=-1: {cnt} primes, all divide A_d:", "PASS" if okC else "FAIL")
print("ALL", "PASS" if (okA and okB and okC and ex) else "FAIL")
