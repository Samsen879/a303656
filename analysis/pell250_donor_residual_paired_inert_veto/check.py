from math import gcd, isqrt

R = 325711910198085528830610062016471656069548792375596036800256126308953374926215221730060151779947206951341890575036256
M = 1094676699539239024746596407024893750462971190055258714090303594983547356450906265233693200632403762672822004586418400
K = 113851744398377576010476825857319432944468631939054
L = 143964244528924195784313917801698350291541881170617
D = 2*(73*1319)**2*5046634250198207101
p, d = 69911, 6991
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

def N(k, q):
    z = pell(2*(R+M*k), q)[1]
    return (500*z**4+180*z*z+2) % q

def prime(a):
    return a > 1 and all(a % i for i in range(2, isqrt(a)+1))

assert 39480499**2-250*2496966**2 == 1
assert prime(p) and prime(d) and p % 4 == 3
assert gcd(D,p) == gcd(M*L,d*p) == 1
assert pell(2*d,p) == I and pell(2,p) != I
assert (R+M*K) % d == 166 and M*L % d == 5494
assert pell(10,p) == (45897,69879)
assert (46312**2-1775) % p == 0
assert pow((-46312-44) % p,(p-1)//2,p) == p-1
assert (45897**2+44) % p == 46312 and 69879**2 % p == 1024
for q in (5,8,71):
    assert N(0,q) == 2 and pell(2*M,q) == I
assert D % 8 == 2

for a,e,v in [(73,2,31),(1319,2,761),(7342297,1,6918267),
              (4909,1,4381),(140015737,1,1828440)]:
    q = a**(e+1)
    assert N(K,q) == v*a**e and pell(2*M*L,q) == I

assert pell(2*M*L*d,p*p) == (1,305441159)
assert pell(2*M*L*d*p,p*p) == I
for b,m,u,slope,j,v2 in [(1714,5,60089,36908,36903,52220),
                          (4035,-5,31383,33003,29359,43910)]:
    k = K+L*b
    assert (R+M*k-m) % d == 0
    assert N(k,p*p) == p*u
    assert N(k+L*d,p*p) == p*((u+slope) % p)
    assert (u+j*slope) % p == 0
    assert N(k+L*d*j,p**3) == v2*p*p
    print(b,u,slope,j,v2)

assert N(K,p*p) == 4819455014 and N(K,p) != 0
q = 4259**2
assert pell(M,q) == I
assert (2*(N(K,q)-2)+73) % q == 4017*4259
print("odd-valuation density", 2*p, d*(p+1))
