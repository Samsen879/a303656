from fractions import Fraction as F
from itertools import product
from math import gcd, prod

m = 3686160730287510340781
ls = (2,103,131,151)
M = prod(ls)

def atan_bounds(q):
    x = sum((F((-1)**j,(2*j+1)*q**(2*j+1))
             for j in range(80)),F(0))
    return x,x+F(1,161*q**161)

l,h = atan_bounds(2)
a,b = atan_bounds(5)
c,d = atan_bounds(239)
pi_lo,pi_hi = 16*a-4*d,16*b-4*c
lo,hi = 2*m*l/pi_hi,2*m*h/pi_lo
floor = lambda z:z.numerator//z.denominator
j = floor(lo)
assert j==floor(hi)==1088033871633587637910 and j%4==2
assert F(110912,10**6)<lo-j<=hi-j<F(110913,10**6)

def mul(z,w):
    a,b = z
    c,d = w
    return (a*c-b*d)%M,(a*d+b*c)%M

z,w,e = (1,0),(2,1),m
while e:
    if e&1:
        z = mul(z,w)
    w = mul(w,w)
    e //= 2
a,B = z[0],-z[1]%M
Q = pow(5,m,M)
assert (a,B,Q)==(3109986,885957,1021705) and gcd(B,M)==1
inv = pow(B,-1,M)
intercept,slope = -a*inv%M,Q*inv%M
assert (intercept,slope)==(2951484,2945675)

def direction(u):
    t = (intercept+slope*u)%M
    return t if t%2==0 else (Q-t)%M

P = prod((103,127,131,151))
G = 72*P**2
C,U,W = 20186395111860173428050,696150,156026934144900
K,nu = C-U*((P+1)//2),C//2-16

def dif(l):
    mod = G*l
    H,h1,h2 = [(pow(3,i,mod)+pow(5,j,mod))%mod
               for i,j in ((C,C),(K+U,U),(K,U+W))]
    d,t = (H-h1)%mod,(h1-h2)%mod
    assert d%G==t%G==0
    return d//G,t//G

assert dif(2)[1]==1
table = {}
for r in (2,12,14,22,46,104):
    choices = [[0]]
    for l in ls[1:]:
        d,t = dif(l)
        p = r*pow(5,nu,l)%l
        choices.append([s for s in range(l)
            if ((t-1-s*s)**2-4*d*(1+s*s)+4*p*p)%l==0])
    table[r] = {
        sum(x*(M//l)*pow(M//l,-1,l)
            for x,l in zip(xs,ls))%M for xs in product(*choices)
    }

words = {
    r:{(B*t+a)*pow(Q,-1,M)%M
       for s in ss for t in (s,(Q-s)%M)}
    for r,ss in table.items()
}
assert sum(map(len,words.values()))==len(set.union(*words.values()))==208
assert [len(v) for v in words.values()]==[64,16,16,32,16,64]
assert sorted(u for u in words[104] if direction(u)==65098)==[602724,1545275]
assert 0 not in set.union(*words.values())
assert 8000*M*25<4*5**17
assert 2*6213024000000000+2<m<nu

print(j, (a,B,Q), (intercept,slope), [len(v) for v in words.values()])
