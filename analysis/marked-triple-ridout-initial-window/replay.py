from fractions import Fraction as Q
from math import lcm, prod

pr = (103,127,131,151)
P = prod(pr)
G = 72*P*P
C0,U,W = 20186395111860173428050,696150,156026934144900
offset = U*((P+1)//2)
nu = C0//2-16
J = lcm(8,6,4*5**4,*[p*(p-1) for p in pr])
d = J*((19*nu)//(100*J))

assert 200*d>37*nu and 100*d<=19*nu and 9**19<5**26
assert 12*P<5**14 and 123*nu>1000*(U+17)
assert 1000*(C0-offset)>=999*C0 and 4*(U+W)<C0
assert 2*(U+W)<C0-offset and C0-offset+U<C0
assert (3**999)**100>10*G*(5**680)**100
assert 5**(137*4000-1184)>3**(200*4000)
assert 99999*4*5**32>100000*138**2*G
assert 100001*4*5**32<100000*139**2*G

def dif(C,m):
    K,M = C-offset,m*G
    H,h1,h2 = [(pow(3,a,M)+pow(5,b,M))%M
               for a,b in ((C,C),(K+U,U),(K,U+W))]
    u,v = (H-h1)%M,(h1-h2)%M
    assert u%G==v%G==0
    return u//G,v//G

Cs = [C0+2*i*d for i in range(3)]
for C in Cs:
    assert dif(C,2)[1]==1
    assert dif(C,3125)[0]==1875 and dif(C,5)[1]==4
print(J,d,Cs)

M,L,n = 2*103*131*151,125,3
def digit(x):
    y = L*Q(9,5)**n*x
    return (y.numerator//y.denominator)%(L*M)

x = Q(7,13)
R = 5**(n-1)*M
assert digit(x)!=digit(x+R)
assert digit(x)==digit(x+5*R)
print(digit(x),digit(x+R),digit(x+5*R))
