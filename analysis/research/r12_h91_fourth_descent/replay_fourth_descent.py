from fractions import Fraction as Q

def mul(a, b):
    x,y = a
    u,v = b
    return x*u+y*v, x*v+y*u+y*v

g2 = mul((3,1),(3,1))
c,d = mul((0,1),mul(g2,g2))
x,y = 2*c+d,5*d
assert (x,y) == (716,1690)
assert y*y-5*x*x == 20*11**4
assert 2735**2 < 15*x*x-14*11**4 < 2736**2

m,n = 161,81
a,b = m+n,m-n
F = a**4-Q(16,15)*m*n*b*b
G = 25*a**4-Q(16,3)*m*n*b*b
for p,x,y,sign in [(7,2,38,1),(23,190,430,-1)]:
    q = p*p
    assert F.numerator*pow(F.denominator,-1,q)%q == x*x%q
    assert G.numerator*pow(G.denominator,-1,q)%q == y*y%q
    assert x*y*pow(5*a**4,-1,p)%p == sign%p


from math import isqrt, gcd
from itertools import product

def conj(z): return (z[0]+z[1],-z[1])
def fp4(g): return mul(mul(g,g),mul(g,g))
def norm(g): return mul(g,conj(g))[0]
def mp(a,b,p): return tuple(x%p for x in mul(a,b))
def power(z,n,p):
    a=(1,0)
    while n:
        if n%2:a=mp(a,z,p)
        z=mp(z,z,p);n//=2
    return a

# Independent full finite norm-one square test for each representative prime.
for p in (7,11,13,17,19,23,29,31,37,41,43):
    split=pow(5,(p-1)//2,p)==1
    squares={mp(g,g,p) for g in product(range(p),repeat=2) if norm(g)%p==1}
    for j,xi,eta in product((1,3),(-1,1),(-1,1)):
        eps=1 if j==1 else -1
        target=power((0,1),xi*eta-j+4*(p*p-1),p)
        yes=tuple(eta*x%p for x in target) in squares
        want=(eta==1 if p%4==3 else True) if split else (
            xi==eps if p%4==1 else xi*eta==eps)
        assert yes==want,(p,j,xi,eta)
    if split:
        assert (pow(3,(p-1)//2,p)==1)==(p%60 in {1,11,49,59})

for m,n in ((0,1),(1,1),(1,0)):
    a,b=m+n,m-n
    X,Y=a**4-Q(16,15)*m*n*b*b,25*a**4-Q(16,3)*m*n*b*b
    x,y=isqrt(X.numerator),isqrt(Y.numerator)
    e=(a&-a).bit_length()-1
    assert X==x*x and Y==y*y
    assert (x,y)==(4**e,5*4**e)
    assert (-1)**e*x%5==1
    d=isqrt(15*x*x-14*a**4)
    assert 2*b*b in {a*a+d,a*a-d}
print('Quartic descent arithmetic, local sign group table, and recovery controls PASS.')
