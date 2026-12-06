from math import gcd, isqrt

R=325711910198085528830610062016471656069548792375596036800256126308953374926215221730060151779947206951341890575036256
M=1094676699539239024746596407024893750462971190055258714090303594983547356450906265233693200632403762672822004586418400

def mul(a,b,q):
    y,z=a
    u,v=b
    return (y*u+250*z*v)%q,(y*v+z*u)%q

def pell(n,q):
    a,g=(1,0),(39480499,2496966)
    while n:
        if n&1:
            a=mul(a,g,q)
        g=mul(g,g,q)
        n//=2
    return a

def raw(k,q):
    z=pell(2*(R+M*k),q)[1]
    return (500*z**4+180*z*z+2)%q

# Reduce the trace form of Phi_37 modulo X^2+356X+3284.
u,v=(2,0),(0,1)
a,b=1,1
for _ in range(2,19):
    x,y=v
    z,w=u
    u,v=v,(-3284*y-z,x-356*y-w)
    a+=v[0]
    b+=v[1]

N=a*a-356*a*b+3284*b*b
p=14207
assert N==p*102063376121202385750650204956513598507396394105909777788527
assert p%4==3 and all(p%d for d in range(2,isqrt(p)+1))
q=p*p
X=2*pell(4*(R+M*58),p)[0]%p
assert X==3295 and (X*X+356*X+3284)%p==0
assert (a+b*X)%p==0
assert pell(4*(R+M*58),p)!=(1,0)
assert pell(4*37*(R+M*58),p)==(1,0)
assert pell(2*M*74,q)==(1,5716*p)
assert all(pell(2*M*d,p)!=(1,0) for d in (2,37))
assert raw(58,q)==12579*p
assert pell(2*M*74*p,q)==(1,0)

A,B=659*1319**2,74*p
assert gcd(A,B)==1
k=660370+A*((58-660370)*pow(A,-1,B)%B)
assert k==887172806406562 and A*B==1205338714243682
assert pell(2*M*A,1319**3)==(1,0)
assert raw(k,1319**3)==761*1319**2
assert raw(k,q)==12579*p

q=4259**2
assert pell(M,q)==(1,0)
assert (2*raw(k,q)+69)%q==4259*4017
print("Order-37 raw veto, CRT join, and e=73 verified")
