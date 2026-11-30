from fractions import Fraction as Q
from math import prod

def small_log(x, n=80):
    # 1 <= x <= 2. The geometric tail is an upper bound.
    t = (x-1)/(x+1)
    z = 2*sum((t**(2*j+1)/(2*j+1) for j in range(n)), Q(0))
    err = 2*t**(2*n+1)/((2*n+1)*(1-t*t))
    return z,z+err

l2,h2 = small_log(Q(2))
def log_bounds(n):
    k = n.bit_length()-1
    l,h = small_log(Q(n,1<<k))
    return k*l2+l,k*h2+h

pr = (103,127,131,151)
P = prod(pr)
G = 72*P**2
C,U,W = 20186395111860173428050,696150,156026934144900
K,nu = C-U*((P+1)//2),C//2-16

def dif(m):
    M = G*m
    H,h1,h2 = [(pow(3,a,M)+pow(5,b,M))%M for a,b in
               ((C,C),(K+U,U),(K,U+W))]
    d,t = (H-h1)%M,(h1-h2)%M
    assert d%G==t%G==0
    return d//G,t//G

assert dif(103)==(94,29)
assert {94,20}.isdisjoint(
    {(r*pow(5,nu,103))**2%103 for r in (2,12,14,22,46,104)}
)

l3,h3 = log_bounds(3)
l5,h5 = log_bounds(5)
lg,hg = log_bounds(G)
l51,h51 = log_bounds(51)
l100,h100 = log_bounds(100)
assert Q(8,5)<l5 and h5<Q(162,100)
assert log_bounds(nu+2)[1]<51 and Q(22,7)<Q(16,5)
assert 18*24*81*64**5*log_bounds(12)[1]<94*10**12
S = 94*10**12*Q(81,100)*Q(8,5)*51
assert S==6213024000000000 and 2*S+2<nu//2

# Error from replacing the native log lambda by
# (K+U) log 3 - (C log 5 + log G)/2.
assert C>300 and U>150 and K-2*(U+W)>150
assert C>K+U and 2*U<K and nu>10000
assert 3**150>10**60 and 5**300>10**60*3**300
# The established lambda > g**(9/25) gives lambda > 10**40.
# These bounds give error < 10^-50 in the following log numerator.
err = Q(1,10**50)
lo = 2*(K+U)*l3-C*h5-hg+2*(l51-h100)-err
hi = 2*(K+U)*h3-C*l5-lg+2*(h51-l100)+err
a,b = lo/h5,hi/l5
floor = lambda x:x.numerator//x.denominator
assert floor(a)==floor(b)
raw = floor(b)
fa,fb = (S*a+2)/(S+1),(S*b+2)/(S+1)
assert floor(fa)==floor(fb)
cut = floor(fb)
assert cut>nu//2
print(raw,cut,raw-cut)

# Actual smaller labels. omega=1+2i and pi=2-i.
H,h1,h2 = 5**6+1,3**2+5**4,3**3+1
X,Y,V = Q(-177,5),Q(461,5),Q(-209,5)
def rot(a,b):
    return (3*a-4*b)/5,(4*a+3*b)/5

pairs = [rot(X+58,V),rot(X,Y),rot(X+1,Y+2)]
assert pairs==[(47,-7),(-95,27),(-96,29)]
assert rot(1,2)==(-1,2)
assert H<20142<=2*H
assert all(20142-h==2*(x*x+y*y)
           for h,(x,y) in zip((H,h1,h2),pairs))
print([(int(x),int(y)) for x,y in pairs])
