from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import product
from math import gcd, isqrt, prod

def ceildiv(a, b):
    return -(-a // b)

limit = 2**20
spf = list(range(limit + 1))
for p in range(2, isqrt(limit) + 1):
    if spf[p] == p:
        for n in range(p*p, limit + 1, p):
            if spf[n] == n:
                spf[n] = p

def factors(n):
    while n > 1:
        p = spf[n]
        yield p
        while n % p == 0:
            n //= p

def order(base, p):
    n = (p - 1) // 2
    assert pow(base, n, p) == 1
    for r in factors(n):
        while n % r == 0 and pow(base, n // r, p) == 1:
            n //= r
    return n

def valuation(n, r):
    k = 0
    while n % r == 0:
        n //= r
        k += 1
    return k

items = []
for q in range(35803, limit, 4):
    if spf[q] == q:
        a, b = order(9, q), order(5**18, q)
        items.append((q, a // gcd(a, 3), b))
assert len(items) == 39158

scale = 10**24
def certificate(use_a, use_b):
    groups = defaultdict(lambda: defaultdict(lambda: F(1)))
    for q, a, b in items:
        a = a if use_a else 1
        b = b if use_b else 1
        r = max((*factors(a), *factors(b)), default=1)
        if r > 1:
            pair = valuation(a, r), valuation(b, r)
            groups[r][pair] *= F(q - 2, q - 1)
    lo = hi = scale
    depth = 0
    for r, classes in sorted(groups.items()):
        state = {(0, 0): F(1)}
        for (x, y), skip in sorted(classes.items()):
            out = defaultdict(F)
            for (a, b), mass in state.items():
                aa, bb = max(a, x), max(b, y)
                out[a, b] += skip * mass
                out[aa, bb] += (1 - skip) * mass / r**max(aa-a, bb-b)
            state = out
            depth = max(depth, len(state))
        z = sum(state.values())
        lo = lo * z.numerator // z.denominator
        hi = ceildiv(hi * z.numerator, z.denominator)
    return lo, hi, len(groups), depth


base3,base5,joint=certificate(True,False),certificate(False,True),certificate(True,True)
assert min(base3[0],base5[0])==870205874354034668973140
assert joint[1]==870192174495654709341355
print("directed periodic enclosures:",base3,base5,joint)
sums = [0, 0, 0, 0]
count = 0
for q in range(35803, limit, 4):
    if spf[q] != q:
        continue
    count += 1
    a, b = order(9, q), order(5**18, q)
    a //= gcd(a, 3)
    sums[0] += ceildiv(scale, q - 1)
    sums[1] += ceildiv(scale*a, q - 1)
    sums[2] += ceildiv(scale*b, q - 1)
    sums[3] += ceildiv(scale, (q - 1)*max(a, b))
assert count == 39158
assert sums == [139588056315057896625922, 11702305461872069862874808965,
                11209159387530684327233772396, 6541691571166439852]

T, A, B, C = (F(n, scale) for n in sums)
m3 = (594*2**62 // 1000 - 2) // 6
m5 = (396*2**62 // 1000 - 1) // 18
def exp3(a):
    return 1 + a + a*a/2 + a**3/6

low = exp3(A)/(4*m3) + exp3(B)/(4*m5)
high = T**3 * (C + T/min(m3, m5)) / 24
def ticks(x):
    return ceildiv(scale*x.numerator, x.denominator)

assert [ticks(x) for x in (low, high, low+high)] == [
    724842718811067549, 741350529927283, 725584069340994832]
bound = 870192174495654709341355 + ticks(low+high) + 3
assert bound == 870192900079724050336190
assert 870205874354034668973140 - bound == 12974274310618636950


print('exact finite charges:',ticks(low),ticks(high),ticks(low+high),bound)
X = F(2**81 + 1, 2)
def length(base):
    k = 0
    while (4*base**k)**100 <= X**99:
        k += 1
    return k

assert (length(3), length(5)) == (49, 34)
U = [u for u in range((length(3)+1)//2) if u % 3 == 0]
V = range((length(5)+13)//18)
def collision(m, us):
    hist = Counter((pow(9,u,m) + pow(5,4+18*v,m)) % m
                   for u,v in product(us,V))
    return F(sum(n*n for n in hist.values()), (len(us)*len(V))**2)

moduli = (27, 31, 43, 121)
assert collision(prod(moduli), U) == F(1,18)
assert prod(collision(m, U) for m in moduli) == F(93925,57395628)
assert collision(prod(moduli), [u for u in U if u >= 2]) == F(1,16)

print('finite transient and shared-order negative controls passed')

for sig in (626,626+1512):
    r=(71-sig)%1512
    assert (2*X-sig-r)//1512-(X-sig-r)//1512==799554113501738872160
assert (2*X)//1-X//1==2**80+1
