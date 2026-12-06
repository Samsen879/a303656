from math import gcd, isqrt

R = 325711910198085528830610062016471656069548792375596036800256126308953374926215221730060151779947206951341890575036256
M = 1094676699539239024746596407024893750462971190055258714090303594983547356450906265233693200632403762672822004586418400
K = 113851744398377576010476825857319432944468631939054
m = R + M*K
E = 20*m
D = 2*(73*1319)**2*5046634250198207101
I = (1,0)

def power(n, q):
    def mul(a,b):
        x,y = a
        u,v = b
        return (x*u+10*y*v)%q, (x*v+y*u)%q
    a,g = I,(19,6)
    while n:
        if n & 1:
            a = mul(a,g)
        g = mul(g,g)
        n //= 2
    return a

assert power(5,10**9) == (39480499,12484830)

def N(q):
    _,w = power(10*m,5*q)
    assert w % 5 == 0
    z = w//5
    return (500*z**4+180*z*z+2) % q

U = [2,38]
for _ in range(2,65):
    U.append(38*U[-1]-U[-2])

prev,cur = (2,0),(0,1)
for j in range(1,65):
    z,w = cur
    for a,h in enumerate(U):
        q = abs((h-z)**2+356*(h-z)*w+3284*w*w)
        n = N(D*q)
        assert q and n % D == 0 and gcd(n//D,q) == 1
        if (a,j) == (40,13):
            assert q % 4909 == 0 and N(4909) == 0
    x,y = prev
    prev,cur = cur,(-3284*w-x,z-356*w-y)

def prime(p):
    return p > 1 and all(p % i for i in range(2,isqrt(p)+1))

for p,d,fs,r,v in [
    (4909,4910,(2,5,491),1130,0),
    (7342297,7342298,(2,3671149),892542,0),
    (69911,34955,(5,6991),3320,407),
]:
    assert prime(p) and all(prime(f) for f in fs)
    assert power(d,p) == I
    assert all(power(d//f,p) != I for f in fs)
    x = d
    for f in fs:
        while x % f == 0:
            x //= f
    assert x == 1 and E % d == r and N(p) == v
    nearest = min((min(j*r % d,-j*r % d),j) for j in range(1,65))
    print(p,d,r,nearest,v)

q = 4259**2
assert power(10*M,5*q) == I
assert (2*N(q)+69) % q == 4017*4259
print("4160 eliminants coprime to W0; e=73 verified")
