from math import gcd

R=325711910198085528830610062016471656069548792375596036800256126308953374926215221730060151779947206951341890575036256
M=1094676699539239024746596407024893750462971190055258714090303594983547356450906265233693200632403762672822004586418400
FORMS={(1,1,18),(2,1,9),(3,1,6),(4,3,5)}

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

def at(k,q):
    return pell(2*(R+M*k),q)

def raw(k,q):
    z=at(k,q)[1]
    return (500*z**4+180*z*z+2)%q

def P(k,q):
    Y=at(k,q)[0]
    return ((Y*Y+44)**2-1775)%q

def from_root(Y,N,d,r):
    assert N%4==2 and N%(d*d)==0
    S=Y*Y+44
    assert S*S-1775==125*N and gcd(N,3*5*71*S)==1
    n=N//(d*d)
    w=n//2
    assert (r*r+1)%w==0
    b=S*r*pow(5,-1,w)%w
    b+=w*((1-b)*pow(w,-1,8)%8)
    assert (b*b+71)%(4*n)==0
    a,c=n,(b*b+71)//(4*n)
    x,y=1,0
    while True:
        shift=(a-b)//(2*a)
        b,c=b+2*a*shift,a*shift*shift+b*shift+c
        x-=shift*y
        assert a*x*x+b*x*y+c*y*y==n
        if a<=c:
            break
        a,c=c,a
        x,y=y,x
    if b<0:
        b,y=-b,-y
    assert (a,b,c) in FORMS and gcd(x,y)==1
    return (a,b,c),d*x,d*y

Y,N,d=20001,1280256300828802,11
w=N//(2*d*d)
r=(7750061//d)*pow(34931259//d,-1,w)%w
form,x,y=from_root(Y,N,d,r)
a,b,c=form
assert (form,x,y)==((2,1,9),1721819,-11995280)
assert a*x*x+b*x*y+c*y*y==N and gcd(x,y)==11
X,V=x//d,y//d
r2=5*(2*a*X+b*V)*pow((Y*Y+44)*V,-1,w)%w
assert r2 in (r,-r%w)

p,T=1319,659
j=0
assert pell(2*M*T,p*p)==(1,846*p)
for h in range(1,4):
    v=P(52+T*j,p**(h+1))
    assert v%p**h==0
    j+=p**(h-1)*(-(v//p**h)*pow(182,-1,p)%p)
k=52+T*j
period=T*p**4
assert k==680764116918 and period==1994640334162739
assert pell(2*M*period,p**5)==(1,0)
assert raw(k,p**5)==496*p**4

q=4259**2
assert pell(2*M,q)==(1,0)
assert (2*raw(k,q)+69)%q==4259*4017
print("Primitive-core round trip, forced divisor, and e=73 verified")
