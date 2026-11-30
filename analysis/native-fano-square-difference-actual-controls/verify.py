from itertools import combinations
from math import isqrt, prod

q = (3, 5, 7, 11, 13, 17, 19)
ps = (73, 1181, 29, 5501, 53, 956353, 5301533)
cs = (20748, 45220, 13260, 184756, 15708, 20020, 12540)
assert cs == tuple(
    4 * prod(q[i-1] for i in range(1, 8) if (i & j).bit_count() % 2)
    for j in range(1, 8)
)
M = prod(p*p for p in ps)

def prime(p):
    return p > 1 and all(p % d for d in range(2, isqrt(p)+1))

for i, p in enumerate(ps, 1):
    assert prime(p) and p % 4 == 1
    for j, c in enumerate(cs, 1):
        r = (1 - pow(3, c, p*p)) % (p*p)
        assert r and (r % p == 0) == bool((i & j).bit_count() % 2)

labels = [25 + 3**c for c in cs]
H = labels[3]
x = 1302372216223483287184420452005880777734497320335
y = 6203201577401429554772436340171567850249761071521
A = x*x + y*y
n0 = H + A
assert H < n0 <= 2*H and n0 % M == 26
p = 5279
assert prime(p) and p % 4 == 3
assert (n0 - labels[6]) % (p*p) == 3880*p

bH = 3**(cs[3]//4)
packets = (
    (4, 8732953510580026147810689787569370037240378698023,
     (1,)*7, 1),
    (2, 2481263850083964713169949323002669765508264621948,
     (1,1,1,1,-1,1,1), (3*bH+3)//4),
)
for j, residue, signs, lo in packets:
    b = 3**(cs[j-1]//4)
    k = lo + (residue-lo) % M
    U = b*b + 2*k*k
    n = 25 + U*U
    assert all(U % (p*p) == s % (p*p) for p, s in zip(ps, signs))
    assert n % M == 26 and H < n <= 2*H
    assert n-labels[j-1] == (2*k*b)**2 + (2*k*k)**2
    for c, h in zip(cs, labels):
        a = 3**(c//2)
        assert n-h == (U-a)*(U+a) > 0

def fourth_masks(m):
    squares = {a*a % m for a in range(m)}
    norms = {(a+b) % m for a in squares for b in squares}
    fourths = {a*a % m for a in squares}
    return [{a for a in fourths if (a-pow(3,c,m)) % m in norms}
            for c in cs]

assert set.intersection(*fourth_masks(64)) == {17, 49}
masks = fourth_masks(128)
assert not set.intersection(*(masks[j-1] for j in (1,2,4,5)))
assert all(set.intersection(*triple) for triple in combinations(masks, 3))
print("PASS: original odd valuation, two ordinary targets, mod-128 obstruction")
