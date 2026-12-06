from math import gcd
from hashlib import sha256

R = 325711910198085528830610062016471656069548792375596036800256126308953374926215221730060151779947206951341890575036256
M = 1094676699539239024746596407024893750462971190055258714090303594983547356450906265233693200632403762672822004586418400
p,h = 79,330
q = p**h
N = 2*q-1

def power(e,n):
    def mul(a,b):
        x,y = a
        u,v = b
        return ((x*u+250*y*v)%n,(x*v+y*u)%n)
    a,b = (1,0),(39480499,2496966)
    while e:
        if e&1:
            a = mul(a,b)
        e //= 2
        b = mul(b,b)
    return a

def jac(a,n):
    sign = 1
    a %= n
    while a:
        while a%2 == 0:
            a //= 2
            if n%8 in (3,5):
                sign = -sign
        if a%4 == n%4 == 3:
            sign = -sign
        a,n = n%a,a
    return sign if n == 1 else 0

def data(k,n):
    y,_ = power(2*(R+M*k),n)
    return (4*y*y+299)*pow(3,-1,n)%n

F = gcd(N,power(M,N)[1])
assert F == 6449 and data(0,F) == 2324
assert jac(data(0,F),F) == jac(3,F) == -1 and N%12 == 1

# Construct one exact-depth index with the 79-adic logarithm ratio.
e = 2*h+1
L = p**e

def sqrt(n,u):
    for _ in range(10):
        u = (u+n*pow(u,-1,L))*pow(2,-1,L)%L
    assert (u*u-n)%L == 0
    return u

def log(u):
    assert u%p == 1
    z = (u-1)//p
    S,v = 0,1
    for j in range(1,2*e):
        v = v*z%L
        t,d = j,0
        while t%p == 0:
            t //= p
            d += 1
        if j-d < e:
            S = (S+(-1 if j%2 == 0 else 1)
                 *p**(j-d)*v*pow(t,-1,L))%L
    return S

lam = pow(39480499+2496966*sqrt(250,31),4,L)
eta = (-149+10*sqrt(222,8))*pow(pow(lam,R,L),-1,L)%L
g = pow(lam,M,L)
K = (log(eta)//p)*pow(log(g)//p,-1,L//p)%(L//p)
assert pow(g,K,L) == eta
k0 = (K+p**(2*h-1)*(54*pow(13,-1,p)%p))%q**2
assert sha256(str(k0).encode()).hexdigest() == (
    '8c3f9d70e90d1402adb998c675c0b5f4499e7703a108357a99433d937e891768')
Z = power(2*(R+M*k0),L)[1]
assert (1+30*(Z*pow(3,-1,L))**2)%L == 54*q*q
assert power(2*M*q*q,L) == (1,0)

for j,expected in ((0,1),(1,-1)):
    B = data(k0+j*q*q,N)
    assert gcd(B,N) == 1 and jac(B,N) == expected
    assert jac(B,F) == -1 and jac(B,N//F) == -expected
    print(j,jac(B,F),jac(B,N//F),jac(B,N))

assert 10**14*1000*250*30 < 10**21
assert M > 10**116
assert p**1256*10**46*(3*1229)**8 < 10**2458

n,E = 4259**2,1209556
assert R%E == 40 and M%E == 0 and power(E,n) == (1,0)
Z = power(80,n)[1]
assert (2*(500*Z**4+180*Z**2)+73)%n == 4259*4017
print("PASS: stationary block, opposite aggregate signs, height, e=73")
