from fractions import Fraction as F

P = 103*127*131*151
G = 72*P**2
C,U,W = 20186395111860173428050,696150,156026934144900
K,nu = C-U*((P+1)//2),C//2-16

assert C%10==0 and C>10000 and 2*U<C and K+U<C
assert 5*(K+U)>4*C and U>=2 and K+U-2*(U+W)>2
assert 2*10**5*3**30<5**30 and 3**8>2*5**5
assert 998*5**32>4800*1000*G
assert 1001*5**32<4900*1000*G
assert C//10>300 and 2**300>2*10**12*G
assert 2*125>3*81 and 3**500>2**500*4000*5**48*10**11
assert 16*4900*10**7<10**12 and 274*10**8<10**11
assert F(274,10**8)+F(201,10**7)<F(1,10000)
assert 10*9**8<9*5**11 and 4**8*5**256*9**10000<10**10000
assert 3*C<8*(nu-5)
assert 4800-F(1,10000)>28*170
assert F(30,280)-F(141,10**12)>F(1,10)
assert 2*100*(34-100)==-13200
assert -2*69*(34+69)==-14214

M = 3125*G
h = [(pow(3,a,M)+pow(5,b,M))%M
     for a,b in ((C,C),(K+U,U),(K,U+W))]
d,t = (h[0]-h[1])%M,(h[1]-h[2])%M
assert (d,t)==(1875*G,704*G)

for labels,s,k,n in (
    (((9,9),(7,1),(0,1)), 2,954,2044266),
    (((9,9),(7,5),(6,1)),-2,-1282,2120584),
):
    H,h1,h2 = [3**a+5**b for a,b in labels]
    p = 104*25
    d,T = (H-h1)//2,(h1-h2)//2
    A,c = 1+s*s,(T-1-s*s)//2
    f = d+T*k+A*k*(k-1)
    E,z = divmod(f,2*104*5)
    assert z==0 and E%5 and (A//5*E-2*c*s)%5==0

    V = (F(f,p)-p)/2
    Y = p+V-k*s
    X = c-s*Y
    w = X+k
    V0 = F(d-p*p,2*p)
    assert s*Y>0
    assert Y*Y-V*V==d+2*k*w-k*k
    assert k*(s*(p+V+Y)+2*w-k)==2*p*(V-V0)
    assert k*T==2*Y*(p+V-Y)+k*s*s+k*(1+2*X)
    assert H+2*(w*w+V*V)==n and H<n<=2*H

    sig = 1 if s%5==2 else -1
    coords = []
    for h,(x,y) in zip((H,h1,h2),((w,V),(X,Y),(X+1,Y+s))):
        u,v = (3*x-4*sig*y)/5,(4*sig*x+3*y)/5
        assert u.denominator==v.denominator==1
        assert 2*(u*u+v*v)==n-h
        coords.append((int(u),int(v)))
    print(s,k,n,coords)
