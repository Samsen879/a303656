R=325711910198085528830610062016471656069548792375596036800256126308953374926215221730060151779947206951341890575036256
M=1094676699539239024746596407024893750462971190055258714090303594983547356450906265233693200632403762672822004586418400
K=18160658398237794025414
p=79

def pell(n,m):
    def mul(a,b):
        y,z=a
        w,v=b
        return (y*w+250*z*v)%m,(y*v+z*w)%m
    a,b=(1,0),(39480499,2496966)
    while n:
        if n&1:
            a=mul(a,b)
        b=mul(b,b)
        n//=2
    return a

def target(k,m):
    return pell(2*(R+M*k),m)

assert pell(2*M,p*p)==(1,34*p)
y,z=target(0,p)
u=z*pow(3,-1,p)%p
assert (u,y)==(34,20) and 20*u*y*34%p==13
assert (5313**2+74)%(p*p)==0 and (5313+217)%(p*p)==70*p
assert pow(-5%p,39,p)==p-1
assert pell(R,121)==pell(M,121)==(1,0)

E=1105
assert E==12**2+31**2 and (5*E-(E+1)**2)%121==33
for k,a,j2 in ((47,8,1),(K,34,29)):
    m=p**3
    y,z=target(k,m)
    u=z*pow(3,-1,m)%m
    A=(1+30*u*u)%m
    assert A==a*p*p
    assert (5*E*A-(E+1)**2)%m==j2*p*p
    if k==47:
        g=(394684,123951)
        w=(146806,420342)
        assert (w[0]-g[0]+2*g[1])%m==24
        assert (w[1]-2*g[0]-g[1])%m==62
        assert sum(t*t for t in g)%m==A
        assert sum(t*t for t in w)%m==(5*A-4)%m
    else:
        assert pow(j2,39,p)==p-1
    q=4259
    _,z=target(k,q*q)
    assert (2*(500*z**4+180*z*z)+73)%(q*q)==4017*q

u,E,J=1820,3803801,43306901
assert J*J==5*E*(1+30*u*u)-(E+1)**2
assert 9801**2+1820**2==1+30*u*u
assert 9801**2+20020**2==1+150*u*u
print("frozen displacement controls, exact e=73, off-orbit norms: PASS")

from math import isqrt

def mul(a,b):
    return a[0]*b[0]-a[1]*b[1], a[0]*b[1]+a[1]*b[0]

def conj(z):
    return z[0],-z[1]

def norm(z):
    return z[0]**2+z[1]**2

def divmod_g(z,w):
    den=norm(w)
    z0=mul(z,conj(w))
    q=tuple((2*x+den)//(2*den) for x in z0)
    return q,tuple(x-y for x,y in zip(z,mul(q,w)))

def gcd_g(a,b):
    while b!=(0,0):
        a,b=b,divmod_g(a,b)[1]
    return a

def recover(u,E,J):
    A=1+30*u*u
    assert E>0 and J*J==5*E*A-(E+1)**2
    e=gcd_g((E,0),(J,-1))
    assert norm(e)==E
    x,r=divmod_g((-E-1,J),conj(e))
    assert r==(0,0)
    pi=(1,2)
    if divmod_g(x,pi)[1]!=(0,0):
        x,e=conj(x),conj(e)
    g,r=divmod_g(x,pi)
    assert r==(0,0) and norm(g)==A
    w=tuple(x0+2*e0 for x0,e0 in zip(x,e))
    assert norm(w)==5*A-4
    return g,w
for j in (-J,J):
    g,w=recover(u,E,j)
    assert sorted(map(abs,g))==[1820,9801] and sorted(map(abs,w))==[9801,20020]
checks=0
for U in range(0,129,4):
    A=1+30*U*U
    B=5*A-4
    def coordinates(n):
        return [(a,b) for a in range(1,isqrt(n)+1,2)
                if ((b:=isqrt(n-a*a))%4==0 and a*a+b*b==n)]
    for a,b in coordinates(A):
        for c,d in coordinates(B):
            c=c if c%4==a%4 else -c
            x=mul((1,2),(a,b))
            e=((c-x[0])//2,(d-x[1])//2)
            ep,j=mul(x,conj(e))
            e0=norm(e)
            assert e0%8==1 and ep==-e0-1
            recover(U,e0,j)
            checks+=1
print("Gaussian gcd recovery and small exhaustive coordinate pairs:", checks)
