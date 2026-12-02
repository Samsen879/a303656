from fractions import Fraction as F
from math import prod

P = prod((103,127,131,151))
G = 72*P**2
C,U,W = 20186395111860173428050,696150,156026934144900
K,nu = C-U*((P+1)//2),C//2-16
assert C%10==0 and C>1000 and 2*U<C and K+U<C
assert 5*(K+U)>4*C and U>=2 and K+U-2*(U+W)>2
assert 1000*3**30<5**30 and 3**8>2*5**5
assert 998*5**32>4800*1000*G
assert 1001*5**32<4900*1000*G
assert C//10>300 and 2**300>20000*G
assert 2*125>3*81 and 3**500>2**500*4000*5**48*10**11
rs = (2,12,14,22,46,104)
assert all(F(r*r+4800,2*r)>75 for r in rs)
assert all(F(4800-r*r,2*r)>71 for r in rs[:4])
assert 104*(1+F(141,10000))*40<4798
assert F(3,2000)+F(1,80000)<1

def dif(m):
    M = m*G
    H,h1,h2 = [(pow(3,i,M)+pow(5,j,M))%M
               for i,j in ((C,C),(K+U,U),(K,U+W))]
    d,t = (H-h1)%M,(h1-h2)%M
    assert d%G==t%G==0
    return d//G,t//G

assert dif(2)==(0,1) and dif(3125)==(1875,704)
panels = []
for r in (46,104):
    panel = []
    for l in (103,131,151):
        d,t = dif(l)
        p = r*pow(5,nu,l)%l
        pairs = [(s,k) for s in range(l) for k in range(l)
                 if (d+t*k+k*(k-1)*(1+s*s)-p*p)%l==0
                 and ((2*k-1)*(1+s*s)-2*p*s+t)%l==0]
        assert len(dict(pairs))==len(pairs)
        panel.append(pairs)
    panels.append(panel)
assert panels==[
    [[(27,94),(76,64)],[(36,130),(95,126)],[(16,101),(135,11)]],
    [[(2,89),(4,11),(99,61),(101,71)],[(9,96),(122,109)],
     [(17,58),(44,35),(107,71),(134,95)]]
]

H,h1,h2 = 5**6+1,3**2+5**4,3**3+1
d,t = (H-h1)//2,(h1-h2)//2
p,s,k = 250,2,58
A,c,dk = 1+s*s,(t-1-s*s)//2,k*(k-1)
V0 = F(d-p*p,2*p)
q = F(d+t*k+A*dk,p)
V = (q-p)/2
Y = p+V-k*s
X = c-s*Y
w = X+k
assert 2*p*w==p*(t+2*k-1)-s*(d+(k*s-p)*((k-1)*s-p)+t*k+dk)
assert w==F(t,2)-(p+V0)*s+F(2*k-1,2)*A-s*(V-V0)
for h,(x,y) in zip((H,h1,h2),((w,V),(X,Y),(X+1,Y+s))):
    a,b = (3*x-4*y)/5,(4*x+3*y)/5
    assert a.denominator==b.denominator==1
    assert 2*(a*a+b*b)==20142-h
assert H<20142<=2*H
print("PASS: native bounds, six invertible zero-mark tables, exact control")
