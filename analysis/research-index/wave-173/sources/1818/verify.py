from fractions import Fraction as F
from math import gcd, isqrt

E = 41727590255994152395974896627574877627334902128267611928100312006972419171644145624342111054124697470840560847081467102869533985119617563953294681093048555220373247636426289208091293312252469726466717984530135124420184919406786112
S = 13557249243835102654962881365632741397328975010041762070714200611984906169383349094956902657776044416463154170255389980017340162916018631246658692694005310771719697159385652706447427305437608487430478111241299753405663208700172108483460174400
BASE = (39480499, 2496966)

def W(z):
    return 100*z**4 + 36*z*z + 5

def target(z):
    return 5*W(z) - 25

def pm(a,b,m):
    x,y = a
    z,w = b
    return (x*z+250*y*w)%m, (x*w+y*z)%m

def pell(n,m):
    a,b = (1,0), BASE
    while n:
        if n&1:
            a = pm(a,b,m)
        b = pm(b,b,m)
        n //= 2
    return a

def prime(p):
    return p>1 and all(p%i for i in range(2,isqrt(p)+1))

def read(t,m):
    return W(pell(E+S*t,m)[1])%m

p,q,T,U = 5483,65267,2741,32633
D = T*U
assert BASE[0]**2-250*BASE[1]**2 == 1
assert (gcd(T,U),gcd(D,p*q),D) == (1,1,89447053)
packets = (
    (p,T,25172453,[(1790,2806,4992,2580),(2695,4895,491,461)]),
    (q,U,2765297523,[(8118,55953,37887,50618),(24010,38406,27380,43679)]),
)
for ell,L,z,rows in packets:
    assert prime(ell) and ell%4 == 3
    step,start = pell(S,ell),pell(E,ell)
    x,roots = start,[]
    for r in range(L):
        if W(x[1])%ell == 0:
            roots.append(r)
        x = pm(x,step,ell)
        assert (x==start) == (r+1==L)
    assert roots == [r for r,*_ in rows]
    assert pell(S*L,ell**2) == (1,z) and z%ell == 0
    for r,c,s,h in rows:
        assert read(r,ell**2) == ell*c
        assert read(r+L,ell**2) == ell*((c+s)%ell)
        assert s and (r-L*c*pow(s,-1,ell))%ell == h != 0
        u,v = pell(E+S*r,ell)
        assert (400*v**3+72*v)*u*(z//ell)%ell == s

def crt(a,m,b,n):
    return a+m*((b-a)*pow(m,-1,n)%n)

def a(j):
    return 1+D*j

def center(packet,r,depth):
    ell,L,_,rows = packet
    s = next(s for rr,c,s,h in rows if rr==r)
    n = 0
    for i in range(depth):
        m = ell**(i+1)
        v = read(r+L*n,m*ell)
        assert v%m == 0
        n += ell**i*(-(v//m)*pow(s,-1,ell)%ell)
    return (r+L*n)%ell**depth

H,K = center(packets[0],1790,3),center(packets[1],8118,3)
assert (H,K) == (58068662639,106908322053336)
t0 = crt(1790,T,8118,U)
assert t0 == 17727837

def schedule(u,v):
    return [crt(u+p*c,p*p,v+q*c,q*q) for c in range(3)]

def bucket(t):
    return tuple((h*pow(t,-1,l)-1)*pow(D,-1,l)%l
                 for l,h in ((p,H),(q,K)))

def exact(t,j,l):
    v = read(a(j)*t,l**4)
    assert v and v%l == 0
    return 1 if v%l**2 else 2 if v%l**3 else 3

js = schedule(0,0)
j0,j1,j2 = js
t = crt(crt(t0,D,(H+p*p)*pow(a(j0),-1,p**3)%p**3,p**3),
        D*p**3,(K+q*q)*pow(a(j1),-1,q**3)%q**3,q**3)
assert bucket(t) == (0,0)
vs = [(exact(t,j,p),exact(t,j,q)) for j in js]
assert t == 3818592976822094982219700963506076
assert vs == [(3,2),(2,3),(2,2)]
print("drop one",t,js,vs)

t = 26557047588660733
assert bucket(t) == (0,1)
for ell,j0 in ((p,0),(q,1)):
    m = ell*ell
    x,step = pell(E+S*t,m),pell(S*D*t,m)
    for j in range(p):
        assert W(x[1])%ell == 0
        assert (W(x[1])%m==0) == (j==j0)
        x = pm(x,step,m)
js = schedule(*bucket(t))
assert all((exact(t,j,p),exact(t,j,q))==(2,2) for j in js)
print("repaired",t,js)
assert 3*(p-1)*(q-1) == 1073364636
print("minimum",3*(p-1)*(q-1))

negative = [
 (1,32,2467,144,3041811),(1,34,563,2,158203),(1,36,443,106,97903),
 (1,37,2143,160,4594592),(1,40,463,16,214832),(1,41,283,2,13301),
 (2,1,487,216,237656),(2,5,307,72,46971),(2,9,163,18,13203),
 (2,13,331,96,109892),(2,17,479,102,114481),(2,25,151,6,2265),
 (2,29,643,12,206403),(2,37,227,23,25651),(2,41,467,74,108811),
 (2,45,787,33,309291),(2,49,1051,276,1105652),(2,53,751,6,56325),
 (2,61,431,8,18533),(2,65,359,36,64261),(2,73,4259,40,1209556),
 (2,81,347,20,60031),(2,85,211,28,44732),(2,89,587,35,171991),
]
for c,d,l,r,n in negative:
    assert prime(l) and l%4==3 and (E//2-r)%n==0 and (S//2)%n==0
    assert pell(n,l*l)==(1,0)
    x,y = pell(r,l*l)
    z = (c*target(2*x*y)+d)%(l*l)
    assert z%l==0 and z

small = (3,7,11,19,23,31)
for l in small:
    assert pell(E//2,l*l)==pell(S//2,l*l)==(1,0)
forms = {(1,d) for d in (24,27,28,30,31,32,34,36,37,38,39,40,41,42,43,44)}
forms |= {(2,d) for d in range(-31,90,4)}

def val(d,l):
    k = 0
    while d%l==0:
        d //= l
        k += 1
    return k

for c,d in forms-{(c,d) for c,d,*_ in negative}:
    k = val(d,2)
    assert (d//2**k%4==3 and k+2<=6) or any(
        val(d,l)%2 and val(d,l)<4 for l in small)
assert len(forms)==47 and E%4==S%4==0
assert BASE[0]%25==24 and BASE[1]%2==0
assert (2*target(pell(E,4259**2)[1])+73)%4259**2==4259*4017

# Clearing h**8 gives numerator degree at most 16.
for i in range(17):
    h = 1-250*i*i
    w,y = F(2*i,h),F(1+250*i*i,h)
    z = 2*y*w
    u = -60*w*w+(9+16*y)/25
    v = 80*w*w+(-12+12*y)/25
    c,d = 200*w*w+2,-100*w*w+3
    pts = {
        0:(20*z*z-6*z,10*z*z+12*z),
        5:(20*z*z-4*z+2,10*z*z+8*z+1),
        17:(20*z*z+4,10*z*z+1),18:(20*z*z+3,10*z*z+3),
        26:(20*z*z+5,10*z*z-1),29:(20*z*z+2,10*z*z+5),
        1:(20000*w**4+280*w*w,10000*w**4-360*w*w-1),
        16:(1400*w**3*y-40*w*w-4,200*w**3*y+20*w*y+280*w*w),
        13:(u*c-v*d,u*d+v*c),
    }
    assert all(x*x+y*y==target(z)+j for j,(x,y) in pts.items())
print("protected 9/47/e73 checked")
