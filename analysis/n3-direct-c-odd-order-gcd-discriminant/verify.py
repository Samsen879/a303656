from hashlib import sha256
from itertools import combinations
from math import gcd, isqrt

M0 = 441 * 39929
terms = (3**540, 5**270, 3**113, 5**200)
offset = 7986363
C, rem = divmod(terms[0] + terms[1] - terms[2] - terms[3] + offset, M0)
assert rem == 0 and C.bit_length() == 832
assert sha256(str(C).encode()).hexdigest() == (
    "1d7133d0279c32a30104a1fa3bc341bd1ac849c382fde9819570c0aa9845d7d2"
)

def test(n, offset):
    assert n % 16 == 1 and n % 3 == 2
    assert gcd(n, M0 * 3 * 5 * offset) == 1
    x, y, u, v = terms
    assert (x + y - u - v + offset) % n == 0
    z = [pow(t, 1 << n.bit_length(), n) for t in (*terms, offset)]
    disc = 1
    for a, b in combinations(z, 2):
        disc = disc * (a - b) % n
    A = z[0] * pow(z[2], -1, n) % n
    B = z[1] * pow(z[3], -1, n) % n
    return gcd(n, disc), gcd(n, (A-B)*(A*B-1))

assert test(C, offset) == (1, 1)
hit, _ = test(737, 510)
assert hit == 11 and 737 % hit == 0 and gcd(hit, 737//hit) == 1
assert hit % 4 == 3

assert test(35249, 28855) == (1, 1)
assert 35249 == 32**2 + 185**2
assert test(4577, 3238) == (1, 1)
assert 4577 == 23*199
for p in (23, 199):
    assert p % 4 == 3 and all(p % d for d in range(2, isqrt(p)+1))
from math import prod
def order_divisibility_limit(n,B):
    primes=bytearray(b"\1")*(B+1);primes[:2]=b"\0\0"
    for p in range(2,isqrt(B)+1):
        if primes[p]:
            primes[p*p:B+1:p]=b"\0"*((B-p*p)//p+1)
    k=[]
    for p in range(3,B+1,2):
        if primes[p]:
            q=p
            while q<=B//p:
                q*=p
            k.append(q)
    exponent=prod(k)<<n.bit_length()
    return tuple(gcd(pow(a,exponent,n)-1,n) for a in (3,5))
B=10**6
assert order_divisibility_limit(C,B)==(1,1)
print("Both native odd order parts have a prime power above the screen.")
