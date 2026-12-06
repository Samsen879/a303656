from fractions import Fraction as Q
from math import isqrt

u = 1820
assert 9801**2 == 1 + 29*u*u
assert 50699**2 == 1 + Q(76047,98)*u*u
assert Q(76047,98) == 150*(1 + Q(143,70)**2)
assert 1 + 30*u*u == 9801**2 + 1820**2
assert 1 + 150*u*u == 9801**2 + 20020**2
n = 1 + 2250*u*u
assert isqrt(n)**2 != n
assert (25*30*750,25*(30+750),25) == (750**2,2*750*13,13**2-144)
assert 2*763-1 > 144

R=325711910198085528830610062016471656069548792375596036800256126308953374926215221730060151779947206951341890575036256
M=1094676699539239024746596407024893750462971190055258714090303594983547356450906265233693200632403762672822004586418400
K=18160658398237794025414

def Z(m):
    def mul(a,b):
        y,w=a
        x,z=b
        return (y*x+250*w*z)%m,(y*z+w*x)%m
    a,b,n=(1,0),(39480499,2496966),2*(R+M*K)
    while n:
        if n&1:
            a=mul(a,b)
        b=mul(b,b)
        n//=2
    return a[1]

q=1525331
assert q%4==3 and all(q%d for d in range(2,isqrt(q)+1))
z=Z(q*q)
assert (1+150*(z*pow(3,-1,q*q))**2)%(q*q)==q*(19790*pow(3,-1,q)%q)
p=4259
z=Z(p*p)
assert (2*(500*z**4+180*z*z)+73)%(p*p)==p*4017
print("unequal positive control, effective exclusion, frozen negative and e=73: PASS")

