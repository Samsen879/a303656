from fractions import Fraction as F
from math import prod

P = 103*127*131*151
G = 72*P*P
C,U,W = 20186395111860173428050,696150,156026934144900
K,nu = C-U*((P+1)//2),C//2-16
assert (F(999,92000)-F(1,149)-F(1,10**6))/155>F(1,100000)
assert (F(1,155)-F(1001,208000))/155>F(1,100000)
assert F(32*10**10,5**90)<F(1,4)
for r in (46,104):
    assert 75<F(r*r+4800,2*r)<F(r*r+4900,2*r)<77
    assert max(abs(F(z-r*r,2*r)) for z in (4800,4900))<31

def dif(m):
    M = G*m
    h = [(pow(3,a,M)+pow(5,b,M))%M
         for a,b in ((C,C),(K+U,U),(K,U+W))]
    d,t = (h[0]-h[1])%M,(h[1]-h[2])%M
    assert d%G==t%G==0
    return d//G,t//G

reads = ((64,2,16),(27,3,2),(103,103,0),
         (127,127,73),(131,131,0),(151,151,0))
for r,want in (
    (46,(64,9,1,4,1,1,2)), (104,(64,9,1,4,1,1,13))
):
    caps = []
    for m,l,mark in reads:
        e = (r & -r) if l==2 else 1
        R = 2*m if l==2 else m
        M = e*R
        d,t = dif(M)
        p = r*pow(5,nu,M)%M
        inv = pow(p//e,-1,R)
        half = 0 if l==2 else pow(2,-1,m)
        counts = []
        for s in range(M):
            A,count = 1+s*s,0
            for k in range(M):
                f = (d+t*k+A*k*(k-1))%M
                if f%(2*e if l==2 else e):
                    continue
                q = f//e*inv%R
                if l==2:
                    if (t-A)%2:
                        continue
                    V,c = (q-p)//2,(t-A)//2
                else:
                    V,c = (q-p)*half,(t-A)*half
                count += ((c-s*(p+V)+A*k)**2+V*V)%m==mark
            counts.append(count)
        caps.append(max(counts))
    l = 23 if r==46 else 13
    d,t = dif(l)
    caps.append(max(sum((d+t*k+(1+s*s)*k*(k-1))%l==0
                        for k in range(l)) for s in range(l)))
    assert tuple(caps)==want
    print(r,prod(caps),3*prod(caps))

H,h1,h2 = 3**9+5**9,3**7+5**5,1+5
d,T = (H-h1)//2,(h1-h2)//2
p,s = 46*25,2
A,c = 1+s*s,(T-1-s*s)//2
assert abs(F(p*T,p*p+d)-s)<1

def coords(k):
    V = F(d+T*k+A*k*(k-1)-p*p,2*p)
    Y = p+V-k*s
    X = c-s*Y
    return X+k,V,X,Y

def norm(k):
    W,V,_,_ = coords(k)
    return W*W+V*V

# On this bounded comparison interval, W,V are negative and increasing.
a,b = -100,100
for k in (a,b):
    vp = F(T+(2*k-1)*A,2*p)
    assert vp>0 and A-s*vp>0
assert coords(b)[0]<0 and coords(b)[1]<0
for M in (4,23,25):
    for u in range(M):
        pts = list(range(a+(u-a)%M,b+1,M))
        assert min(map(norm,pts))==norm(pts[-1])

k = -66
W,V,X,Y = coords(k)
E = 5*(V+p//2)
assert E.denominator==1 and E%5 and (A//5*E-2*c*s)%5==0
N = norm(k)
n = H+2*N
assert N.denominator==1 and n==3607402 and H<n<=2*H
marks = tuple(int(N)%m for m in (64,27,103,127,131,151))
assert marks==(17,7,95,52,119,85)
for h,(x,y) in zip((H,h1,h2),((W,V),(X,Y),(X+1,Y+s))):
    u,v = (3*x-4*y)/5,(4*x+3*y)/5
    assert u.denominator==v.denominator==1
    assert 2*(u*u+v*v)==n-h
print(n,marks)
