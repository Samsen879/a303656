from math import gcd, isqrt

R = 325711910198085528830610062016471656069548792375596036800256126308953374926215221730060151779947206951341890575036256
M = 1094676699539239024746596407024893750462971190055258714090303594983547356450906265233693200632403762672822004586418400

def pell(n, p):
    def mul(a, b):
        x,y = a
        z,w = b
        return (x*z+250*y*w) % p, (x*w+y*z) % p
    a,b = (1,0), (39480499,2496966)
    while n:
        if n & 1:
            a = mul(a,b)
        b = mul(b,b)
        n //= 2
    return a

def norm(z):
    return z[0]**2+z[1]**2

def divrem(z, w):
    a,b = z
    c,d = w
    N = norm(w)
    x = (2*(a*c+b*d)+N)//(2*N)
    y = (2*(b*c-a*d)+N)//(2*N)
    return (x,y), (a-x*c+y*d,b-x*d-y*c)

def ggcd(a, b):
    while b != (0,0):
        a,b = b,divrem(a,b)[1]
    return a

def recover(Z, a, b, H):
    u,v,w = 2*b, a-5*Z*b, -2*Z*a-b
    A,B = 10*Z*Z+1, 4*Z
    assert u*u+v*v+w*w == H*H and A*u+B*v+2*w == 0
    W = A*A+B*B+4
    d = H-w
    assert d > 0
    x,y = A*d+2*u, B*d+2*v
    g = gcd(x,y,d)
    x,y,d = x//g,y//g,d//g
    assert x*x+y*y == W*d*d
    lam = ggcd((x,y),(d*d,0))
    assert norm(lam) == d*d
    (s,t),rem = divrem((x,y),lam)
    assert rem == (0,0)
    pair = 2*s-t, s+2*t
    assert norm(pair) == 500*Z**4+180*Z*Z+25
    return pair,d,lam

assert pell(R,4) == pell(M,4) == (1,0)
assert pell(M,5) == (1,0)
y,w = pell(R,5)
assert 2*y*w % 5 == 3

a,b = 6,1
L,C = 4*a*a+25*b*b, a*a+5*b*b
assert L == 13**2 and 5*1321 == L*C-9*a*a*b*b
assert (1321-5)//2+3*a*b == 4*L
assert recover(4,a,b,51) == ((348,99),25,(24,7))
assert isqrt(1+250*4**2)**2 != 1+250*4**2
assert (500*24**4+180*24**2+25) % 121 == 33

q = 4259**2
assert pell(M,q) == (1,0)
y,w = pell(R,q)
Z = 2*y*w % q
assert (2*(500*Z**4+180*Z*Z)+73) % q == 4259*4017
