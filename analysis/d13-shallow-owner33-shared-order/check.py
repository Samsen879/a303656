from math import gcd, prod

d, cap = 16416, 129187362
K = 34226703361
M, rem = divmod(
    (3**4104 + 1) * (3**72 + 1),
    (3**1368 + 1) * (3**216 + 1) * K,
)
assert rem == 0 and M.bit_length() == 4074

primes = []
powers = []
for r in range(2, 12001):
    if any(r % t == 0 for t in primes if t*t <= r):
        continue
    primes.append(r)
    x = r
    while x*r <= cap:
        x *= r
    powers.append(x)
W = d * prod(powers)
v = pow(2, W, M)
assert W.bit_length() == 34251 and gcd(v-1, M) == 1

L, U = 616035366399731492102689, 629284043240904691930465
def height(a, b, ell):
    return (1+d*a*ell)*(1+d*b*ell)

assert U // (d*4000000)**2 == 145
assert [(a,b) for a in range(1, 13) for b in range(a+17, 8*a, 17)
        if a*b <= 145] == [(3,20),(4,21),(5,22),(6,23)]
rows = [
    (3,20,6172483,6238503,144),
    (4,21,5216700,5272497,98),
    (5,22,4558681,4607439,115),
    (6,23,4070015,4113547,66),
]
for a,b,lo,hi,count in rows:
    assert height(a,b,lo-1) < L <= height(a,b,lo)
    assert height(a,b,hi) <= U < height(a,b,hi+1)
    products, kept = [1,1,1], 0
    for r in range(17):
        if (1+d*a*r) % 17 not in (8,9):
            continue
        for ell in range(lo+(r-lo)%17, hi+1, 17):
            p, q = 1+d*a*ell, 1+d*b*ell
            if any(ell%t*p%t*q%t == 0 for t in primes if t <= 97):
                continue
            kept += 1
            for i, value in enumerate((p, q, pow(v,ell,M)-1)):
                products[i] = products[i]*value % M
    assert kept == count and all(gcd(x,M) == 1 for x in products)

assert height(7,24,3728218) <= U < height(7,24,3728219)
from hashlib import sha256
from pathlib import Path
import json,sys
if len(sys.argv)>1:
    raw=Path(sys.argv[1]).read_bytes()
    assert sha256(raw).hexdigest()=="4cb1119d4a020b7610ef6ba7f856a23a6bff0769622f1d2ddfd2bd3b38822eaa"
    assert int(dict(json.loads(raw))[33],16)==M
assert gcd(304529391073*2030195940481,M)==1
print("PASS: stock-33 large-order restriction and 423 exact state-115 survivor controls")
