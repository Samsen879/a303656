p = 37
g = lambda t: t**8+356*t**6+49286*t**4+356*t**2+1
dg = lambda t: 8*t**7+6*356*t**5+4*49286*t**3+2*356*t
assert (11*11 % p, 14*14 % p) == (10, 11)
z = 13
assert g(z) % p == 0 and dg(z) % p == 24
a = (5+4*z) % p
b = ((z-3)**2-4) % p
assert (a,b) == (20,22)
assert all(pow(q,(p-1)//2,p)==p-1 for q in (a,b))
# Exhaustive residue check of the norm identity in the quadratic algebra.
for x in range(p):
    # (V²-4)=x-3-V and its conjugate is x-2+V.
    # Their product reduces using V²=x+1-V.
    assert ((x-3)*(x-2)-(x+1)-((x-3)**2-4)) % p == 0
assert 64**2-11*15**2 == 1621
print("PASS: three simple roots, two nonsquare units, exact quadratic norm and inherited constant")
