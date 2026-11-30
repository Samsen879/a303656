R = 325711910198085528830610062016471656069548792375596036800256126308953374926215221730060151779947206951341890575036256
M = 1094676699539239024746596407024893750462971190055258714090303594983547356450906265233693200632403762672822004586418400
m = R + 6721*M
p = 31

def pell(n, modulus):
    def mul(a, b):
        x, y = a
        z, w = b
        return ((x*z+250*y*w) % modulus, (x*w+y*z) % modulus)
    a, g = (1, 0), (39480499, 2496966)
    while n:
        if n & 1:
            a = mul(a, g)
        g = mul(g, g)
        n //= 2
    return a

def genus(U, H):
    a = (H+U)*16 % p or (H-U)*16 % p
    return pow(a, 15, p)

def lift(root, n, depth):
    modulus = p
    assert (root*root-n) % modulus == 0
    for _ in range(1, depth):
        digit = ((n-root*root)//modulus)*pow(2*root, -1, p) % p
        root += modulus*digit
        modulus *= p
    assert (root*root-n) % modulus == 0
    return root

assert pell(2*R,p) == pell(2*M,p) == (1,0)
counts = {1: 0, 30: 0}
for U in range(p):
    for V in range(p):
        if (U*U+V*V-81) % p == 0:
            counts[genus(U,9)] += 1
assert counts == {1: 16, 30: 16}

for depth in range(1,7):
    q = p**depth
    Z = pell(2*m,q)[1]
    H = (9+50*Z*Z) % q
    D = (50*Z**4+18*Z*Z+1) % q
    good = (lift(9,H*H-31,depth), 0)
    bad = (3, lift(17,H*H-31-9,depth))
    for U,V in (good,bad):
        x = (U+V)*pow(10,-1,q) % q
        y = (U-V)*pow(10,-1,q) % q
        assert (x*x+y*y-D) % q == 0
    assert genus(good[0],H) == 1 and genus(bad[0],H) == 30

print(counts, good, bad)
# {1: 16, 30: 16} (646567908, 0) (3, 294245321)
