from fractions import Fraction as Q
from math import isqrt

R = 325711910198085528830610062016471656069548792375596036800256126308953374926215221730060151779947206951341890575036256
M = 1094676699539239024746596407024893750462971190055258714090303594983547356450906265233693200632403762672822004586418400

def power(n,q):
    def mul(U,V):
        y,w = U
        Y,W = V
        return (y*Y+250*w*W)%q,(y*W+w*Y)%q
    a,b = (1,0),(39480499,2496966)
    while n:
        if n&1:
            a = mul(a,b)
        b = mul(b,b)
        n //= 2
    return a

assert 39480499**2-250*2496966**2==1
assert power(R,84)==power(M,84)==(1,0)
for D,b,C in ((555,2,30),(21,10,150)):
    assert 2250-b*b*D==C and 250-Q(b*b*D,9)==Q(C,9)

for p,D,b,r0,t in ((79,555,2,9,63),
                   (10374487,21,10,8167512,7675092)):
    assert p%4==3 and all(p%i for i in range(2,isqrt(p)+1))
    q = p*p
    y,w = power(R+M*76330,q)
    H = (y*y+250*w*w)%q
    u = 2*y*w*pow(3,-1,q)%q
    assert (r0*r0-D)%p==0
    r = r0+p*((D-r0*r0)//p*pow(2*r0,-1,p)%p)
    assert (r*r-D)%q==0
    assert (H+b*u*r)%q==p*t and 0<t<p
    assert (H-b*u*r)%p!=0

q = 4259**2
assert power(M,q)==(1,0)
y,w = power(R,q)
Z = 2*y*w%q
assert (2*(500*Z**4+180*Z*Z)+73)%q==4259*4017

H,u = 19,Q(2,5)
assert H*H-2250*u*u==1
for D,b,C,j,k,l,m,h,answer in (
    (555,2,30,10,1,210,8,65,(Q(-139,65),Q(-72,65))),
    (21,10,150,3,1,5,1,2,(Q(-4),Q(-3)))):
    assert Q(j*j+l*l+D*(k*k+m*m),h*h)==H
    assert Q(2*(j*k+l*m),h*h)==b*u
    X = Q(j*j-D*k*k-l*l+D*m*m,h*h)
    Y = Q(2*(j*l-D*k*m),h*h)
    assert (X,Y)==answer and X*X+Y*Y==1+C*u*u
assert Q(1,3)*(19-21*Q(1,3))-(5*u)**2==0
assert Q(204,13)**2+Q(423,13)**2==1305==36**2+3**2
print("PASS: conjugate back-lifts, literal double failure, e=73")
