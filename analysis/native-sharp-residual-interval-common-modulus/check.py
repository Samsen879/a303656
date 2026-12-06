from math import isqrt

def shifts(U):
    x = 1
    while x < U:
        y = 1
        while x + y <= U:
            yield x + y
            y *= 5
        x *= 3

def groups(L, U, Q=1, a=0):
    buckets = {}
    for s in shifts(U):
        h = (a-s) % Q
        lo = (max(0, L-s)-h+Q-1)//Q
        hi = (U-s-h)//Q
        if lo <= hi:
            buckets.setdefault(h, []).append((lo, hi))
    out = []
    for h, intervals in buckets.items():
        merged = []
        for lo, hi in sorted(intervals):
            if merged and lo <= merged[-1][1]+1:
                merged[-1] = (merged[-1][0], max(hi, merged[-1][1]))
            else:
                merged.append((lo, hi))
        out.extend((h, lo, hi) for lo, hi in merged)
    return sorted(out)

def inert_primes(limit):
    sieve = bytearray(b"\1")*(limit+1)
    sieve[:2] = b"\0\0"
    for p in range(2, isqrt(limit)+1):
        if sieve[p]:
            start = p*p
            sieve[start:limit+1:p] = b"\0"*((limit-start)//p+1)
    return [p for p in range(3, limit+1, 4) if sieve[p]]

L, U = 10**12, 1875000000000
Y = U-2
R = isqrt(Y)
assert 8*(U-L) == 7*L and R == 1369306
ss = list(shifts(U))
assert (len(ss), len(set(ss))) == (468, 467)
assert sum(U-max(L,s)+1 for s in ss) == 408844402948294
assert groups(L, U) == [(0, 0, Y)]

ps = inert_primes(R+500)
q1, q2 = [p for p in ps if p > R][:2]
assert (q1, q2) == (1369339, 1369391)
marks, seen, panel = [], [], {}
for p in ps:
    b, e = p, 0
    while b < q2:
        if b*q1 > Y:
            marks.append((b, p, e))
        b *= p*p
        e += 2
    b, e = p, 0
    while b <= R:
        b *= p*p
        e += 2
    seen.append(b)
    if e:
        panel[p] = e

assert marks == [(q1, q1, 0)]
assert max(q1, Y//q1) == q1 and len(panel) == 52513
assert (Y//q1).bit_length()+1 == 22
b1, b2 = sorted(seen)[:2]
assert (b1, b2) == (q1, q2)
assert min(b1*b2, 2**21*b1) == 1875160502549 > Y

p, q = list(panel)[-2:]
assert (p, q) == (1369223, 1369243)
assert panel[p] == panel[q] == 2 and p*q % 4 == 1
assert L <= p*q+2 == 1874799008191 <= U
