L, p = 2940465204810, 23
s0 = 3**10 + 5**8
step = 22 * 9 * (43 * 59 * 127)**2
visible = (379, 271, 1567, 163, 811, 431, 827, 2287)
assert all(pow(3, L*step, q) == 1 for q in visible)
assert all(pow(3, L*step, q**3) == 1 for q in (43,59,127))

def shift(k, m):
    return (pow(3, 10 + L*step*k, m) + 5**8) % m

target = s0 + p
assert (target-shift(0,p*p)) % (p*p) == p
assert [k for k in range(p) if (target-shift(k,p*p)) % (p*p) == 0] == [9]
assert [j for j in range(p)
        if (target-shift(9+p*j,p**3)) % (p**3) == 0] == [16]

n = 1339546211
assert n-s0 == 1036**2 + 36579**2
print("literal private-23 matched digit and exact valuation-two choices verified")
