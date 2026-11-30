from fractions import Fraction as F
from math import isqrt, prod

def small_log(x,n=100):
    t = (x-1)/(x+1)
    z = 2*sum((t**(2*i+1)/(2*i+1) for i in range(n)),F(0))
    return z,z+2*t**(2*n+1)/((2*n+1)*(1-t*t))

L2,H2 = small_log(F(2))

def logs(x):
    k = 0
    while x>=2:
        x /= 2
        k += 1
    while x<1:
        x *= 2
        k -= 1
    a,b = small_log(x)
    return (a+k*L2,b+k*H2) if k>=0 else (a+k*H2,b+k*L2)

P = prod((103,127,131,151))
G = 72*P**2
C,U,W = 20186395111860173428050,696150,156026934144900
K = C-U*((P+1)//2)
assert 3**150>10**60 and 5**300>10**60*3**300
assert U>150 and K-2*(U+W)>150 and C>300 and K+U<C

# The omitted terms in log(lambda) contribute less than 10^-50.
l3,h3 = logs(F(3))
l5,h5 = logs(F(5))
lg,hg = logs(F(G))
err = F(1,10**50)
l = (K+U)*l3-C*h5/2-hg/2-err
u = (K+U)*h3-C*l5/2-lg/2+err

J = 2054759297846869940908
Q = 10**80
z = isqrt(5*Q**2)
a = logs(9+F(4*z,Q))[0]
b = logs(9+F(4*(z+1),Q))[1]
lo = l+logs(F(7,20))[0]
hi = u+logs(F(51,100))[1]
assert J*b+H2<lo and hi<(J+1)*a

# Native 103 read used to retain the short strip for the pole chart.
M = 103*G
H,h1,h2 = [(pow(3,c,M)+pow(5,d,M))%M for c,d in
           ((C,C),(K+U,U),(K,U+W))]
d,t = (H-h1)%M,(h1-h2)%M
assert d%G==t%G==0 and (d//G,t//G)==(94,29)
assert {94,20}.isdisjoint(
    (r*pow(5,C//2-16,103))**2%103 for r in (2,12,14,22,46,104)
)

a,b = 161,72
B,s = 1+4*b*b,2*a
assert a*a-5*b*b==1 and B%5 and 1+s*s==5*B
assert (B,s)==(20737,322)
assert 7*7-2*5*5==-1  # boundary: the lemma requires odd D
print(J,B,s,"PASS")
