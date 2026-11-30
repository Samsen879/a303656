from math import isqrt, lcm

p, Y, Z = 27091, 8000, 24000
assert p % 4 == 3 and Z <= p and Z**10 > Y**11
assert all(p % d for d in range(2, isqrt(p)+1))
a, b = (next(k for k in range(1,p) if pow(x,k,p) == 1)
        for x in (3,5))
assert pow(5,15,p) == pow(3,4,p)
assert lcm(a,b)**600 < Z**397
print(p, a, b, lcm(a,b))

