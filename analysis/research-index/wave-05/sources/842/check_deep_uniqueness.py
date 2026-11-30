from fractions import Fraction as Q
from math import prod

P = prod((103,127,131,151))
G = 72*P**2
C,U,W = 20186395111860173428050,696150,156026934144900
K,nu = C-U*((P+1)//2),C//2-16

def log_bounds(n):
    def series(x):
        t = (x-1)/(x+1)
        z = 2*sum((t**(2*j+1)/(2*j+1) for j in range(80)), Q(0))
        return z,z+2*t**161/(161*(1-t*t))
    k = n.bit_length()-1
    a,b = series(Q(2))
    u,v = series(Q(n,1<<k))
    return k*a+u,k*b+v

l3,h3 = log_bounds(3)
l5,h5 = log_bounds(5)
lg,hg = log_bounds(G)
l51,h51 = log_bounds(51)
l100,h100 = log_bounds(100)
# As in the verified native log bound, the correction from the
# smaller powers and the "+1" inside 1+(.51 lambda)^2 is <10^-50.
assert U>150 and K-2*(U+W)>150 and C>300
assert 3**150>10**60 and 5**300>10**60*3**300
err = Q(1,10**50)
lo = 2*(K+U)*l3-C*h5-hg+2*(l51-h100)-err
hi = 2*(K+U)*h3-C*l5-lg+2*(h51-l100)+err
raw = 7372321460575020681550
assert raw<=lo/h5<=hi/l5<raw+1
m0 = (raw+2)//2+5
S = 6213024000000000
assert 2*S+2<m0<nu and Q(51,100)*5**5>1000
assert Q(695,10)*(24*Q(262,1000)+4*Q(51,100)*Q(151,100))<700

M = 103*G
H,h1,h2 = [(pow(3,c,M)+pow(5,d,M))%M
           for c,d in ((C,C),(K+U,U),(K,U+W))]
d,t = (H-h1)%M,(h1-h2)%M
assert d%G==t%G==0
d,t = d//G,t//G
assert (d,t)==(94,29)
rows = {}
for r in (2,12,14,22,46,104):
    p = r*pow(5,nu,103)%103
    rows[r] = [s for s in range(103)
               if ((t-1-s*s)**2-4*d*(1+s*s)+4*p*p)%103==0]
    assert p*p%103 not in (94,20)
assert sum(map(len,rows.values()))==len(set(sum(rows.values(),[])))==14
print(m0,rows)

def even_root(e):
    modulus = 5**e
    x,m = 2,5
    while m<modulus:
        m = min(m*m,modulus)
        x = (x-(x*x+1)*pow(2*x,-1,m))%m
    return modulus-x if x%2 else x

for e in range(1,5):
    modulus = 5**e
    assert [x for x in range(0,modulus,2) if (x*x+1)%modulus==0] == [
        even_root(e)]
print([even_root(e) for e in range(1,5)])

# Actual smaller pole target. Test both the quotient and shifted root.
H,h1,h2 = 5**6+1,3**2+5**4,3**3+1
delta,T = (H-h1)//2,(h1-h2)//2
g,p,s,k = 125,250,2,58
A = 1+s*s
def F(k):
    return delta+T*k+A*k*(k-1)

q = Q(F(k),p)
assert q==Q(832,5) and F(k-2*s*p//A)%g==0
V = (q-p)/2
Y = p+V-k*s
X = (T-A)//2-s*Y
n = h1+2*(X*X+Y*Y)
assert n==20142 and H<n<=2*H
assert n-H==2*((X+k)**2+V**2)
assert n-h2==2*((X+1)**2+(Y+s)**2)
print(q,n)
