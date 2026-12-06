from math import gcd, lcm

def order(a, q):
    x = a % q
    k = 1
    while x != 1:
        x = x*a % q
        k += 1
    return k

assert order(3, 343) == order(5, 343) == 294
assert lcm(8, 294) == 1176 and lcm(216, 294) == 10584
assert 3536 % 216 == 80 and (3536-8) % 294 == 0
assert (1 + pow(5, 8, 343)) % 343 == 292
for r in (71, 179):
    for d in (8, 3536):
        s = 3**1176 + 5**d
        assert s % 343 == 292
        even = 341 + 343*((r-341)*pow(343, -1, 216) % 216)
        odd = 299 + 343*((r-299)*pow(343, -1, 216) % 216)
        assert even % 216 == odd % 216 == r
        assert (even-s) % 343 == 49 and (odd-s) % 343 == 7
        assert gcd((even-s)//49, 1512) == 1
        assert ((even-s)//49) % 4 == 1

def b2(n):
    assert n > 0 and n % 2
    p = 3
    while p*p <= n:
        e = 0
        while n % p == 0:
            n //= p
            e += 1
        if p % 4 == 3 and e % 2:
            return False
        p += 2
    return n % 4 != 3

def v7(n):
    e = 0
    while n % 7 == 0:
        n //= 7
        e += 1
    return e

labels = [3**c + 5**8 for c in (8, 16, 24)]
for r, n in ((71, 350001761255), (179, 350002391003)):
    assert 350000000000 < n <= 350003000000 and n % 216 == r
    assert (n-labels[0]) % 343 == 49
    assert [v7(n-s) for s in labels] == [2, 0, 0]
    assert all(b2(n-s) for s in labels)
    shift = 216*((7-49)*pow(216, -1, 343) % 343)
    assert (n+shift) % 216 == r
    assert v7(n+shift-labels[0]) == 1
    assert not b2(n+shift-labels[0])

print("shared CRT cells and both actual three-hit controls passed")