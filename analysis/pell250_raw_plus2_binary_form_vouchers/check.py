from math import gcd, isqrt

R=325711910198085528830610062016471656069548792375596036800256126308953374926215221730060151779947206951341890575036256
M=1094676699539239024746596407024893750462971190055258714090303594983547356450906265233693200632403762672822004586418400

def pell(n,q):
    def mul(a,b):
        y,z=a
        u,v=b
        return (y*u+250*z*v)%q,(y*v+z*u)%q
    a,g=(1,0),(39480499,2496966)
    while n:
        if n&1:
            a=mul(a,g)
        g=mul(g,g)
        n//=2
    return a

FORMS={(1,1,18),(2,1,9),(3,1,6),(4,3,5)}
assert {
    (a,b,(b*b+71)//(4*a))
    for a in range(1,isqrt(71//3)+1)
    for b in range(a+1)
    if (b*b+71)%(4*a)==0 and (b*b+71)//(4*a)>=a
}==FORMS

def gm(a,b):
    x,y=a
    u,v=b
    return x*u-y*v,x*v+y*u

def norm(a):
    return sum(x*x for x in a)

def gg(a,b):
    while b!=(0,0):
        n=norm(b)
        c,d=gm(a,(b[0],-b[1]))
        x,y=gm(b,((2*c+n)//(2*n),(2*d+n)//(2*n)))
        a,b=b,(a[0]-x,a[1]-y)
    return a

def recover(Y,form,x,y):
    S=Y*Y+44
    a,b,c=form
    assert form in FORMS
    N=a*x*x+b*x*y+c*y*y
    assert 125*N==S*S-1775 and N%4==2
    assert gcd(N,3*5*71*S)==1
    d=gcd(x,y)
    x,y=x//d,y//d
    w=N//(2*d*d)
    assert w>0 and gcd(a*y*S,w)==1
    r=(5*(2*a*x+b*y)*pow(S*y,-1,w))%w
    assert (r*r+1)%w==0
    z=gg((w,0),(r,1))
    assert norm(z)==w
    z=gm(z,(d,d))
    assert norm(z)==N
    return z

Y=20001
assert (Y*Y-1)%250==0
z2=(Y*Y-1)//250
assert isqrt(z2)**2!=z2
out=recover(Y,(2,1,9),-1721819,11995280)
assert out==(7750061,-34931259)
assert norm(out)==1280256300828802
assert norm(out)%121==0 and norm(out)%1331
assert pow(2*(Y*Y+44)%11,5,11)==10

for q in (4,3,71):
    assert pell(2*R,q)==pell(2*M,q)==(1,0)
assert (45**2-1775)%71
q=4259**2
assert pell(M,q)==(1,0)
z=pell(2*R,q)[1]
assert (2*(500*z**4+180*z*z)+73)%q==4259*4017
print(out, "and exact e=73 verified")
