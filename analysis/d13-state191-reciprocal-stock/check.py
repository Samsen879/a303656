from math import gcd, isqrt

def h(n):
    return 3**n + 1

K = 34226703361
M, rem = divmod(h(4104)*h(72), h(1368)*h(216)*K)
assert rem == 0 and M.bit_length() == 4074 and gcd(M,K) == 1

L, U = 616035366399731492266849, 629284043240904691815553
B, d, D = 296728550909, 16416, 279072
caps = []
for r in (8, 9):
    residue = 1+d*((r-1)*pow(d,-1,17)%17)
    p0 = B+(residue-B)%D
    caps.append((p0+U//p0)//34)
assert caps == [71101961267, 71101970171]
cap = isqrt(max(caps))
assert cap == 266649

sieve = bytearray(cap+20)
small, orders = [], []
for p in range(2, len(sieve)):
    if sieve[p]:
        continue
    for k in range(p*p, len(sieve), p):
        sieve[k] = 1
    if p <= 12000:
        small.append(p)
    else:
        orders.append(p)
first_remaining = next(p for p in orders if p > cap)
orders = [p for p in orders if p <= cap]
assert first_remaining == 266663
assert (len(orders), orders[0], orders[-1]) == (21923,12007,266647)

W = d
for p in small:
    x = p
    while x*p <= 129187362:
        x *= p
    W *= x
v = pow(2,W,M)
assert gcd(v-1,M) == 1 and pow(2,W,K) == 1
gaps, position, previous, product = {}, 1, 0, 1
for ell in orders:
    gap = ell-previous
    if gap not in gaps:
        gaps[gap] = pow(v,gap,M)
    position = position*gaps[gap] % M
    product = product*(position-1) % M
    previous = ell
assert gcd(product,M) == 1
assert product % 2**64 == 10514435813753812691

other, base = 1, pow(2,W//2,M)
for ell in reversed(orders):
    other = other*(pow(base,2*ell,M)-1) % M
assert other == product
assert (isqrt(U)-1)//(d*first_remaining) == 181
assert (2120739740544-1)//(d*first_remaining) == 484
assert U-L < B*d*17*first_remaining
from hashlib import sha256
from json import loads
from pathlib import Path
import sys
if len(sys.argv)>1:
    raw=Path(sys.argv[1]).read_bytes()
    assert sha256(raw).hexdigest()=="4cb1119d4a020b7610ef6ba7f856a23a6bff0769622f1d2ddfd2bd3b38822eaa"
    assert int(dict(loads(raw))[33],16)==M
p,q=297216637633,2074048198273
lp,lq=292021,10528591
assert p%17==8 and q%17==9 and L<=p*q<=U and gcd(p*q,M)==1
assert ((q+1)//2)%lp==0 and ((p+1)//2)%lq==7785443
assert q==1+d*12*lq and lq%lp==(-pow(8208*12,-1,lp))%lp
print("PASS: all 21923 labels excluded on true stock, both signed bounds and one-way native adverse")
