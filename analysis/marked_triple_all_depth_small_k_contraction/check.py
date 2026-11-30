from fractions import Fraction as F

P = 103*127*131*151
G = 72*P*P
C,U,W = 20186395111860173428050,696150,156026934144900
K,nu = C-U*((P+1)//2),C//2-16
rs = (2,12,14,22,46,104)
assert C%10==0 and C>10000 and 2*U<C and K+U<C
assert 5*(K+U)>4*C and U>=2 and K+U-2*(U+W)>2
assert 1000*3**30<5**30 and 3**8>2*5**5
assert 998*5**32>4800*1000*G
assert 1001*5**32<4900*1000*G
assert C//10>300 and 2**300>20000*G
assert 2*125>3*81 and 3**500>2**500*4000*5**48*10**11
assert 104*30*(1+F(141,10000))<3447
assert F(3,2000)+F(1,60000)<1
assert all(F(r*r+4800,2*r)>75 for r in rs)
assert all(F(4800-r*r,2*r)>71 for r in rs[:4])
assert 10*9**8<9*5**11
assert 4**8*5**256*9**10000<10**10000

def dif(m):
    M = G*m
    H,h1,h2 = [(pow(3,a,M)+pow(5,b,M))%M
               for a,b in ((C,C),(K+U,U),(K,U+W))]
    d,t = (H-h1)%M,(h1-h2)%M
    assert d%G==t%G==0
    return d//G,t//G

assert dif(2)==(0,1) and dif(5)==(0,4) and dif(103)==(94,29)
p2 = [(r*pow(5,nu,103))**2%103 for r in rs]
assert p2==[68,79,36,91,25,17]
assert not set(p2)&{94,20}

H,h1,h2 = 3**9+5**9,1+5**7,3**3+5**3
d,t = (H-h1)//2,(h1-h2)//2
p,s = 50,-18
A,c = 1+s*s,(t-1-s*s)//2
assert A==25*13
for k,want in ((-87,0),(-67,5)):
    f = d+t*k+A*k*(k-1)
    E,z = divmod(f,4)
    assert z==0 and E%5==3 and (13*E-2*c*s)%25==want
    V = (F(f,p)-p)/2
    Y = p+V-k*s
    X = c-s*Y
    if want:
        assert (X*X+Y*Y).denominator==5
        continue
    n = H+2*((X+k)**2+V*V)
    assert n==3113314 and H<n<=2*H
    coords = []
    for h,(x,y) in zip((H,h1,h2),((X+k,V),(X,Y),(X+1,Y+s))):
        u,v = (-7*x-24*y)/25,(24*x-7*y)/25
        assert u.denominator==v.denominator==1
        assert 2*(u*u+v*v)==n-h
        coords.append((int(u),int(v)))
    assert coords==[(-218,-723),(1213,-215),(1230,-209)]

print("PASS: native all-depth bounds, depth-two target, failed cancellation")
