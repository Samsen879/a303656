from fractions import Fraction
from math import isqrt

R=325711910198085528830610062016471656069548792375596036800256126308953374926215221730060151779947206951341890575036256
M=1094676699539239024746596407024893750462971190055258714090303594983547356450906265233693200632403762672822004586418400
I=(1,0)

def pell(n,q):
    def mul(a,b):
        y,z=a
        u,v=b
        return (y*u+250*z*v)%q,(y*v+z*u)%q
    a,g=I,(39480499,2496966)
    while n:
        if n&1:
            a=mul(a,g)
        g=mul(g,g)
        n//=2
    return a

def T(k,q):
    z=pell(2*(R+M*k),q)[1]
    return (500*z**4+180*z*z)%q

ys=[]
for y in range(-1,4):
    n=y*y-1
    if abs(5-4*y)<=9 and n>=0 and n%10==0 and isqrt(n//10)**2==n//10:
        ys.append(y)
assert ys==[-1,1]

def f(u):
    return Fraction(u*(u-2),1-2*u)

assert f(-1)==f(1)==1
assert 10==1**2+3**2  # tau=1 is a positive control outside protection

p=302851
assert p%4==3 and all(p%d for d in range(2,isqrt(p)+1))
assert (T(0,p*p)+10)%(p*p)==169568*p
assert pell(2*M*6883,p)==I
assert pell(2*(R+6721*M),p)==I and (T(6721,p)+10)%p==10

q=4259**2
assert pell(M,q)==I
for k in (0,6721):
    assert (2*T(k,q)+73)%q==4017*4259
print("one integral image per translate; native veto, escape, and e=73 verified")
