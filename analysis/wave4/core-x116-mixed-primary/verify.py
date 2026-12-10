from math import isqrt, lcm, prod

factors = {
    7: (29, 449, 19531),
    35: (211, 631, 4201, 15216601, 85280581, 4698932281),
}
base = 25
phi7 = sum(base**k for k in range(7))
phi35 = sum(base**(5*k) for k in range(7)) // phi7
for m, phi in ((7, phi7), (35, phi35)):
    assert prod(factors[m]) == phi
    for q in factors[m]:
        assert all(q % p for p in range(2, isqrt(q) + 1))
        assert pow(base, m, q) == 1
        assert all(pow(base, m // p, q) != 1 for p in (5, 7) if m % p == 0)
assert tuple(q for group in factors.values() for q in group if q % 4 == 3) == (19531, 211, 631)

# Independently enumerate the full simultaneous lift period, without CRT.
# The witness at 3 is locked on some fibers because 3 divides ord_7(25).
# The witness at 7 is flexible. Odd targets include zero residuals modulo
# either test modulus, which are treated as inconclusive by the brute check.
moduli = (27, 343)
orders = (1, 3)
D = lcm(*orders)
period = lcm(9, 147)
values = [[(5 * pow(base, j, mod)) % mod for mod in moduli]
          for j in range(period)]
for target in range(1, 3 * 7**3, 2):
    for a in range(D):
        rigid = (target - values[a][0]) % 9 in (3, 6)
        brute = False
        for j in range(a, period, D):
            residues = [(target - value) % mod for value, mod in zip(values[j], moduli)]
            if all(r % q or (r % (q*q) == 0 and r != 0)
                   for r, q in zip(residues, (3, 7))):
                brute = True
                break
        assert brute == (not rigid)
print("PASS")
