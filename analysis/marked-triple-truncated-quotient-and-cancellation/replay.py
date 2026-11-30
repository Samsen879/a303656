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

# Entries are (s,k) for the dyadic, ternary, and four reserve reads.
rows = {
  2: ((2,0),(0,9),(26,55),(0,65),(35,119),(15,75)),
 12: ((4,2),(0,16),(9,13),(3,68),(51,61),(30,122)),
 14: ((2,0),(0,4),(48,26),(3,84),(56,116),(19,35)),
 22: ((2,0),(0,22),(29,39),(5,32),(24,41),(26,55)),
 46: ((2,0),(0,21),(27,94),(0,21),(36,130),(16,101)),
104: ((4,6),(0,6),(2,89),(3,23),(9,96),(17,58))}
extra = {14:(7,0),22:(11,0),46:(23,4),104:(13,0)}

for r,row in rows.items():
    period = 1
    for m,l,N,(s,k) in zip((64,27,*pr),(2,3,*pr),
                             (16,2,0,73,0,0),row):
        e = 1
        while r%(l*e)==0:
            e *= l
        R = 2*m if l==2 else m
        M = e*R
        period *= M
        d,t = dif(M)
        p = r*pow(5,nu,M)%M
        A = 1+s*s
        D,z = divmod((d+k*t+k*(k-1)*A)%M,e)
        assert z==0
        q = D*pow(p//e,-1,R)%R
        if l==2:
            assert (q-p)%2==(t-A)%2==0
            V,c = (q-p)//2,(t-A)//2
        else:
            V,c = (q-p)*pow(2,-1,m),(t-A)*pow(2,-1,m)
        assert ((c-s*(p+V)+A*k)**2+V*V)%m==N
    if r in extra:
        l,k = extra[r]
        d,t = dif(l)
        assert (d+k*t+k*(k-1))%l==0  # s=0
        period *= l
    assert period<5**30

assert dif(5)==(0,4) and (4+(2*4-1)*2)%5==3
assert Q(1,5**9)<Q(69,50000)
assert Q(119,100)**2>Q(7,5)
assert Q(131,100)**2+Q(1,100)**2<Q(9,5)

H,h1,h2 = 5**6+1,3**2+5**4,3**3+1
d,T = (H-h1)//2,(h1-h2)//2
s,k,p = 2,58,250
A = 1+s*s
c = (T-A)//2
D = d+k*T+k*(k-1)*A
q = Q(D,p)
V = (q-p)/2
Y = p+V-k*s
X = c-s*Y
n = h1+2*(X*X+Y*Y)
assert q==Q(832,5) and n==20142 and H<n<2*H
assert (A//5*(D//25)-4*2*s*c)%5==0
for h,(x,y) in zip((H,h1,h2),((40,54),(68,122),(67,125))):
    assert n-h==x*x+y*y
print(len(rows),D,q,n)
