from math import gcd

T = 3**34884
b,c = 3**46189,3**11305
B,C = b*b,c*c
A0,B0 = (B-C)//2,(B+C)//2
assert A0%104 == B0%153 == 0
Xi = (B0//153,-(A0//104))
h = 185**2
K = ((-153,104),(153,104))
z,p = (13,4),(8,-17)

def mul(z,w):
    a,b = z
    c,d = w
    return a*c-b*d,a*d+b*c

def cj(z):
    return z[0],-z[1]

def sub(z,w):
    return z[0]-w[0],z[1]-w[1]

def dot(z,w):
    return z[0]*w[0]+z[1]*w[1]

def det(z,w):
    return z[0]*w[1]-z[1]*w[0]

def norm(z):
    return dot(z,z)

def div(z,w):
    a,b = mul(z,cj(w))
    n = norm(w)
    assert a%n == b%n == 0
    return a//n,b//n

def gg(z,w):
    while w != (0,0):
        a,b = mul(z,cj(w))
        n = norm(w)
        q = ((2*a+n)//(2*n),(2*b+n)//(2*n))
        z,w = w,sub(z,mul(w,q))
    return z

def xgcd(a,b):
    x0,y0,x1,y1 = 1,0,0,1
    while b:
        q,r = divmod(a,b)
        a,b = b,r
        x0,x1 = x1,x0-q*x1
        y0,y1 = y1,y0-q*y1
    return (a,x0,y0) if a>0 else (-a,-x0,-y0)

def shortest(P,target):
    # All integral solutions lie on j + Z*v. Round its norm minimizer.
    a,b = P
    d,s,t = xgcd(a,b)
    assert d and target%d==0 and a*s+b*t==d
    j = (s*(target//d),t*(target//d))
    v = (b//d,-a//d)
    k = (-2*dot(j,v)+norm(v))//(2*norm(v))
    j = (j[0]+k*v[0],j[1]+k*v[1])
    assert dot(j,P)==target and 2*abs(dot(j,v))<=norm(v)
    return j

R = norm(Xi)
V2 = 2*b**4+25
s0,m0 = dot(*K),det(*K)
assert m0==-31824 and s0==-12593 and h*h-s0*s0==m0*m0
assert [dot(k,Xi) for k in K]==[-B,C]
assert K[1]==mul(z,z) and K[0]==tuple(-v for v in cj(K[1]))
assert norm(gg(K[0],K[1]))==1
assert m0*m0*R==h*(B*B+C*C)+2*s0*B*C
assert V2//R<2**20 and m0*m0<2**30 and h<2**16
assert B%C==0 and B//C==T*T and T*T>2**(58+4*27000)
assert [shortest(Xi,t) for t in (-B,C)]==list(K)

# A genuine different orientation of the same Gaussian norm.
assert norm(p)==353 and norm(gg(Xi,p))==353
Psi = mul(div(Xi,p),cj(p))
units = ((1,0),(0,1),(-1,0),(0,-1))
orbit = {mul(u,v) for u in units for v in (Xi,cj(Xi))}
assert norm(Psi)==R and Psi not in orbit
assert gcd(*Psi)==gcd(*Xi)==3**22608
mins = [norm(shortest(Psi,t)) for t in (-B,C)]
assert all(n*R>V2 for n in mins)
print("partial conjugation",353,"minimum integer direction bits",
      [n.bit_length() for n in mins])

# Apply the same rational rotation to the two original directions.
num = mul(cj(p),cj(p))
J = [mul(num,k) for k in K]  # Numerators, common denominator 353.
assert all(not all(v%353==0 for v in j) for j in J)
assert all(norm(j)==353**2*h for j in J)
assert [dot(j,Psi) for j in J]==[-353*B,353*C]
assert all(mul(j,cj(Psi))==mul((353,0),mul(k,cj(Xi)))
           for j,k in zip(J,K))
print("rational directions",353,"both cross-products unchanged")

# Recover actual coordinate pairs of a literal ordinary-height control.
L2 = div((13*(T-1),4*(T+1)),(32,8))
scale = 3**22608
Q = tuple(v//scale for v in Xi)
assert norm(L2)%353==0
dp = norm(L2)//353
assert norm(Q)%dp==0
D = 3**22614*dp
assert R%D==0
gbar = mul((3**11307,0),gg(Q,(dp,0)))
assert norm(gbar)==D
g,f = cj(gbar),div(Xi,gbar)

a = 25
U,r = divmod(a*D+(h//a)*norm(f),2)
assert r==0 and b**4<U*U<=V2 and U%64==27 and U%3==0
for k,t,j in zip(K,(b,c),J):
    x = gg(k,(a,0))
    y = cj(div(k,x))
    assert (norm(x),norm(y))==(a,h//a)
    P,F = mul(x,g),mul(y,f)
    E = mul(P,cj(F))
    assert mul((353,0),E)==mul(j,cj(Psi))
    w = div(sub(mul(P,P),mul(F,F)),(2,0))
    assert norm(w)==U*U-t**4
print("same genuine height and coordinate pairs",U%64,U%3)
