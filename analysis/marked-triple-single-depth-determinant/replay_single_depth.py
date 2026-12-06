from math import prod

pr = (103, 127, 131, 151)
P = prod(pr)
G = 72*P**2
C, U, W = 20186395111860173428050, 696150, 156026934144900
K, nu = C-U*((P+1)//2), C//2-16
B = 4*103*131*151

def dif(m):
    M = G*m
    h, a, b = [(pow(3,i,M)+pow(5,j,M)) % M for i,j in
               ((C,C), (K+U,U), (K,U+W))]
    u, v = (h-a) % M, (a-b) % M
    assert u % G == v % G == 0
    return u//G, v//G

def F(k,s,m):
    d,t = dif(m)
    return (d+k*t+k*(k-1)*(1+s*s)) % m

def pm(m):
    return 46*pow(5,nu,m) % m

early = dict(zip(pr, ((85,40), (1,122), (15,70), (30,36))))

def marked(s,k,V,m):
    if (F(k,s,m)-pm(m)*(pm(m)+2*V)) % m:
        return False
    _,t = dif(2*m)
    y = pm(m)+V-k*s
    a = t-1-s*s
    if m == 256:
        assert a % 2 == 0
        x, read = a//2-s*y, 512
    else:
        x = a*pow(2,-1,m)-s*y
        read = 243 if m == 27 else m**3
    want = {256:128, 27:198, 103:0, 127:127**2, 131:0, 151:0}
    if G*((x+k)**2+V*V) % read != want[m]:
        return False
    if m in pr:
        assert (G*(x*x+y*y) % read,
                G*((x+1)**2+(y+s)**2) % read) == tuple(
                    r*m*m for r in early[m])
    return True

assert B == 8149772 and (dif(127),pm(127)) == ((0,70),113)
assert pow((73-B*B) % 127,63,127) == 126
assert pow(73,63,127) == 1
assert not any(marked(s,k,0,127) for s in range(127) for k in range(127))

V = -2*B
for m,s,k in ((256,2,8), (27,0,21), (103,27,94),
              (127,55,32), (131,36,130), (151,16,101)):
    assert marked(s,k,V,m)
assert F(4,0,23) == 0 and 2*V % 5 != 0

assert dif(5) == (0,4)
assert F(4,1,5) == 0
assert (4+2*(2*4-1)) % 5 == 3
assert (-(2*4*3+4*(2*4-1)*2+4*2**2)*pow(6,-1,5)) % 5 == 4

def root(s,e,value=lambda m:0):
    k,m = 4,5
    assert (F(k,s,m)-value(m)) % m == 0
    for _ in range(1,e):
        M = 5*m
        k, = (k+i*m for i in range(5)
              if (F(k+i*m,s,M)-value(M)) % M == 0)
        m = M
    return k

k0,k1,k2 = [root(s,12) for s in (1,26,51)]
J = 25*(k2-2*k1+k0)
assert J % 5**6 == 0 and J % 5**7 != 0
assert F(2*k1-k0,51,5**4) == 0 and F(2*k1-k0,51,5**5) != 0
assert root(1,2,lambda m: pm(m)*(pm(m)+2*V) % m) == 24

assert C > 2000 and 6*K > 5*C and 2*(U+W) < K and C-U > 10
assert (5**11)**2000 > 5**96*(3**16)**2000
assert 36*101*5**32 < 10000*46**2*G < 49*99*5**32
assert 243**1000 > 10**36*G**3*125**1000

H,h1,h2 = 3**8+5**6, 3**6+5**3, 3**3+5**2
for s,k,p,q,n,inside in ((2,15,119,149,22686,True),
                         (4,-13,77,111,350814,False)):
    y,v = (p+q)//2-k*s, (q-p)//2
    x = ((h1-h2)//2-1-s*s)//2-s*y
    assert (n-H,n-h1,n-h2) == (2*((x+k)**2+v*v),
                                2*(x*x+y*y), 2*((x+1)**2+(y+s)**2))
    assert (H<n<=2*H) == inside
print("PASS", B, J, J//5**6 % 5)
