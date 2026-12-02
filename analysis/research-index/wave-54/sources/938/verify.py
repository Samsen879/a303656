from math import gcd, isqrt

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

def G(x):
    return x*x+356*x+19284

def square(x):
    return isqrt(x)**2==x

def prime(p):
    return p>1 and all(p%d for d in range(2,isqrt(p)+1))

assert 356**2-4*19284==1600*31
assert G(-2)==144*129 and G(2)==10000*2
assert all(not square(d*n) for d in (1,10) for n in (129,2,258))
for z in range(3):  # Both sides have degree two in z².
    s=4*(1+250*z*z)-2
    assert G(s)==2000*(500*z**4+180*z*z+10)

p,d=302851,151426
assert prime(p) and p%4==3 and d==2*11*6883 and prime(6883)
assert pell(2*d,p)==I
assert all(pell(2*(d//r),p)!=I for r in (2,11,6883))
assert gcd(M,d)==22 and R%22==0
assert (-R//22*pow(M//22,-1,d//22))%(d//22)==6721
assert (T(0,p*p)+10)%(p*p)==169568*p
assert pell(2*(R+M*6721),p)==I and (T(6721,p)+10)%p==10

q=4259**2
assert pell(M,q)==I
assert (2*T(0,q)+73)%q==(2*T(6721,q)+73)%q==4017*4259
print("monomial obstruction data, native veto, escape, and e=73 verified")
