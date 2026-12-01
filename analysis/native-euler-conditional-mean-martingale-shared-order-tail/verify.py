from fractions import Fraction as F

L, n = 2940465204810, 1339546211
P = (379, 271, 1567, 163, 811, 431, 827, 2287)

def shift(x, m):
    return (pow(3, 10+L*x, m) + pow(5, 8, m)) % m

assert n-(3**10+5**8) == 1036**2 + 36579**2
assert all((n-shift(x,p)) % p for x in (0,1,43) for p in P)

# Return p times the conditional mean of the local factor.
def weight(z, p, e):
    z %= p**e
    if z == 0:
        return p if e % 2 == 0 else 1
    v = 0
    while z % p == 0:
        z //= p
        v += 1
    return p+1 if v % 2 == 0 else 0

for p, x, w, delta in ((947,1,0,613), (43,1,1,1204),
                       (43,43,2,51772)):
    e, m = w+1, p**(w+1)
    assert (shift(x,m)-shift(0,m)) % m == delta
    assert delta % p**w == 0 and delta % m != 0
    W = [weight(z,p,e) for z in range(m)]
    assert sum(W) == p*m
    observed = F(sum(W[z]*W[(z+delta)%m] for z in range(m)), p*p*m)
    assert observed == (1-F(1,p*p))*sum(F(1,p**j) for j in range(w+1))
# Independently, whole-prime leading means in each small physical depth
# are compatible under coarsening by one base-p digit.
for p in (7,11,19):
    for e in (1,2,3):
        for a in range(p**e):
            assert sum(weight(a+j*p**e,p,e+1) for j in range(p)) == p*weight(a,p,e)
print("literal kernel and normalized physical projection checked")
