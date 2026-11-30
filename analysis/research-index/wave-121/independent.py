"""Exact independent controls. Requires SymPy for finite-field factorization."""
from collections import Counter
from fractions import Fraction
from math import gcd, isqrt, prod
import warnings

from sympy import Poly, factor_list, jacobi_symbol, symbols
from sympy.utilities.exceptions import SymPyDeprecationWarning

A = 3**540 - 3**113 + 7986363
B = 27**27 * A**7 - 7**7 * 20**20
t = 5**10
C, rem = divmod(t**27 - t**20 + A, 441 * 39929)
assert rem == 0 and C.bit_length() == 832 and C > 0
assert gcd(C, 10*A*B) == 1 and (A % 9, A % 8, B % 3, B % 8) == (6, 1, 2, 3)
assert [int(jacobi_symbol(d, C)) for d in (-A, B, -A*B)] == [1, -1, -1]

x = symbols("x")
G = Poly(x**27 - x**20 + A, x)
F = G.compose(Poly(x*x, x))
assert G.discriminant() == -A**19*B
assert F.discriminant() == -4**27*A*G.discriminant()**2

def factors(poly, p):
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", SymPyDeprecationWarning)
        _, fs = factor_list(poly, modulus=p)
    assert all(e == 1 for _, e in fs)
    return [g for g, _ in fs]

for prime, expected in [(2, [8, 19]), (5, [10, 17])]:
    assert sorted(g.degree() for g in factors(G, prime)) == expected
signed = {}
f19 = factors(F, 19)
for g in factors(G, 19):
    lift = g.compose(Poly(x*x, x, modulus=19))
    ds = sorted(h.degree() for h in f19 if lift.rem(h).is_zero)
    d = g.degree()
    assert ds in ([2*d], [d, d])
    signed[d] = "-" if ds == [2*d] else "+"
assert signed == {1: "+", 3: "-", 5: "+", 18: "-"}
assert F.eval(6) % 19 == 0 and C % 19 == 18
print("1573 independent exact discriminants, Jacobi characters, and marked signed cycles", sorted(signed.items()))

labels = (20748,45220,13260,184756,15708,20020,12540)
old_primes = (73,1181,29,5501,53,956353,5301533)
initial = 8732953510580026147810689787569370037240378698023
moduli = [2*prod(p*p for p in old_primes)]
residues = [initial]
bound = 101399
sieve = bytearray(b'\1')*(bound + 1)
for p in range(2, isqrt(bound) + 1):
    if sieve[p]:
        sieve[p*p::p] = bytes((bound-p*p)//p + 1)
for p in range(3, bound + 1, 4):
    if sieve[p]:
        a = [pow(3,c//2,p) for c in labels]
        bad = {sign*v % p for v in a for sign in (-1,1)}
        residues.append(next(s for s in range(15) if (a[3]+2*s*s) % p not in bad))
        moduli.append(p)
T = prod(moduli)
def crt_term(r, m):
    complement = T//m
    return r*complement*pow(complement,-1,m)
k = sum(crt_term(r,m) for r,m in zip(residues,moduli)) % T
assert (T.bit_length(), k.bit_length(), k >> 73136, k % 2**64) == (
    73201, 73200, 11018518487015651349, 17396238690116892453)
b = 3**46189
b2 = b*b
def ordinary(k):
    return k > 0 and (b2 + 2*k*k)**2 < 2*b2*b2 + 25
assert not ordinary(k-T) and ordinary(k+88*T) and not ordinary(k+89*T)
a = [3**c for j,c in enumerate(labels,1) if j != 4]

# Uniform counting margin with log(Q) <= sqrt(Q) and Q >= 2**24.
assert Fraction(1,256) > Fraction(4,2**24) + Fraction(3,2**12)
for index in range(89):
    U = b2 + 2*(k+index*T)**2
    Q = isqrt(U)//128
    assert Q >= 2**24 and (256*Q)**2 >= U
    # Delta=a/(U+r): lower a/(2U) and upper a/U.
    assert min(a)*Q*Q >= 8192*U
    assert max(a)*Q*2048 <= U
    assert max(a)*12 < U and 10000*(U*U-max(a)) > 9801*U*U

for index, low in [(0,2534138955),(1,67265501),(73,2543325070),(88,908442116)]:
    U = b2 + 2*(k+index*T)**2
    Q = isqrt(U)//128
    q = (Q+1)//2
    q += (1-q)%3
    p = (q-1)//3
    assert Q <= 2*q <= 2*Q and q <= 4*p and 2*p <= q and gcd(p,q) == 1
    m = p*p + q*q
    for ai in a:
        # Scale before integer square rooting, so the fractional window is a remainder.
        n = 256**2*m*m*(U*U-ai)
        scaled = isqrt(n)
        assert 1 <= scaled % 256 <= 255
        if scaled % 256 == 255:
            assert n == scaled**2
    mid = Fraction(2*U*p*p,m)
    D = (2*mid.numerator+mid.denominator)//(2*mid.denominator)
    assert D % 2**32 == low
    for n,d,sign in [(p*U-3*q,q*U,-1), (p*U+3*q,q*U,1)]:
        assert sign*(2*U*n*n-D*(d*d+n*n))>0
    assert all(isqrt(2*U*D-ai-D*D)**2 != 2*U*D-ai-D*D for ai in a)
    print("1576 anchor", index, D.bit_length(), low)
assert 2*41*17-81-17**2 == 32**2 and 3*24+4*32 == 5*40
print("1576 direct CRT, 89 exact bounds, 24 native negative gates and literal positive control")
