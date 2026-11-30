from math import prod

P = prod((103,127,131,151))
G = 72*P**2
C,U,W = 20186395111860173428050,696150,156026934144900
K,nu = C-U*((P+1)//2), C//2-16

def dif(m):
    M = G*m
    h,a,b = [(pow(3,i,M)+pow(5,j,M))%M for i,j in
             ((C,C),(K+U,U),(K,U+W))]
    d,t = (h-a)%M,(a-b)%M
    assert d%G == t%G == 0
    return d//G,t//G

assert dif(5) == (0,4)
assert dif(5**5)[0] == 3*625

def F(z,s,m,normalized):
    d,t = dif(625*m if normalized else m)
    if normalized:
        assert d%625 == 0
        d //= 625
    A = 1+s*s
    return (d+(t-A)*z+(625 if normalized else 1)*A*z*z)%m

def coeff(s,z,normalized):
    _,t = dif(5)
    c = 625 if normalized else 1
    A = [1+s*s,2*s,1]
    inv = pow(t+A[0]*(2*c*z-1),-1,5)
    f = [z,0,0,0]
    for i in range(1,4):
        r = [c*sum(f[j]*f[e-j] for j in range(e+1))-f[e]
             for e in range(i+1)]
        f[i] = -inv*sum(A[e]*r[i-e] for e in range(min(2,i)+1))%5
    return f[0],f[2],f[3]

rows = []
for s in range(5):
    z = -3*pow(3-s*s,-1,5)%5
    assert [a for a in range(5) if F(a,s,5,True)==0] == [z]
    for k in range(5):
        if F(k,s,5,False)==0:
            rows.append((s,k,*coeff(s,z if k==0 else k,k==0)))
assert rows == [(0,0,4,3,0),(0,2,2,4,0),(1,0,1,4,2),(1,4,4,4,0),
                (2,0,3,0,2),(3,0,3,0,3),(4,0,1,4,3),(4,4,4,4,0)]

def root(s):
    z,m = -3*pow(3-s*s,-1,5)%5,5
    for _ in range(15):
        z, = (z+i*m for i in range(5) if F(z+i*m,s,5*m,True)==0)
        m *= 5
    return z

for s0,unit in ((2,4),(3,1)):
    s = [s0+25*i for i in range(4)]
    z = [root(x) for x in s]
    extrapolated = z[0]-3*z[1]+3*z[2]
    J = 2*25**3*(z[3]-extrapolated)
    assert J%5**12==0 and J//5**12%5==unit
    assert F(extrapolated,s[3],5**6,True)==0
    assert F(extrapolated,s[3],5**7,True)!=0
    print(s0,z,unit)

assert C>100000 and 1000*K>=999*C and 2*(U+W)<K
assert (3**999)**100 > 10*G*(5**680)**100
assert 5**(137*4000-1184) > 3**(200*4000)
assert 36*101*5**32 < 10000*46**2*G < 49*99*5**32
print("PASS: eight phases, two cubic controls")
