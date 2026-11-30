from fractions import Fraction as Q
from math import prod

P = prod((103,127,131,151))
G = 72*P*P
C,U,W = 20186395111860173428050,696150,156026934144900
K,nu = C-U*((P+1)//2),C//2-16
assert 69**2*G < 5**32 and 2*5**32 < 100**2*G
assert 100*104 < 151*69 and 2*3**30*10**5 < 5**30
assert 2*U < C and K+U < C and 5*(K+U) > 4*C
assert 2*(U+W)+2 < K+U and U >= 2 and G < 2**70
assert C%10 == 0 and C//10 > 300 and 3**8 > 2*5**5
assert Q(2501,980) > 1+Q(151,100)+Q(490,200000)
assert C>30 and 1788516364032 > 6*100*625

def dif(m):
    M = G*m
    H,h1,h2 = [(pow(3,i,M)+pow(5,j,M))%M
               for i,j in ((C,C),(K+U,U),(K,U+W))]
    d,t = (H-h1)%M,(h1-h2)%M
    assert d%G == t%G == 0
    return d//G,t//G

assert dif(3125) == (1875,704)
rows = ((64,2,0,16),(27,5,0,2),(103,26,55,0),
        (127,57,26,73),(131,35,119,0),(151,15,75,0))
for m,s,k,mark in rows:
    e = 2 if m==64 else 1
    R = e*m
    M = e*R
    d,t = dif(M)
    p,A = 2*pow(5,nu,M)%M,1+s*s
    f = (d+t*k+A*k*(k-1))%M
    assert f%e == 0
    q = f//e*pow(p//e,-1,R)%R
    if e==2:
        assert f%4 == (t-A)%2 == 0
        V,c = (q-p)//2,(t-A)//2
    else:
        inv = pow(2,-1,m)
        V,c = (q-p)*inv,(t-A)*inv
    assert ((c-s*(p+V)+A*k)**2+V*V)%m == mark

for e in (7,8):
    g = 5**e
    d,t = dif(g)
    for s in range(25):
        A = 1+s*s
        if A%5 or A%25==0:
            continue
        c = (t-A)*pow(2,-1,g)%g
        D = 8*c*s*pow(A//5,-1,5)*5**(e-1)%g
        k,j = 0,5
        while j<g:
            j = min(j*j,g)
            k = (k-(d+t*k+A*k*(k-1)-D)
                 *pow(t+A*(2*k-1),-1,j))%j
        assert k%3125 == 1875
        dk = k*(k-1)
        assert (D-d-t*k-dk)%625 == 0
        m = 5**(e-4)
        root = ((D-d-t*k-dk)//625)*pow(dk//625,-1,m)%m
        assert {x for x in range(m) if x*x%m==root} == {s%m,-s%m}

H,h1,h2 = 5**6+1,3**2+5**4,3**3+1
d,T = (H-h1)//2,(h1-h2)//2
for s,p in ((2,250),(-2,-250)):
    k,A = 58,1+s*s
    q = Q(d+T*k+A*k*(k-1),p)
    V = (q-p)/2
    Y,c = p+V-k*s,(T-A)//2
    X,Z = c-s*Y,A*k+c-s*p
    N = (X+k)**2+V**2
    assert A*N == Z**2+(A*V-s*Z)**2
    assert H+2*N == 20142 and 0<N<=Q(H,2)
    for label,(x,y) in zip((H,h1,h2),((X+k,V),(X,Y),(X+1,Y+s))):
        sig = 1 if s%5==2 else -1
        u,v = (3*x-4*sig*y)/5,(4*sig*x+3*y)/5
        assert u.denominator==v.denominator==1
        assert 2*(u*u+v*v)==20142-label

print("PASS: six native reads, reverse lift, ordinary bound, both rotations")
