from fractions import Fraction as Q
from math import isqrt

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

def f(Y,a):
    return -a**4+4*(Y*Y+44)*a*a-7100

Y,m,l,n=15,8,6,5
assert m*m+l*l==4*n*n
a=Q(m*Y,n)
assert f(Y,a)==530**2
assert (Y*Y+44-a*a/2)**2+265**2==(Y*Y+44)**2-1775
assert f(Y,2*Y)==704*Y*Y-7100 and 7100%704
B=Q(88*m*n*n,l)
H=m*l*Y*Y+B
assert H*H-(n*n*530)**2==B*B+7100*n**4
assert Y*Y <= Q(7100*n**4,m)+Q(7744*m*n**4,l*l)
assert 3550+3872==7422

Y=20001
P=(Y*Y+44)**2-1775
assert P==125*(34931259**2+7750061**2)
assert P%11**2==0 and P%11**3
assert pow(2*(Y*Y+44)%11,5,11)==10
Z2=(Y*Y-1)//250
assert (Y*Y-1)%250==0 and isqrt(Z2)**2!=Z2

q=4259**2
assert pell(M,q)==(1,0)
for k in (0,52,660370):
    z=pell(2*(R+M*k),q)[1]
    assert (2*(500*z**4+180*z*z)+73)%q==4259*4017
print("Pythagorean chart and raw-norm/chart separation verified")
