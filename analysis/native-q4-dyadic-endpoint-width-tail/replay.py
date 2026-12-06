from fractions import Fraction as F
from math import gcd

def root(n, d):
    a, b = 0, 1 << ((n.bit_length()+d-1)//d)
    while b-a > 1:
        c = (a+b)//2
        if c**d <= n:
            a = c
        else:
            b = c
    return a

k = 10**10 + (1-10**10)%1080
b, c = 2*k**153, 10+2*k**153
for phase, off, t in ((73,113,3), (181,383,0)):
    u = 10*k**47 + off + 1080*t
    j, rem = divmod(u*k**153-3,5)
    a = u+j
    m = a*a+j*j+b*b+c*c-12
    assert rem == 0 and a*b-j*c == 6 and gcd(a,j) == 3
    assert m%216 == phase and m*(m+24)%65 == 0
    assert m == (a-b)**2+(j+c)**2
    assert m+24 == (a+b)**2+(j-c)**2
    q = (a*a+j*j)//9
    a0 = 9*q+F(4,q)-12
    n = root(2*m,3)+1
    X,H = n**3,n**2
    K = root(X**11,50)
    assert X < 32*q and 16*q <= X and 13**2000 <= X
    for Z in (m-H,m):
        assert X <= 3*Z <= 3*X and Z > a0
        assert (Z<m<=Z+H) == (Z == m-H)
        R = Z+H-a0
        assert (2*R)**200 > X**153 > (R/8)**200
        assert R**200 > X**151
        A = root(X,300)+1
        assert 4*A*A*q*R < (H*K)**2
        assert 2*A*q < H*K*K
    h = 108*65*(K+1)
    assert K < F(h,108*65) < 2*K and (32*h)**3 < X
    print(phase, t, gcd(a,j), (1000*q)//X)
