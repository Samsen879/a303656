from itertools import combinations, product

p = 1009
A = (0,1,681,545,869,391,607,689,126,884,900,981,991,686,169,759,557,911)
D, rates = (0,1,3,4), (303,606)
I = [0] + [pow(x,-1,p) for x in range(1,p)]
sq = {x*x % p:x for x in range(1,p)}
assert all(a in sq for a in rates) and 439**2 % p == 2
row = [sum((y+d)%p not in sq for d in D)
       if all((y+d)%p for d in D) else 1000 for y in range(p)]
phi = (1 << p)-1

def reduced_K(t):
    if t in sq:
        x = sq[t]
        return (1 << (2*x % p)) ^ (1 << (-2*x % p))
    ans = 0
    for x in range(1,p):
        y = t*I[x] % p
        if x < y:
            ans ^= 1 << ((x+y) % p)
    return ans

def mul(a,b):
    ans = 0
    while b:
        bit = b & -b
        j = bit.bit_length()-1
        ans ^= ((a << j) | (a >> (p-j))) & phi
        b ^= bit
    return ans

def gcd2(a,b):
    while b:
        while a.bit_length() >= b.bit_length():
            a ^= b << (a.bit_length()-b.bit_length())
        a,b = b,a
    return a

out = []
for scale in (1,11):
    shifts = tuple(scale*a % p for a in A)
    bad = {0} | {(f-d)*I[(a-b)%p]%p for a,b in combinations(shifts,2)
                 for d,f in product(D,repeat=2)}
    good = sorted(set(sq)-bad)
    h, minima = 1000, []
    for b in good:
        offsets = [a*b % p for a in shifts]
        for y in range(p):
            t = sum(row[(y+a)%p] for a in offsets)
            if t < h:
                h, minima = t, []
            if t == h:
                minima.append((b,y))
    q = 0
    for b,y in minima:
        u = sq[b]
        term = (1 << u) ^ (1 << (-u%p))
        for a,d,alpha in product(shifts,D,rates):
            term = mul(term,reduced_K(alpha*(y+a*b+d)%p))
        q ^= term
    assert gcd2(q,phi) == 1
    out.append((len(bad),len(good),minima,q.bit_count(),2*h))

assert out == [
    (717,132,[(70,866),(939,139)],480,40),
    (717,160,[(398,144),(611,861)],448,36),
]
print(*out, sep="\n")
