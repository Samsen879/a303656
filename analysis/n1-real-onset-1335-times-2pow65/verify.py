from bisect import bisect_right
from fractions import Fraction as F
from math import isqrt

D, H, G = 10**6, 2**29, 10**12
Lmin = F(5113,100)

def ceil(x):
    return -(-x.numerator//x.denominator)

def logs(x, n=32):
    u = (x-1)/(x+1)
    a = 2*sum(u**(2*j+1)/(2*j+1) for j in range(n))
    return a, a+2*u**(2*n+1)/((2*n+1)*(1-u*u))

def ilog(x):
    k = x.bit_length()-1
    a,b = logs(F(x,2**k))
    l,u = logs(F(2))
    return a+k*l, b+k*u

def grid(bounds):
    a,b = bounds
    return F(a.numerator*G//a.denominator,G), F(ceil(b*G),G)

l2,h2 = grid(ilog(2))
dl,dh = grid(ilog(D))
_, on = grid(ilog(8*10**9))

def error(t):
    c = F(1,840) if t >= on else F(3,125)
    return c*(1/t+F(3,2)/t**2)

def mass(al, ah, bl):
    if bl <= ah:
        return F(0)
    z = G*(logs(bl/ah)[0]/2-error(al)-error(bl))
    return F(max(0,z.numerator//z.denominator),G)

prime = bytearray(b'\1')*(D+1)
prime[:2] = b'\0\0'
for p in range(2,isqrt(D)+1):
    if prime[p]:
        prime[p*p:D+1:p] = b'\0'*((D-p*p)//p+1)
ps = [p for p in range(7,D+1,4) if prime[p]]
bins, counts = [0]*30, [0]*30

def visit(d,i,w):
    k = (d-1).bit_length()
    bins[k] += G*w//d
    counts[k] += 1
    for j in range(i,bisect_right(ps,H//d,i)):
        visit(d*ps[j],j+1,w)

for a in (1,4,8):
    for b in (1,3,9,27):
        visit(a*b,0,1 if a==1 else 4)
assert (sum(bins),sum(counts)) == (9582433514834,32296486)

Wlow = F(0)
for k,ticks in enumerate(bins):
    U = Lmin-k*h2
    extensions = 1+mass(dl,dh,U)
    for j in range(0,60,2):
        al,ah = dl+j*l2,dh+j*h2
        bl,bh = dl+(j+2)*l2,dh+(j+2)*h2
        if 2*bh > U:
            break
        a = mass(al,ah,bl)
        extensions += a*mass(bl,bh,U-bh)+a*max(0,a-F(1,D))/2
    Wlow += F(ticks,G)*extensions
assert Wlow > F(389,25)

def sqrt_up(x,g=2**300):
    return F(isqrt(x.numerator*g*g//x.denominator)+1,g)

A = 1/(1-F(291803558458345998,10**24))
beta = F(271772074279126736580-759407019371064967,10**24)*A
eps, f = F(1,2**220), 1+F(1,10**18)

def gate(x):
    Z, C = 21*x//64, F(693147,10**6)*x
    L,U = grid(ilog(Z))
    assert L >= Lmin and F(693147,10**6) < l2
    assert C >= max(140,2*Z) and Z >= 3**31
    assert F(104,69)*Z+230 < F(x,2)
    assert F(x,32) > 10*2**33+320
    assert 1000*(1+F(1,2**230)) < 1024

    logC = ilog(x)[1]-logs(F(10**6,693147))[0]
    S, W = F(891,500)*(U+1/(2*L)), sqrt_up(F(761,100)*U,10**12)
    Phi = F(50,9)/C*(F(3,2)*(S-L)+F(8,5))
    Phi += F(325,108)*Z/C**2+F(775,72)*S/C**2
    PhiI = F(50,9)/C*(W-F(389,25))+F(325,108)*Z/C**2+F(80,27)*W/C**2
    assert 0 < PhiI < Phi < F(1,16)

    tail = F(12,isqrt(isqrt(Z**3)))+F(168,isqrt(isqrt(isqrt(Z**7))))
    tail += (6019+10*U+37/L)/Z
    raw = F(101,100)*(24*tail+F(3936,25*Z))*F(2500,24649)
    raw += (20000*(1+2*logC)+512)/C
    g, k0, w = sqrt_up(F(301,500)*U,10**6), F(8,225), F(1721,10000)
    t = k0*w/g
    delta = F(15,2)*F(4*11**11,13**13)*(w-beta)**13/(A**12*w*w)
    test = g*g/(k0*k0*A**3)*((A-1)*F(7,20)+beta*F(31,100))+delta/t**2
    payment = delta+f*(raw+Phi+3*eps)/t**2
    payment += 2*f*sqrt_up(PhiI*test)+6*f*eps/t
    return ceil(10**18*payment)

assert gate(1334*2**65) == 784744738
assert gate(1335*2**65) == 784379618
assert 224201585006408+784379618+2 == 224202369386028
assert 224202369386028 < 224202369437801
