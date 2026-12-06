from math import gcd, isqrt, prod

R = 325711910198085528830610062016471656069548792375596036800256126308953374926215221730060151779947206951341890575036256
M = 1094676699539239024746596407024893750462971190055258714090303594983547356450906265233693200632403762672822004586418400
K = 113851744398377576010476825857319432944468631939054
L = 143964244528924195784313917801698350291541881170617
P = (7342297, 4909, 140015737)
D = 2*(73*1319)**2*prod(P)
I = (1, 0)

def pell(n, q):
    def mul(a, b):
        x, y = a
        u, v = b
        return (x*u+250*y*v) % q, (x*v+y*u) % q
    a, g = I, (39480499, 2496966)
    while n:
        if n & 1:
            a = mul(a, g)
        g = mul(g, g)
        n //= 2
    return a

def YZ(b, q):
    return pell(2*(R+M*(K+L*b)), q)

def N(b, q):
    z = YZ(b, q)[1]
    return (500*z**4+180*z*z+2) % q

def a(b, q):
    y = YZ(b, 5*q)[0]
    x = (y*y+44) % (5*q)
    assert x % 5 == 0
    return x//5

def ls(a, p):
    v = pow(a % p, (p-1)//2, p)
    assert v in (1, p-1)
    return 1 if v == 1 else -1

def prime(p):
    return p > 1 and all(p % d for d in range(2, isqrt(p)+1))

assert 39480499**2-250*2496966**2 == 1
assert all(prime(p) for p in P+(5,71,4259,69911))
mods = (8,5,71)+P
assert all(pell(2*M*L,5*q) == I for q in mods)
assert all(N(0,q) == 2 for q in (5,8,71)) and D % 8 == 2
assert [a(0,q) for q in mods] == [1,4,9,7044554,1562,63073538]

for p,e,v in [(73,2,31),(1319,2,761),(7342297,1,6918267),
              (4909,1,4381),(140015737,1,1828440)]:
    q = p**(e+1)
    assert N(0,q) == v*p**e and pell(2*M*L,q) == I
    assert gcd(a(0,p),p) == 1

signs = [ls(a(0,p),p) for p in (71,5)+P]
assert signs == [1,1,1,-1,1] and a(0,8) == 1

q = 4259
assert pell(M,q*q) == I
assert (2*(N(0,q*q)-2)+73) % (q*q) == 4017*q
assert N(0,q)*pow(D,-1,q) % q == 2493 and ls(2493,q) == -1

def profile(p,b):
    assert N(b,p) == 0
    return ls(-1,p), ls(-a(b,p),p), ls(p,4259)

assert N(0,69911) != 0
for b,v in [(1714,60089),(4035,31383)]:
    assert N(b,69911**2) == 69911*v
    assert profile(69911,b) == (-1,-1,1)
assert profile(4909,0) == (1,-1,1)
assert profile(7342297,0) == (1,1,-1)
print(signs, "W: (+,-,-); after odd 69911: (-,+,-)")
