from math import gcd, lcm

Q=103*131*151
P=127*Q
G,D=72*P*P,16*Q*Q
C,U,W=20186395111860173428050,696150,156026934144900
K=C-U*((P+1)//2)
marks=(64,27,103,127,131,151)
L=lcm(*marks)

B=2147483848863464125817541023
T=B*B
assert B%4==3 and gcd(B,15*G*D)==1
m=G*T
H,*hs=[(pow(3,a,m)+pow(5,b,m))%m
       for a,b in ((C,C),(K+U,U),(K,U+W))]
ds=[(H-h)%m for h in hs]
assert all(d%G==0 for d in ds)
d1,d2=[d//G for d in ds]
assert gcd(B,d2-d1)==1
assert tuple(D*32045%m for m in marks)==(16,2,0,73,0,0)
assert tuple(gcd(B,D*32045+d) for d in (d1,d2))==(1,1)

N=10_000_000
q=117825508651
r=1
for t in range(2,N+1):
    r=r*t%T
# M is represented only by its residue here.
M=r*r*L*pow(q,3,T)%T
assert gcd(M,B)==1
inv=pow(M,-1,T)

ys=(2191902321455599167671373147731357418209896084726618242,
    3818460983218514932714408528604120517444019199450774234)
alpha=48*inv%T
assert N<2**24 and L*q**3<2**150 and 2*G*D<2**111
assert 2*(48*N+150+2*B.bit_length())+111<10**9<C

for i,y in enumerate(ys):
    beta=(y-179)*inv%T
    # Literal coordinates use the full M: 2+M*alpha, 179+M*beta.
    u,v=(2+M*alpha)%T,(179+M*beta)%T
    assert (u,v)==(50,y)
    rr=[(D*(u*u+v*v)+d)%T for d in (d1,d2)]
    assert rr[i]==B and gcd(B,rr[1-i])==1
    print(i+1,rr[i],gcd(B,rr[1-i]))
