"""Independent finite controls for the #3641–#3655 index."""
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd, lcm


def mul(x, y, m):
    a, b, c, d = x
    e, f, g, h = y
    return tuple(t % m for t in (a*e+b*g, a*f+b*h, c*e+d*g, c*f+d*h))


I = (1, 0, 0, 1)
T = (4, 3, 5, 4)


def power(n, m):
    value, base = I, T
    while n:
        if n % 2:
            value = mul(value, base, m)
        base = mul(base, base, m)
        n //= 2
    return value


def residue(n, shift, modulus):
    a, b, _, _ = power(n, modulus)
    return (70*(a+b)**2 + 4-shift) % modulus


def y_at(n):
    a, b = 1, 0
    for _ in range(n):
        a, b = 4*a+15*b, a+4*b
    return b


def crt(constraints):
    x, m = 0, 1
    for r, n in constraints:
        g = gcd(m, n)
        assert (r-x) % g == 0
        x += m*((r-x)//g*pow(m//g,-1,n//g) % (n//g))
        m = lcm(m, n)
    return x,m


p6,p10 = 97843,1187
h6,h10 = 48921,297
for p,h,s,expected in ((p6,h6,6,[275,48645]),(p10,h10,10,[21,275])):
    u,v=1,1
    roots=[]
    for j in range(h):
        if (70*u*u+4-s)%p==0:
            roots.append(j)
        u,v=(4*u+3*v)%p,(5*u+4*v)%p
    assert roots==expected
    assert power(h,p)==I
    assert all(power(h//r,p)!=I for r in (3,11,23,709) if h%r==0)
m11,m23 = y_at(11),y_at(23)
M = lcm(m11,m23)
assert M==49044020354126606921105714113 and power(506,M)==I
assert all(power(506//p,M)!=I for p in (2,11,23))
vertices=((1,1012),(97291,2*h6),(43,2*h10))
edges=[]
for (u,m),(v,n) in combinations(vertices,2):
    g=gcd(m,n)
    edges.append((g,tuple(s for s in (1,-1) if (u-s*v)%g==0)))
assert edges==[(46,(1,)),(22,(-1,)),(6,(1,))]
for s,t in product((1,-1),repeat=2):
    signed=tuple((u*sgn,m) for (u,m),sgn in zip(vertices,(1,s,t)))
    assert any((u-v)%gcd(m,n) for (u,m),(v,n) in combinations(signed,2))
print("triangle",M,edges)

# Remove one actual return component while keeping the same two witness primes.
for actual_m,ord_m,sgn in ((m11,22,-1),(m23,46,1)):
    assert power(ord_m,actual_m)==I
    j0=0 if sgn==1 else -1
    a6=48645 if sgn==1 else -1-48645
    a10=21 if sgn==1 else -1-21
    j,step=crt(((0,ord_m),(a6,h6),(a10,h10),(j0,p6),(j0,p10)))
    assert power(j,actual_m)==power(step,actual_m)==I
    assert power(step,p6*p6)==power(step,p10*p10)==I
    assert residue(j,6,p6*p6)==47538*p6
    assert residue(j,10,p10*p10)==236*p10
    print("same pair after deleting one return component",ord_m,sgn,j,47538,236)

# Direct finite checks of the native D13 trace image. They do not choose stock.
for r in range(1,12):
    m=2**r
    S=((pow(3,92378,2*m)+pow(3,22610,2*m))%(2*m))//2
    C=13*S%m
    image={(x*x+pow(x,-1,m)**2*C*C)%m for x in range(1,m,2)}
    assert image=={k for k in range(m) if (k-26)%(2**min(r,7))==0}
sq19={y*y%19 for y in range(19)}
assert 8 not in sq19 and 15 not in sq19 and (8*15)%19 in sq19
for U26 in (14,5):
    assert not any((169*y*y-U26*y+81)%19==0 for y in range(19))
print("D13 binary image checked at depths 1..11; discriminant-only false positive modulo 19")

# Exact exponent substitution in the three #3653 RMS budget terms.
def rms(beta, frequency):
    return (beta,5*beta/2-(frequency+F(1,2))/2,
            3*beta-F(1,2)-max(0,frequency+beta-F(1,2))/4)
guard=max(rms(F(2,5),F(1,4)))
principal=max(rms(F(39,100),F(39,100)-F(1,6)))
assert (guard,principal)==(F(53,80),F(77,120))
assert (F(2,3)-guard,F(2,3)-principal)==(F(1,240),F(1,40))
print("RMS exponents and H margins",guard,principal,F(1,240),F(1,40))
