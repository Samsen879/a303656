from base64 import b64decode
from gzip import decompress
from hashlib import sha256
from json import dump
from math import gcd, isqrt, prod
from pathlib import Path

heads = [
    1651776657511840695504078621593304158506769321,
    559453322002648661905201128363755403592286465847032194497336559907236920885743998027488955307114055388285577,
    9155819068882087169902956326497609810222950440624340116855850180679228754632417627132837278090807373337384719277646886501,
]
tails = (91848864367801, 11143086544357, 3300206346891547)
p56 = 69852126908257481

def leaf(n, qs):
    for q in qs:
        assert q > 1 and all(q % d for d in range(2, isqrt(q)+1))
    f = prod(qs)
    assert f*f > n and (n-1) % f == 0 and pow(2, n-1, n) == 1
    assert all(gcd(pow(2, (n-1)//q, n)-1, n) == 1 for q in qs)

for n, qs in ((p56, (25603, 1335637)), (tails[0], (7487, 119569)),
              (tails[1], (5835311,)), (tails[2], (1061377333,))):
    leaf(n, qs)

def add(P, Q, n, a):
    if P is None:
        return Q
    if Q is None:
        return P
    x, y = P
    u, v = Q
    if x == u:
        if (y+v) % n == 0:
            return None
        assert y == v
        k = (3*x*x+a)*pow(2*y, -1, n) % n
    else:
        k = (v-y)*pow(u-x, -1, n) % n
    w = (k*k-x-u) % n
    return w, (k*(x-w)-y) % n

def mul(P, k, n, a):
    Q = None
    for bit in bin(k)[2:]:
        Q = add(Q, Q, n, a)
        if bit == "1":
            Q = add(Q, P, n, a)
    return Q

blob = b"".join(Path("m3_batch_ecpp.b64").read_bytes().split())
raw = decompress(b64decode(blob, validate=True))
assert len(raw) == 2835
assert sha256(raw).hexdigest() == (
    "27d1b70a3793b55fe41d779e21ebb517c45ce06dde759d01572aba059be4822b")
stream = iter(raw)

def read(k):
    return int.from_bytes(bytes(next(stream) for _ in range(k)), "big")

def val():
    return read(next(stream))

certs = []
for n, tail, steps in zip(heads, tails, (5, 14, 13)):
    assert next(stream) == steps
    rows = []
    for _ in range(steps):
        t, s, a = val(), val(), val()
        t = -(t//2)-1 if t % 2 else t//2
        d = (n.bit_length()+7)//8
        x, y = read(d), read(d)
        assert t*t < 4*n and s > 0 and gcd(n, 6) == 1
        q, rem = divmod(n+1-t, s)
        assert rem == 0 and (isqrt(isqrt(n))+2)**2 < q < n
        B = (y*y-x*x*x-a*x) % n
        assert gcd(4*a**3+27*B*B, n) == 1
        S = mul((x % n, y % n), s, n, a % n)
        assert S is not None and mul(S, q, n, a % n) is None
        rows.append([n, t, s, a, [x, y]])
        n = q
    assert n == tail
    certs.append(rows)
assert next(stream, None) is None

with open("m3_batch_pari.json", "w") as f:
    dump(certs, f)
print("Certified", p56, *heads)
