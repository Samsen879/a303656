from math import gcd, isqrt, lcm

R = 325711910198085528830610062016471656069548792375596036800256126308953374926215221730060151779947206951341890575036256
M = 1094676699539239024746596407024893750462971190055258714090303594983547356450906265233693200632403762672822004586418400
beta = (39480499, 2496966)

def mul(a, b, D, q):
    x, y = a
    z, w = b
    return (x*z+D*y*w) % q, (x*w+y*z) % q

def pw(a, n, D, q):
    b = (1, 0)
    while n:
        if n & 1:
            b = mul(a, b, D, q)
        a = mul(a, a, D, q)
        n //= 2
    return b

def X(k, p):
    Z = pw(beta, 2*(R+M*k), 250, p)[1]
    return (50*Z*Z+9) % p

def prime(p):
    return p > 1 and all(p % d for d in range(2, isqrt(p)+1))

p, L = 1523, 761
assert prime(p) and prime(L) and p % 8 == 3
step = pw(beta, 2*M, 250, p)
assert step != (1, 0) and pw(step, L, 250, p) == (1, 0)
assert [k for k in range(L) if X(k,p) == 0] == [178,277]
assert lcm(24,11,p) == 402072 and gcd(439,402072) == 1
for q in (439,402511):
    assert prime(q) and (q-439) % 402072 == 0
    assert q % 24 == 7 and q % 11 == 10
    assert pow(11,(q-1)//2,q) == 1
    assert pow(-2*q,(p-1)//2,p) == p-1
print("infinite-family controls", 878, 805022)

def cf(D, cap):
    a0 = isqrt(D)
    m, v, a = 0, 1, a0
    H, h, K, k = 0, 1, 1, 0
    while True:
        H, h = h, a*h+H
        K, k = k, a*k+K
        if k > cap:
            return
        yield h, k
        m = v*a-m
        v = (D-m*m)//v
        a = (a0+m)//v

def gate(D, unit, seed, p):
    assert pw(beta,4*M,250,p) == (1, 0)
    x = X(0,p)
    start = z = tuple(w % p for w in seed)
    good, j = [], 0
    squares = {u*u % p for u in range(p)}
    while True:
        if (x*x-4*D*z[1]**2) % p in squares:
            good.append(j)
        z = mul(z,unit,D,p)
        j += 1
        if z == start:
            return x, j, good

assert gate(878,(9314703,314356),(563,19),7) == (2,2,[])
D, a, b = 4310, 447591232079, 6817779252
assert a*a-D*b*b == 1
assert isqrt(11*(2*a-2)//(4*D)) == 23899
cs = list(cf(D,23899))
assert len(cs) == 12
assert [(h,k) for h,k in cs if h*h-D*k*k == 11] == [(5449,83)]
g7 = gate(D,(a,b),(5449,83),7)
g17 = gate(D,(a,b),(5449,83),17)
assert g7 == (2,8,[1,5])
assert g17 == (9,16,[2,3,6,7,10,11,14,15])
assert not ({j % 4 for j in g7[2]} & {j % 4 for j in g17[2]})
print("4310 has no common exponent")

q = 4259**2
assert pw(beta,M,250,q) == (1,0)
Z = pw(beta,2*R,250,q)[1]
assert (2*(500*Z**4+180*Z*Z)+73) % q == 4259*4017
