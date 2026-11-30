from math import gcd, isqrt
from runpy import run_path

v = run_path("base_plane_verify.py")
R, M, pell = (v[x] for x in ("R", "M", "pell"))

def W(z):
    return 100*z**4 + 36*z*z + 5

def Z(k, q):
    return pell(2*(R+M*k), q)[1]

for p, k, T, Dz, D, expected in [
    (823, 42, 103, 289, 393, [790, 117, 11, 272]),
    (5483, 2, 2741, 4370, 1527, [1657, 2006, 3863, 1915]),
]:
    assert p % 4 == 3 and all(p % d for d in range(2, isqrt(p)+1))
    u, z = pell(2*(R+M*k), p*p)
    g, w = pell(2*M*T, p*p)
    assert (g % p, w % p) == (1, 0)
    assert ((g-1)*z + u*w)//p % p == Dz
    assert (400*z**3+72*z)*Dz % p == D
    j = 0
    digits = []
    for r in range(1, 5):
        q = p**(r+1)
        value = W(Z(k+T*j, q)) % q
        assert value % p**r == 0
        digit = -(value//p**r)*pow(D, -1, p) % p
        digits.append(digit)
        j += digit*p**(r-1)
        assert W(Z(k+T*j, q)) % q == 0
    assert digits == expected

m, n = 103*823**2, 2741*5483**2
assert gcd(m, n) == 1
a, b = 81412, 4541839
k = a + m*((b-a)*pow(m, -1, n) % n)
assert k == 4106150004439784423
assert m*n == 5748869132177293163
for p, unit in [(823, 107), (5483, 1835)]:
    assert W(Z(k, p**3)) % p**3 == p*p*unit
print('all 8 digits and joint valuation two freeze passed')
