from itertools import combinations
from math import isqrt, prod

R=325711910198085528830610062016471656069548792375596036800256126308953374926215221730060151779947206951341890575036256
M=1094676699539239024746596407024893750462971190055258714090303594983547356450906265233693200632403762672822004586418400
beta=(39480499,2496966)

def pell(n,q):
    def mul(a,b):
        y,z=a
        u,v=b
        return (y*u+250*z*v)%q,(y*v+z*u)%q
    a,g=(1,0),beta
    while n:
        if n&1:
            a=mul(a,g)
        g=mul(g,g)
        n//=2
    return a

p=79
q=p**3
assert pell(2*M*p*p,q)==(1,0)
Y,Z=pell(2*(R+47*M),q)
assert (Y,Z)==(342327,389572)
u=Z*pow(3,-1,q)%q
assert (1+30*u*u)%q==8*p*p
assert 225*8%p==(4**2+58**2)%p==62
assert 45*(1+150*u*u)%p==(8**2+54**2)%p==57
assert 58%p and 54%p

assert pell(2*R,16)==pell(2*M,16)==(1,0)
assert (225%8,45%8)==(1,5)
assert (45-4*225*pow(p,-2,8))%8==1

classes=(10,-74,-3)
for j in range(4):
    for subset in combinations(classes,j):
        z=-prod(subset)
        assert z<0 or isqrt(z)**2!=z
assert 1-149**2!=0                 # no repeated root of S^4+298*S^2+1
assert (-74)-25*(-3)==1
assert 222*4+6==894
assert 25*(4+4+3+894+3)==22700
assert beta[0]>2**25 and 35+6*R < 50*R

q=4259**2
assert pell(M,q)==(1,0)
z=pell(2*(R+47*M),q)[1]
assert (2*(500*z**4+180*z*z)+73)%q==4259*4017
print("Local lifts, residue-field obstruction, height bound, and e=73 verified")
