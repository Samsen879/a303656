from hashlib import sha256
from json import loads
from math import gcd, prod
from pathlib import Path
import sys

raw = Path(sys.argv[1]).read_bytes()
assert sha256(raw).hexdigest() == (
    "9fddd632cc9a9a1f14e8d1bbd89d6569faeaa058a88cbbd88dc23daa20733b88")

def exact(a, b):
    q, r = divmod(a, b)
    assert r == 0
    return q

def phi(n):
    ps = [p for p in (2,3,17,19) if n % p == 0]
    a = b = 1
    for mask in range(1 << len(ps)):
        j = n // prod(p for i,p in enumerate(ps) if mask >> i & 1)
        if mask.bit_count() % 2:
            b *= 3**j-1
        else:
            a *= 3**j-1
    return exact(a,b)

g, B = 3**22610, 3**92378
A, S = (B-g)//2, (B+g)//2
row = loads(raw)[0]
a = int(row["a_hex"],16)
d = row["q"]*3**row["ell"]*prod(phi(j) for j in row["J"])
U = exact(169*(a*a+d*d)+exact(A,a)**2+exact(S,d)**2,26)
assert U % 2**32 == 1694572635
assert sha256(format(U,"x").encode()).hexdigest() == row["expected_U_hex_sha256"]

E = 9824664692498665570145013293200417
H = phi(15504)*exact(phi(139536),5302369)
N = exact(S,g*H)
assert sha256(format(N,"x").encode()).hexdigest() == (
    "fa8f9ee0dae26a17c0e307ac75f6db880ac882a061b18f7157208551755d7fa2")
Q = exact(N,E)
C = 26*(U-B)
T = g*Q-13*H*E
delta = C-T*T, C+52*A-T*T

def leg(a,p):
    return {0:0, 1:1, p-1:-1}[pow(a,(p-1)//2,p)]

for p, signs in [(266663,(-1,1)), (266671,(-1,-1)),
                 (266677,(1,1)), (266683,(1,-1)), (292021,(1,-1))]:
    assert tuple(leg(x,p) for x in delta) == signs
assert tuple(x%292021 for x in delta) == (110050,166475)

def jacobi(a,n):
    a %= n
    sign = 1
    while a:
        while a % 2 == 0:
            a //= 2
            if n % 8 in (3,5):
                sign = -sign
        a,n = n,a
        if a % 4 == n % 4 == 3:
            sign = -sign
        a %= n
    assert n == 1
    return sign

def test(x,d):
    while (c := gcd(x,d)) != 1:
        d //= c
    return jacobi(x,d)

L, Ht = 616035366399731492266849, 629284043240904691815553
for p,q,expected in [
    (296767052641,2075822817121,(1,-1)),
    (296798538529,2075601283201,(-1,-1)),
]:
    u = p*q
    assert L <= u <= Ht and u%279072 == 131329 and E*u%32 == 1
    assert tuple(test(x,(u+1)//2) for x in delta) == expected

M = exact((3**4104+1)*(3**72+1),
          (3**1368+1)*(3**216+1)*34226703361)
assert gcd(M,exact(Q,M)) == 1
W, primes = 16416, []
for p in range(2,12001):
    if any(p%q == 0 for q in primes if q*q <= p):
        continue
    primes.append(p)
    x = p
    while x*p <= 129187362:
        x *= p
    W *= x
assert gcd(pow(2,W*266677,M)-1,M) == 1
print("PASS: original receiver and quotient, independent characters, both Jacobi controls, and true stock adverse")
