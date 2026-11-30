from math import gcd, isqrt

R=325711910198085528830610062016471656069548792375596036800256126308953374926215221730060151779947206951341890575036256
M=1094676699539239024746596407024893750462971190055258714090303594983547356450906265233693200632403762672822004586418400
I=(1,0)

def pell(n,q):
    def mul(a,b):
        x,y=a
        u,v=b
        return (x*u+250*y*v)%q,(x*v+y*u)%q
    a,g=I,(39480499,2496966)
    while n:
        if n&1:a=mul(a,g)
        g=mul(g,g)
        n//=2
    return a

def T(z):
    return 500*z**4+180*z*z

def gm(a,b):
    x,y=a
    u,v=b
    return x*u-y*v,x*v+y*u

def norm(a):
    return sum(x*x for x in a)

def gg(a,b):
    while b!=(0,0):
        d=norm(b)
        u,v=gm(a,(b[0],-b[1]))
        x,y=gm(((2*u+d)//(2*d),(2*v+d)//(2*d)),b)
        a,b=b,(a[0]-x,a[1]-y)
    return a

def make(n,A,rho,UV,uv):
    assert norm(UV)==A and norm(uv)==n and (rho*rho+A)%n==0
    q=n*n
    r=(rho-n*((rho*rho+A)//n)*pow(2*rho,-1,n))%q
    U,V=gm(UV,uv)
    X,Z=U*pow(r,-1,q)%q,V*pow(r*r,-1,q)%q
    assert (X*X-A*Z*Z+n)%q==0
    return X,Z

def recover(n,A,rho,X,Z):
    assert (rho*rho+A)%n==0 and (X*X-A*Z*Z+n)%(n*n)==0
    d=gcd(n,X,Z)
    assert n%(d*d)==0
    j=n//(d*d)
    if j==1:return d,0
    a=(X//d)*pow(Z//d,-1,j)%j
    r=rho*pow(a,-1,j)%j
    assert (r*r+1)%j==0
    u,v=gg((j,0),(r,1))
    assert u*u+v*v==j
    return d*u,d*v

# Both identities have degree at most four in w².
for w2 in range(5):
    z2=4*w2*(1+250*w2)
    t=500*z2*z2+180*z2
    assert norm((20000*w2*w2+280*w2,
                 10000*w2*w2-360*w2-1))==t+1
    assert 2*norm((15*z2+2,5*z2+3))==t+26
assert pell(2*R,12)==pell(2*M,12)==I

# t=0, outside the protected progression. Combine 5 and 13.
X,Z=make(65,1,18,(0,-1),(4,7))
assert (X,Z)==(524,4)
z=recover(65,1,18,X,Z)
assert all(norm(gg(z,(k,0)))==k for k in (5,13))

# Literal protected index.
k,p=58,14207
assert p%4==3 and all(p%d for d in range(2,isqrt(p)+1))
q=p*p
u=pell(2*(R+M*k),q)[1]
t=T(u)
assert (t+2)%q==12579*p and (t+26)%p==24
assert 2*norm((15*u*u+2,5*u*u+3))==t+26
q=4259**2
assert pell(M,q)==I
assert (2*T(pell(2*(R+M*k),q)[1])+73)%q==4017*4259
print("transfer verified; protected +26 positive, +2 vetoed, e=73 intact")
