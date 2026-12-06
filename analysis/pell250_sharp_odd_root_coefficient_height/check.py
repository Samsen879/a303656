from math import gcd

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

def point(k,q):
    return pell(2*(R+M*k),q)

def raw(k,q):
    z=point(k,q)[1]
    return (500*z**4+180*z*z+2)%q

C=(1+2+4+8)*7*(1+10+100+1000)*31
assert C==3616305
assert 42**2<25*71<43**2 and 10*88<30**2 and 30<6**2
assert 161==7*23 and 100*250==10*50**2

p,k=73,23
w=p*p
assert raw(k,p**3)==31*w
Y,Z=point(k,w)
T=50*Z%w
assert (T*T-10*(Y*Y-1))%w==0
r=4553
assert (r*r+1)%w==0
v=[pow(Y,i,w)*pow(T,j,w)%w for j in range(2) for i in range(4)]

weights=v+[-r*x for x in v]
seen={}
for mask in range(1<<16):
    s=sum(c for i,c in enumerate(weights) if mask>>i&1)%w
    if s not in seen:
        seen[s]=mask
        continue
    old=seen[s]
    c=[(mask>>i&1)-(old>>i&1) for i in range(16)]
    B=sum(a*x for a,x in zip(c[8:],v))%w
    if gcd(B,w)==1:
        break
else:
    raise AssertionError("no unit-denominator control")

assert c[:8]==[0,0,0,-1,-1,-1,1,-1]
assert c[8:]==[-1,1,0,0,0,0,0,0]
A=sum(a*x for a,x in zip(c[:8],v))%w
assert (A,B)==(3515,4521) and A*pow(B,-1,w)%w==4553

q=4259**2
assert pell(2*M,q)==(1,0)
assert (2*raw(k,q)+69)%q==4259*4017
print("Height-one compression of the partial 73^2 block verified")
