from math import gcd

D,H,T = 21,45613,1266
N = H*H-4*D*T*T
a,b = 27333,34624
assert N==1945914265==a*a+b*b and gcd(a,b)==1
r = (-a*pow(b,-1,N)*H*pow(2*T,-1,N))%N
assert r==1622991827 and (r*r+D)%N==0

def shortest(r):
    def dot(u,v):
        return u[0]*v[0]+D*u[1]*v[1]
    u,v = (N,0),(-r%N,1)
    while True:
        if dot(v,v)<dot(u,u):
            u,v = v,u
        A,B = dot(u,u),dot(u,v)
        if 2*abs(B)<=A:
            return u
        t = (2*B+A)//(2*A)
        v = tuple(x-t*y for x,y in zip(v,u))

for t in (r,-r):
    x,y = shortest(t)
    assert x*x+D*y*y==N and y%2==1

Q = N//5
assert N==5*Q and gcd(5,Q)==1
assert Q==353*1102501                # This composite block stays intact.
s = (r+Q*(-2*r*pow(Q,-1,5)%5))%N
assert s==455443268 and (s*s+D)%N==0
assert gcd(r-s,N)==Q and gcd(r+s,N)==5
x,y = shortest(s)
if (x-H)%(2*D):
    x,y = -x,-y
assert (x,y)==(42589,-2508)
S,J = (H-x)//(2*D),y//2
assert (S,J)==(72,-1254) and J*J==S*(H-D*S)-T*T
assert 1+210**2+D*(6**2+6**2)==H and 6*(1+210)==T
assert 44099**2+1092**2==N

R = 325711910198085528830610062016471656069548792375596036800256126308953374926215221730060151779947206951341890575036256
M = 1094676699539239024746596407024893750462971190055258714090303594983547356450906265233693200632403762672822004586418400
q = 4259**2
def pell(e):
    def mul(a,b):
        y,w = a
        z,v = b
        return (y*z+250*w*v)%q,(y*v+w*z)%q
    a,b = (1,0),(39480499,2496966)
    while e:
        if e&1:
            a = mul(a,b)
        b = mul(b,b)
        e //= 2
    return a
assert pell(M)==(1,0)
y,w = pell(R)
Z = 2*y*w%q
assert (2*(500*Z**4+180*Z*Z)+73)%q==4259*4017
print("PASS: wrong ray, composite block recovery, integer back-lift, e=73")
