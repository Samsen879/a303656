from fractions import Fraction as F
from math import isqrt

def ceil(x):
    return -(-x.numerator // x.denominator)

def logs(x):
    u = (x-1)/(x+1)
    a = 2*sum(u**(2*j+1)/(2*j+1) for j in range(32))
    return a, a+2*u**65/(65*(1-u*u))

def ilog(x):
    k = x.bit_length()-1
    a,b = logs(F(x,2**k))
    l,h = logs(F(2))
    return a+k*l, b+k*h

def grid(bounds):
    a,b = bounds
    g = 10**12
    return F(a.numerator*g//a.denominator,g), F(ceil(b*g),g)

def sqrt_up(x,g=2**300):
    return F(isqrt(x.numerator*g*g//x.denominator)+1,g)

A = 1/(1-F(291803558458345998,10**24))
beta = F(271772074279126736580-759407019371064967,10**24)*A
eps, f = F(1,2**220), 1+F(1,10**18)

def gate(x,w):
    Z,C = 21*x//64, F(693147,10**6)*x
    L,U = grid(ilog(Z))
    a,b = ilog(x)
    l,h = logs(F(10**6,693147))
    cl,ch = grid((a-h,b-l))
    assert L >= F(254,5) and C >= max(140,2*Z) and Z >= 3**31
    assert F(693147,10**6) < logs(F(2))[0]
    assert F(104,69)*Z+230 < F(x,2)
    assert F(x,32) > 10*2**33+320
    assert 1000*(1+F(1,2**230)) < 1024

    tail = F(12,isqrt(isqrt(Z**3)))+F(168,isqrt(isqrt(isqrt(Z**7))))
    tail += (6019+10*U+37/L)/Z
    T = (24*tail+F(3936,25*Z))*F(2500,24649)
    Sy = F(891,500)*(2*ch+1/(4*cl))
    E = F(10000,24649)*(
        (2*Sy-2*L+F(9,4))*F(50,9)/C+2*Sy*F(1475,324)/C**2)
    raw = (sqrt_up(T)+sqrt_up(E))**2+(F(208,3)*(1+2*ch)+512)/C

    S, W = F(891,500)*(U+1/(2*L)), sqrt_up(F(761,100)*U,10**12)
    Phi = F(50,9)/C*(F(3,2)*(S-L)+F(8,5))
    Phi += F(325,108)*Z/C**2+F(775,72)*S/C**2
    PhiI = F(50,9)/C*(W-F(31,2))+F(325,108)*Z/C**2+F(80,27)*W/C**2
    assert 0 < PhiI < Phi < F(1,16)

    g,k0 = sqrt_up(F(301,500)*U,10**6), F(8,225)
    t = k0*w/g
    delta = F(15,2)*F(4*11**11,13**13)*(w-beta)**13/(A**12*w*w)
    test = g*g/(k0*k0*A**3)*((A-1)*F(7,20)+beta*F(31,100))+delta/t**2
    bare = delta+f*(raw+Phi+3*eps)/t**2+6*f*eps/t
    return ceil(10**18*(bare+2*f*sqrt_up(PhiI*test))), ceil(10**18*bare)

assert gate(2**75,F(1735,10000)) == (862623018,775076160)
assert gate(149*2**68,F(172,1000))[0] == 786716743
assert gate(75*2**69,F(172,1000))[0] == 783532513
assert 224201585006408+783532513+2 == 224202368538923
