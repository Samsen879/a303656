from bisect import bisect_right
from fractions import Fraction as F
from math import isqrt

D, H, G = 10**6, 2**29, 10**12
Lmin = F(254,5)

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
assert Wlow > F(31,2)


print('PASS disjoint short mass >31/2 at log Z>=50.8')
