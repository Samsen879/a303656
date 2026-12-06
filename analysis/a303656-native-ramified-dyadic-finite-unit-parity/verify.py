from math import lcm

def sig(x):
    v=(x & -x).bit_length()-1
    return v,(x>>v)%4

H,h1,h2=[3**a+5**10 for a in (14,6,0)]
A,B=H-h1+4,H-h2+4
assert (H,h1,h2)==(14548594,9766354,9765626)
assert (A,B)==(4782244,4782972)
assert sig(A)[0]==sig(B)[0]==2 and sig(B-A)==(3,3)
assert (-B//4)%8==1 and (4+B)%64==0
for u,want in ((50,((3,1),(6,1))),
               (2,((3,1),(7,3))),
               (322,((3,1),(7,1)))):
    n=H+u*u+4
    assert u%16==2 and H<n<=2*H
    assert (sig(n-h1),sig(n-h2))==want
    print(u,n,want)
n=H+322**2+4
assert n-h1==902**2+2018**2 and n-h2==216**2+2200**2
assert 322%64==2 and 322%128!=2

Q=103*131*151
P=127*Q
G,D=72*P*P,16*Q*Q
C,U,W=20186395111860173428050,696150,156026934144900
K=C-U*((P+1)//2)
m=64*G
H,*hs=[(pow(3,a,m)+pow(5,b,m))%m
       for a,b in ((C,C),(K+U,U),(K,U+W))]
ds=[(H-h)%m for h in hs]
assert all(d%G==0 for d in ds)
assert tuple((D*32045+d//G)%64 for d in ds)==(20,9)
L=lcm(64,27,103,127,131,151)
assert (D*L)%2**10==0 and L%64==0
