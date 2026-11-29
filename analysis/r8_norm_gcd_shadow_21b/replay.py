from functools import lru_cache
from hashlib import sha256
from math import gcd, isqrt, prod
from pathlib import Path
import sys

data = Path(sys.argv[1]).read_bytes()
assert sha256(data).hexdigest() == (
    "333481398bf63d8623b05cf61a149dec5fe67e3ae4d9833866e3e4082fd6a837")
targets = list(map(int, data.splitlines()))
assert len(targets) == 2483 and targets == sorted(set(targets))

limit = isqrt(max(targets))
sieve = bytearray(b"\1") * (limit+1)
sieve[:2] = b"\0\0"
for p in range(2, isqrt(limit)+1):
    if sieve[p]:
        sieve[p*p::p] = b"\0" * (1+(limit-p*p)//p)
primes = [p for p in range(2, limit+1) if sieve[p]]

@lru_cache(maxsize=150000)
def kernel(x):
    odd = set()
    for p in primes:
        if p*p > x:
            break
        parity = 0
        while x % p == 0:
            x //= p
            parity ^= 1
        if parity and p not in (2, 5):
            if p % 4 == 3:
                return None
            odd.add(p)
    if x not in (1, 2, 5):
        if x % 4 == 3:
            return None
        odd.add(x)
    return frozenset(odd)

weights = [(c,d,3**c+5**d) for c in range(23) for d in range(16)
           if 3**c+5**d < max(targets)]
assert 3**23 > max(targets) and 5**16 > max(targets)
for n in targets:
    rows = [(c,d,n-w) for c,d,w in weights if w<n]
    best = [n]*4
    shadow = n
    for c,d,r in rows:
        K = kernel(r)
        if K is None:
            continue
        assert len(K) >= 2
        floor = (2-n%2)*prod(K)//(max(K) if len(K)>=3 else 1)
        if floor < r:
            shadow = min(shadow, floor)
        for a,b,R in rows:
            if a==c or b==d:
                continue
            h = gcd(r,R)
            if not 1<h<min(r,R):
                continue
            raw = sum(h%p != 0 for p in K) <= 1
            H, Q = kernel(h), kernel(r//h)
            norm = H is not None and Q is not None and len(Q)<=1
            F = norm and len(H)<=1
            for i, ok in enumerate((raw, norm, F, norm and not F)):
                if ok:
                    best[i] = min(best[i], h)
    assert best[1] == best[2] < shadow < n
    print(n, *[h if h<n else 0 for h in best], shadow, sep=",")
