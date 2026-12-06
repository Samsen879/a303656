from math import gcd

cs = (4,6,8,10)
A, n = 62651, 266555
b = [(A-3**c-5**5)//9 for c in cs]
j = (n-A)//216
assert 2**18 < n <= 2**19 and n == 216*j+A and n%216 == 11
assert b == [6605,6533,5885,53]
for B,(a,z) in zip(b,[(19,170),(17,170),(85,146),(103,110)]):
    assert 24*j+B == a*a+z*z

W, m, l = 21, 5, 11*19
v0, q = j%W, 24*W*l
assert all(gcd(24*v0+B,W) == 1 for B in b)
hits = []
for u in range(v0,W*l,W):
    if all(any((24*u+B)%p == 0 for B in b) for p in (11,19)):
        hits.append((24*u+b[0])*pow(m,-1,q)%q)
assert len(hits) == 16
assert sum(gcd(a,q) == 1 for a in hits) == 9
assert (24*v0+b[0])*pow(m,-1,24*W)%(24*W) == 409
print(j, b, len(hits), sum(gcd(a,q)==1 for a in hits))
