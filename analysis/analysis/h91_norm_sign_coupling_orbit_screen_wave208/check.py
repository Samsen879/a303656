from collections import Counter
from math import gcd

E = 41727590255994152395974896627574877627334902128267611928100312006972419171644145624342111054124697470840560847081467102869533985119617563953294681093048555220373247636426289208091293312252469726466717984530135124420184919406786112
S = 13557249243835102654962881365632741397328975010041762070714200611984906169383349094956902657776044416463154170255389980017340162916018631246658692694005310771719697159385652706447427305437608487430478111241299753405663208700172108483460174400
p = 79

def mul(a, b):
    x, y = a
    u, v = b
    return (x*u+10*y*v) % p, (x*v+y*u) % p

def eta(k):
    a, b = (1, 0), (19, 6)
    while k:
        if k & 1:
            a = mul(a, b)
        b = mul(b, b)
        k //= 2
    return a

x, y = eta(10*E)
assert (x, y) == (9, 18) and eta(10*S) == (1, 0)
assert 22**2 % p == 10
squares = {i*i % p for i in range(p)}

def read(a, b):
    A, B, C = 17600*b*b+2*a*b, a*(2*b-a), 356*a*b
    L, K = (A+B)*x+C, (A-B)*y
    f, g = (L+22*K) % p, (L-22*K) % p
    T = 2*x
    n = f*g % p
    assert n == (A*B*T*T+C*(A+B)*T+(A-B)**2+C*C) % p
    return (A+B+C) % p, f, g, n

counts, survivors = Counter(), []
for j in range(p+1):
    h, f, g, n = read(j, 1) if j < p else read(1, 0)
    if h in squares:
        passes = f in squares and g in squares
        counts[n in squares, passes] += 1
        if passes:
            survivors.append(j)
assert counts == {(True, True): 10, (True, False): 8, (False, False): 23}
assert survivors == [0, 5, 7, 16, 37, 42, 59, 63, 65, 76]
print(dict(counts), survivors)

for a, b, H, expected in (
    (56, 325, 43192, (46, 78, 36, 43)),
    (56, 61, 8168, (13, 39, 43, 18)),
    (172, 181, 24244, (2, 45, 22, 42)),
):
    assert gcd(a, b) == 1 and 0 < a < 2*b
    assert H*H == 17600*b*b+360*a*b-a*a
    h, f, g, n = read(a, b)
    assert (h, f, g, n) == expected
    roots = [(u, v) for u in range(p) for v in range(p)
             if (u+22*v)**2 % p == f and (u-22*v)**2 % p == g]
    assert len(roots) == (4 if a == 172 else 0)
    assert all((u+22*v) % p and (u-22*v) % p for u, v in roots)
    print(a, b, H, roots)