from itertools import product
from math import gcd, lcm

def val(r, p):
    assert r
    v = 0
    while r % p == 0:
        v += 1
        r //= p
    return v

def good(r, p, e):
    r %= p**e
    if not r:
        return True
    v = val(r, p)
    if p == 2:
        return e-v == 1 or (r >> v) % 4 == 1
    return v % 2 == 0

def stable(r, p, e, s):
    k = min(e, s+2)
    r %= p**k
    if not good(r, p, k):
        return False
    return k == e or (r != 0 and (p != 2 or val(r, 2)+2 <= k))

def minimum_digits(p, s):
    if p == 2:
        return 1
    return (p-1) * (p if s % 2 == 0 else 1)

def order(b, q):
    assert gcd(b, q) == 1
    x, k = b % q, 1
    while x != 1:
        x = x*b % q
        k += 1
    return k

def profile(T):
    B = lcm(*(order(25, p) for p in T))
    read = (2, *T)
    s = {p: val(25**B-1, p) for p in read}
    P = lcm(*(order(9, p**s[p]) for p in read if p != 3))
    D, J = B, 1
    for p in read:
        D *= p**2
        J *= minimum_digits(p, s[p])
    return B, P, D, J, s

checked = 0
for p,s in ((2,3),(2,4),(3,1),(3,2),(7,1),(11,2)):
    for e in range(1,s+4):
        for a in range(p**min(e,s)):
            if good(a,p,min(e,s)):
                assert sum(stable(a+p**s*j,p,e,s) for j in range(p*p)) \
                    >= minimum_digits(p,s)
                checked += 1
assert checked == 597

m = 1009
H = 9**m + 25**m
B,P,D,J,s = profile((3,))
assert (B,P,D,J,s) == (1,1,36,2,{2:3,3:1})
U, V = range(m,m+m//4), range(m//2)
claimed = len(U)//P * (len(V)//D) * J
full, decided, seven = set(), set(), []
assert pow(9,21,49) == pow(25,21,49) == 1
for u,v in product(U,V):
    h = 9**u + 25**v
    if good(H-h,2,71) and good(H-h,3,53):
        full.add(h)
    if stable(H-h,2,71,s[2]) and stable(H-h,3,53,s[3]):
        decided.add(h)
    if u%84 or v%252 != 85:
        continue
    assert 0 < h < H and h%49 == 26 and H%7 == 6
    assert (H-h)%32 == 8 and (H-h)%27 == 9
    assert all(gcd(h,p)==1 for p in (3,7,11,19))
    assert good(33-H,7,2) and not good(33-h,7,2)
    assert all(good(-h,7,e) for e in (1,2,3,50))
    seven.append((u,v))
assert decided <= full
assert len(decided) == claimed == 7056 and len(full) == 15854
assert len(seven) == 6
print(claimed, len(full), seven)

def powers(p, H):
    seq = [1]
    while seq[-1]*p < H:
        seq.append(seq[-1]*p)
    return seq

H, N = 34, 1730
S = {a+b for a,b in product(powers(3,H),powers(5,H)) if a+b < H}
assert 9+25 == H and H+20**2+36**2 == N
rejected = []
for p,e,a in ((2,5,2),(3,4,29)):
    assert N % p**e == a and good(a-H,p,e)
    rejected.append({h for h in S if not good(a-h,p,e)})
assert rejected == [{4,6,10,28}, {2,8,14,26,32}]
assert set.union(*rejected) == S
print(H, 32*81, N, [sorted(r) for r in rejected])
