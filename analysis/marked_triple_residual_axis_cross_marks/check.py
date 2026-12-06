from fractions import Fraction as F
from itertools import product
from math import gcd, prod

ls = (103,131,151)
P = prod((103,127,131,151))
L = prod(ls)
G = 72*P*P
C,U,W = 20186395111860173428050,696150,156026934144900
K,nu = C-U*((P+1)//2),C//2-16
m0 = 3686160730287510340781
rs = (2,12,14,22,46,104)

def dif(l):
    M = G*l
    H,h1,h2 = [(pow(3,a,M)+pow(5,b,M))%M for a,b in
               ((C,C),(K+U,U),(K,U+W))]
    d,t = (H-h1)%M,(h1-h2)%M
    assert d%G==t%G==0
    return d//G,t//G

def directions(l,r):
    d,t = dif(l)
    p = r*pow(5,nu,l)%l
    return [s for s in range(l)
            if ((t-1-s*s)**2-4*d*(1+s*s)+4*p*p)%l==0]

def orbit(l):
    a,b = 1,0
    out = []
    while not out or b:
        out.append((a,b))
        a,b = (2*a-b)%l,(a+2*b)%l
    assert a and (l+1)%len(out)==0
    return out

orb = {l:orbit(l) for l in ls}
assert [len(orb[l]) for l in ls]==[104,33,76]
def axis(l,r):
    return [m for m,(a,b) in enumerate(orb[l])
            if any((a+b*s)*(a*s-b)%l==0 for s in directions(l,r))]

assert not any(axis(131,r) for r in (2,14,46,104))
assert not axis(151,12)
assert axis(103,22)==[16,36,68,88]
assert axis(151,22)==[11,27,49,65]
assert {m%4 for m in axis(103,22)}.isdisjoint(
       {m%4 for m in axis(151,22)})
for l,m,s in ((103,36,74),(151,27,48)):
    a,b = orb[l][m]
    assert s in directions(l,22) and (a+b*s)%l==0

rows = {}
for r in rs:
    for ss in product(*(directions(l,r) for l in ls)):
        s = sum(z*(L//l)*pow(L//l,-1,l)
                for z,l in zip(ss,ls))%L
        assert s not in rows
        rows[s] = r
assert len(rows)==104

def logs(n):
    def series(t):
        x = (t-1)/(t+1)
        s = 2*sum((x**(2*j+1)/(2*j+1) for j in range(80)),F(0))
        return s,s+2*x**161/(161*(1-x*x))
    k = n.bit_length()-1
    a,b = series(F(2))
    c,d = series(F(n,1<<k))
    return k*a+c,k*b+d

# Bound log(lambda / 5**m0). The omitted native terms give <10^-50.
assert U>150 and K-2*(U+W)>150 and C>300 and C>K+U
assert 3**150>10**60 and 5**300>10**60*3**300
l3,h3 = logs(3)
l5,h5 = logs(5)
lg,hg = logs(G)
err = F(1,10**50)
lo = (K+U)*l3-(C//2+m0)*h5-hg/2-err
hi = (K+U)*h3-(C//2+m0)*l5-lg/2+err
w = 2306983113450
l,u = F(w,10**16),F(w+1,10**16)
assert logs(w)[1]-logs(10**16)[0]<lo<=hi
assert hi<logs(w+1)[0]-logs(10**16)[1]

def atan(q):
    a = sum((F((-1)**i,(2*i+1)*q**(2*i+1))
             for i in range(80)),F(0))
    return a,a+F(1,161*q**161)

a,b = atan(2)
p1,p2 = atan(5)
q1,q2 = atan(239)
pi0,pi1 = 16*p1-4*q2,16*p2-4*q1
floor = lambda x:x.numerator//x.denominator
ceil = lambda x:-floor(-x)

def gauss(e):
    def mul(z,w):
        a,b = z
        c,d = w
        return (a*c-b*d)%L,(a*d+b*c)%L
    z,v = (1,0),(2,1)
    while e:
        if e&1:
            z = mul(z,v)
        v = mul(v,v)
        e //= 2
    return z

def data(d):
    m = m0-d
    quadrant = floor(2*m*a/pi1)
    assert quadrant==floor(2*m*b/pi0)
    x,y = gauss(m)
    assert y not in (0,1,L-1)
    B = y if quadrant%4<2 else -y
    assert gcd(B,L)==1
    return x,B,pow(5,m,L)

words = set()
counts = []
for d in range(1,12):
    x,B,Qm = data(d)
    iv = pow(Qm,-1,L)
    low,high = F(7,20)*l*5**d,F(51,100)*u*5**d
    W = set()
    for sign in (1,-1):
        a0,a1 = (low-1,high) if sign==1 else (low,high+1)
        for j in range(floor(a0)+1,ceil(a1)):
            W.update((x+B*sign*(s-j*Qm))*iv%L for s in rows)
    counts.append(len(W))
    words.update(W)

assert counts==[208,208,208,208,208,208,832,3120,15184,75088,355450]
assert len(words)==433672 and L-len(words)==1603771
assert 0 not in words and 1 not in words

# Depth m0-12. Zero passes this projection with an interior lift.
x,B,Qm = data(12)
j,s,sign = 26278,905528,-1
assert rows[s]==14 and (x+B*sign*(s-j*Qm))%L==0
assert F(7,20)*u*5**12<j-1 and j<F(51,100)*l*5**12
print([len(orb[l]) for l in ls],len(words),L-len(words))
print(12,rows[s],sign,j,s)
