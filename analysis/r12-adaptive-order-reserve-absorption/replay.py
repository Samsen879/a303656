from math import gcd, isqrt, prod

p = 625552508473588471
factors = (2, 3, 5, 31, 67, 391337, 25654001)

def prime(q):
    return q > 1 and all(q % i for i in range(2, isqrt(q)+1))

# Full Lucas certificate for p.
assert all(prime(q) for q in factors)
assert prod(factors) == p-1
assert pow(3, p-1, p) == 1
assert all(gcd(pow(3, (p-1)//q, p)-1, p) == 1 for q in factors)

for g,q,o in ((5,31,3), (5,p,31), (29,67,3)):
    assert q % 4 == 3 and g % q != 1
    assert pow(g,o,q) == 1 and pow(g,o,q*q) != 1
assert (5**31-1)//4 == 1861*p
assert (29**3-1)//28 == 13*67
assert all((g*g-1) % 3 == 0 and (g*g-1) % 9 for g in (5,29))

def allowed(n, q, e):
    n %= q**e
    if not n:
        return True
    v = 0
    while n % q == 0:
        n //= q
        v += 1
    return (e-v == 1 or n % 4 == 1) if q == 2 else v % 2 == 0

def h(g,d,j,m):
    assert 0 <= j <= d
    return (3 + pow(g,d-j,m)) % m

def anchor(g,d,qs):
    return [(q,e,(h(g,d,0,q**e)+(2 if q == 2 else 0)) % q**e)
            for q,e in qs]

def hits(g,d,j,rows):
    return [q for q,e,a in rows if not allowed(a-h(g,d,j,q**e),q,e)]

L = 6*31*p
qs = [(2,3),(3,2),(31,2),(p,2)]
for d in (L-1,L):
    rows = anchor(5,d,qs)
    js = [0,1,2,6,186] + ([L] if d == L else [])
    assert [hits(5,d,j,rows)[:1] for j in js] == (
        [[],[2],[3],[31],[p]] + ([[]] if d == L else []))

d = 745
rows = anchor(5,d,qs[:-1]) + [(11,2,(h(5,d,186,121)+11) % 121)]
js = [186*i for i in range(5)]
assert [hits(5,d,j,rows) for j in js] == [[],[11],[],[],[]]

d = 402
rows = anchor(29,d,[(2,3),(3,2),(67,2)])
assert [hits(29,d,j,rows)[:1] for j in (0,1,2,6,d)] == (
    [[],[2],[3],[67],[]])
print(L, js[2:], d)

