from fractions import Fraction as Q
from math import prod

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

rs = (2,12,14,22,46,104)
assert dif(103)==(94,29) and dif(5)==(0,4)
p2 = [(r*pow(5,nu,103))**2%103 for r in rs]
assert p2==[68,79,36,91,25,17]
assert set(p2).isdisjoint({94,20})

# (s,k) at the dyadic, ternary and four reserve rows.
rows = (
    ((2,0),(0,9),(26,55),(0,65),(35,119),(15,75)),
    ((4,2),(0,16),(9,13),(3,68),(51,61),(30,122)),
    ((2,0),(0,4),(48,26),(3,84),(56,116),(19,35)),
    ((2,0),(0,22),(29,39),(5,32),(24,41),(26,55)),
    ((2,0),(0,21),(27,94),(0,21),(36,130),(16,101)),
    ((4,6),(0,6),(2,89),(3,23),(9,96),(17,58)),
)
extra = {14:(7,0),22:(11,0),46:(23,4),104:(13,0)}
for r,row in zip(rs,rows):
    for m,l,N,(s,k) in zip((64,27,*pr),(2,3,*pr),(16,2,0,73,0,0),row):
        e = 1
        while r%(l*e)==0:
            e *= l
        R = 2*m if l==2 else m
        M = e*R
        d,T = dif(M)
        p = r*pow(5,nu,M)%M
        A = 1+s*s
        D,rem = divmod((d+k*T+k*(k-1)*A)%M,e)
        assert rem==0
        q = D*pow(p//e,-1,R)%R
        if l==2:
            assert (q-p)%2==(T-A)%2==0
            V,c = (q-p)//2,(T-A)//2
        else:
            V,c = (q-p)*pow(2,-1,m),(T-A)*pow(2,-1,m)
        assert ((c-s*(p+V)+A*k)**2+V*V)%m==N
    if r in extra:
        l,k = extra[r]
        d,T = dif(l)
        assert (d+k*T+k*(k-1))%l==0  # s=0

H,h1,h2 = 5**6+1,3**2+5**4,3**3+1
d,T = (H-h1)//2,(h1-h2)//2
s,k,p = 2,58,250
A = 1+s*s
D = d+k*T+k*(k-1)*A
q = Q(D,p)
V = (q-p)/2
Y = p+V-k*s
X = (T-A)//2-s*Y
assert q==Q(832,5) and H<20142<2*H

# For omega=1+2i, pi=2-i. Rotate by (3+4i)/5.
def rot(x,y):
    return (3*x-4*y)/5,(4*x+3*y)/5

pairs = [rot(X+k,V),rot(X,Y),rot(X+1,Y+s)]
assert pairs==[(47,-7),(-95,27),(-96,29)]
assert all(20142-h==2*(a*a+b*b)
           for h,(a,b) in zip((H,h1,h2),pairs))
print(p2,[(int(a),int(b)) for a,b in pairs])
