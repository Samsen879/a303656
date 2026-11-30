from math import prod

rows = ((256,2,0,16),(27,5,0,2),(103,26,55,0),
        (127,57,26,73),(131,35,119,0),(151,15,75,0))

def crt(rows):
    M = prod(m for m,r in rows)
    return sum(r*(M//m)*pow(M//m,-1,m) for m,r in rows)%M, M

s,_ = crt([(m,a) for m,a,k,n in rows]+[(25,2)])
k0,L = crt([(m,k) for m,a,k,n in rows])
assert (s,k0,L) == (26669166643202,769306685184,1788516364032)
A = 1+s*s
assert A%25 == 5

P = prod((103,127,131,151))
G = 72*P**2
C,U,W = 20186395111860173428050,696150,156026934144900
K,nu = C-U*((P+1)//2),C//2-16
assert U>=2 and K+U-2*(U+W)>2 and 5*(K+U)>4*C
assert G<2**70 and C//10>300 and 3**8>2*5**5

def dif(m):
    M = G*m
    H,h1,h2 = [(pow(3,a,M)+pow(5,b,M))%M
               for a,b in ((C,C),(K+U,U),(K,U+W))]
    d,t = (H-h1)%M,(h1-h2)%M
    assert d%G == t%G == 0
    return d//G,t//G

def F(k,d,t):
    return d+k*t+A*k*(k-1)

assert dif(5) == (0,4)
assert (2*s*(4*pow(2,-1,5)))%5 == 3

for m,_,_,mark in rows:
    d,t = dif(m)
    p = 2*pow(5,nu,m)%m
    f = F(k0,d,t)%m
    if m == 256:
        assert f%4 == (t-A)%2 == 0
        q = f//2*pow(p//2,-1,128)%128
        v,c,m = (q-p)//2,(t-A)//2,64
    else:
        q = f*pow(p,-1,m)%m
        v,c = (q-p)*pow(2,-1,m),(t-A)*pow(2,-1,m)
    assert ((c-s*(p+v)+A*k0)**2+v*v)%m == mark

for e in range(2,13):
    m,u = 5**e,5**(e-1)
    d,t = dif(m)
    k,j = 0,5
    while j < m:
        j = min(j*j,m)
        k = (k-F(k,d,t)*pow(t+A*(2*k-1),-1,j))%j
    k,_ = crt([(L,k0),(m,(k+3*u)%m)])
    assert F(k,d,t)%m == 12*u%m
    assert F(k+2*L*u,d,t)%m == 8*u%m

print("PASS: six native reads, depth-one lift, failed lift")
