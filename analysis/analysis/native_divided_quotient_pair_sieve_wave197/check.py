from math import gcd

s = 3**1176 + 5**8
t = 3**2352 + 5**3536
assert s % 343 == t % 343 == 292
assert (t-s) % 196 == 0
J = (t-s)//196
a, b = 6511, 1512
assert J % 1512 == 0 and gcd(a, J) == gcd(a, b) == 1
assert a % 17 == 0 and J % 17 == 8
assert a % 216 == pow(7, -1, 216) and a % 7 == 1

for r, y_r, v in ((71, 54, 3642786), (179, 0, 6103944)):
    assert (7*v-y_r) % 216 == 0 and v % 7 == 0
    assert (J-b*v) % a == 0
    u = (J-b*v)//a
    m = (u+a)**2 + (v+b)**2
    m2 = (u-a)**2 + (v-b)**2
    n = s+49*m
    assert n == t+49*m2 and m-m2 == 4*J
    assert n % 216 == r and n % 343 == 341
    assert m % 7 == m2 % 7 == 1

p, i = 17, 4
assert i*i % p == p-1
for a, J, expected in ((1, 8, (289, 32)),
                       (1, 0, (289, 49)),
                       (0, 8, (272, 32))):
    total = bad = 0
    for b in range(p):
        for v in range(p):
            for u in range(p):
                if (a*u+b*v-J) % p:
                    continue
                total += 1
                bad += ((u+a-i*(v+b)) % p == 0
                        or (u-a-i*(v-b)) % p == 0)
    assert (total, bad) == expected
print("both shared-phase norm pairs and all three split-sieve branches passed")