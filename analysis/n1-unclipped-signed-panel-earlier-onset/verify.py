from fractions import Fraction as F
from math import isqrt, lcm, factorial

def ceil(x):
    return -(-x.numerator//x.denominator)

def logs(x):
    u = (x-1)/(x+1)
    a = 2*sum(u**(2*j+1)/(2*j+1) for j in range(32))
    return a, a+2*u**65/(65*(1-u*u))

def ilog(x):
    k = x.bit_length()-1
    a,b = logs(F(x,2**k))
    l,h = logs(F(2))
    return a+k*l, b+k*h

def grid(bounds,g=10**12):
    a,b = bounds
    return F(a.numerator*g//a.denominator,g),F(ceil(b*g),g)

def root(x,k):
    a,b = 0,1<<((x.bit_length()+k-1)//k)
    while b-a>1:
        m = (a+b)//2
        if m**k <= x:
            a = m
        else:
            b = m
    return a

def su(x,g=2**300):
    return F(isqrt(x.numerator*g*g//x.denominator)+1,g)

D,B = 10**6,2**34
bl,bh = grid(ilog(B))
dl,_ = grid(ilog(D))
prime = bytearray(b'\1')*(D+1)
prime[:2] = b'\0\0'
for p in range(2,isqrt(D)+1):
    if prime[p]:
        prime[p*p::p] = b'\0'*((D-p*p)//p+1)
sieve = sum(((root(p*10**60,10)+1-10**6)*10**6+p-1)//p
            for p in range(7,D+1,4) if prime[p])
assert sieve < 928000000000
I = sum(((bh/10)**n-(dl/10)**n)/(n*factorial(n)) for n in range(1,25))
I += (bh/10)**25/(factorial(25)*(1-bh/260))
err = F(3,125)/dl
assert F(928,1000)+(F(1,2)+err)*I+6*err/dl < F(12,5)
v = F(12,5)
assert sum(v**j/factorial(j) for j in range(25))+v**25/(factorial(25)*(1-v/26)) < F(111,10)
u,v = [F(root(p*10**60,10)+1,10**6) for p in (2,3)]
assert (1+u**2+u**3/2)/F(5,2)*sum((v/3)**j for j in range(4))/F(40,27) < F(7,6)
assert F(761,100)*bh < F(67,5)**2
assert F(67,5)*F(111,10)*F(7,6) < 174

ell = 1
for n in range(1,32):
    ell = lcm(ell,3**n-1)
    if n >= 20:
        assert ilog(ell)[1] < F(9*n*n,25)
assert 3**20 < B and F(61,100)**2 > F(18,49)
assert 18*F(1000001,1000000)**2*F(51,50)*F(22,7)*F(61,100) < 36

A = 1/(1-F(291803558458345998,10**24))
beta = F(271772074279126736580-759407019371064967,10**24)*A
eps,f,k0 = F(1,2**220),1+F(1,10**18),F(8,225)

def gate(x,w):
    Z,C = 21*x//64,F(693147,10**6)*x
    L,U = grid(ilog(Z))
    a,b = ilog(x)
    l,h = logs(F(10**6,693147))
    cl,ch = grid((a-h,b-l))
    assert L>=F(254,5) and U<52 and B<Z and C>=max(140,2*Z)
    assert Z>=3**31 and F(693147,10**6)<ilog(2)[0]
    assert F(104,69)*Z+230 < F(x,2) and F(x,32)>10*2**33+320
    assert 1000*(1+F(1,2**230))<1024

    tail = F(12,isqrt(isqrt(Z**3)))+F(168,isqrt(isqrt(isqrt(Z**7))))
    tail += (6019+10*U+37/L)/Z
    T = (24*tail+F(3936,25*Z))*F(2500,24649)
    Sy = F(891,500)*(2*ch+1/(4*cl))
    E = F(10000,24649)*((2*Sy-2*L+F(9,4))*F(50,9)/C
                       +2*Sy*F(1475,324)/C**2)
    raw = (su(T)+su(E))**2+(F(208,3)*(1+2*ch)+512)/C

    S,W = F(891,500)*(U+1/(2*L)),su(F(761,100)*U,10**12)
    Phi = F(50,9)/C*(F(3,2)*(S-L)+F(8,5))
    Phi += F(325,108)*Z/C**2+F(775,72)*S/C**2
    PhiI = F(50,9)/C*(W-F(31,2))+F(325,108)*Z/C**2+F(80,27)*W/C**2
    assert 0<PhiI<Phi<F(1,16)
    r = F(13,36)/C
    tilt = F(root(r.numerator*10**300//r.denominator,10)+1,10**30)
    PB = F(50,9)*174/C*tilt+F(80,27)*14/C**2

    g = su(F(301,500)*U,10**6)
    t = k0*w/g
    assert w>beta and 1+18/w<128
    delta = F(15,2)*F(4*11**11,13**13)*(w-beta)**13/(A**12*w*w)
    DT = g*g/(k0*k0*A**3)*((A-1)*F(7,20)+beta*F(31,100))+delta/t**2
    psi = (g/k0)**2*F(31,100)*36/(2**17*bl)
    assert psi/DT+PB/PhiI<1
    signed = 2*f*(su((DT-psi)*PB)+su(psi*(PhiI-PB)))
    total = delta+f*(raw+Phi+3*eps)/t**2+signed+6*f*128*eps/t
    return ceil(10**18*total),ceil(10**18*signed)

assert gate(2**75,F(1735,10000)) == (829877690,54801531)
assert gate(140*2**68,F(1727,10000))[0] == 785387582
assert gate(141*2**68,F(863,5000)) == (781957879,52145805)
assert 224201585006408+781957879+2 == 224202366964289
