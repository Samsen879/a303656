from math import gcd, isqrt, lcm

R = 325711910198085528830610062016471656069548792375596036800256126308953374926215221730060151779947206951341890575036256
M = 1094676699539239024746596407024893750462971190055258714090303594983547356450906265233693200632403762672822004586418400
L = 18399856533168990907

def pell(n,m):
    y,w,a,b = 1,0,39480499,2496966
    while n:
        if n&1:
            y,w = (y*a+250*w*b)%m,(y*b+w*a)%m
        a,b = (a*a+250*b*b)%m,2*a*b%m
        n //= 2
    return y,w

def P(k,m):
    return pell(2*(R+M*k),m)

def F(k,c,m):
    z = P(k,m)[1]
    return (c*z*z+3)%m

assert pell(R,81)==(1,27) and pell(M,81)==(1,0)
q,h = 1525331,79*1609
assert q%4==3 and all(q%d for d in range(2,isqrt(q)+1))
assert pell(2*M*h,q)==(1,0)
assert all(pell(2*M*h//p,q)!=(1,0) for p in (79,1609))
assert gcd(L,h)==79 and 111121%79==205%79==47
K = 18160658398237794025414
H = lcm(L,h)
assert K%L==205 and K%h==111121 and gcd(H,q)==1
a,b = pell(2*M*H,q*q)
y,z = P(K,q)
assert a==1 and b%q==0 and 100*z*y*(b//q)%q==1115047
assert F(K,50,q*q)==19790*q
J = -19790*pow(1115047,-1,q)%q
assert J==559528 and F(K+H*J,50,q**3)==1091454*q*q
assert F(K,10,79**3)==F(K+H*J,10,79**3)==23*79**2
m = 4259**2
assert pell(M,m)==(1,0)
z = P(K,m)[1]
assert (2*(500*z**4+180*z*z)+73)%m==17108403
print("New literal +9 obstruction, even lift, and e=73 verified")

def mul(x,y,m):
    a,b=x; c,d=y
    return (a*c+250*b*d)%m,(a*d+b*c)%m
g=pell(2*M,q)
u=P(0,q)
roots=[]
for k in range(h):
    y,z=u
    for c in (10,50):
        if (c*z*z+3)%q==0: roots.append((k,c))
    u=mul(u,g,q)
assert roots==[(94678,50),(111121,50)]
assert 94678%79==36 and H==29605369161868906369363
from fractions import Fraction as Fr
assert Fr(q,1609*(q+1))==Fr(1525331,2454259188)
assert pell(2*M*L,79**3)==(1,0)
assert F(205,10,79**3)==23*79**2
def profile(n,p):
    e=0
    while n%p==0:n//=p;e+=1
    return e,n%p
n=R+M*(K+H*J)
rows=[
 (1,32,2467,144,3041811), (1,34,563,2,158203),
 (1,36,443,106,97903), (1,37,2143,160,4594592),
 (1,40,463,16,214832), (1,41,283,2,13301),
 (2,1,487,216,237656), (2,5,307,72,46971),
 (2,9,163,18,13203), (2,13,331,96,109892),
 (2,17,479,102,114481), (2,25,151,6,2265),
 (2,29,643,12,206403), (2,37,227,23,25651),
 (2,41,467,74,108811), (2,45,787,33,309291),
 (2,49,1051,276,1105652), (2,53,751,6,56325),
 (2,61,431,8,18533), (2,65,359,36,64261),
 (2,73,4259,40,1209556), (2,81,347,20,60031),
 (2,85,211,28,44732), (2,89,587,35,171991)
]
forms={(1,d) for d in (24,27,28,30,31,32,34,36,37,38,39,40,41,42,43,44)}
forms|={(2,e) for e in range(-31,90,4)}
assert len(forms)==47
witnessed=set()
assert 39480499**2-250*2496966**2==1
for c,d,p,r,T in rows:
    assert (n-r)%T==0 and pell(T,p*p)==(1,0)
    assert p%4==3 and all(p%j for j in range(2,isqrt(p)+1))
    y,w=pell(n,p*p)
    z=2*y*w
    v=(c*(500*z**4+180*z*z)+d)%(p*p)
    assert v and v%p==0
    witnessed.add((c,d))
for c,d in forms-witnessed:
    e,u=profile(d,2)
    if u and (d//2**e)%4==3 and e+2<=6:
        assert pell(n,4)[1]%2==0
    else:
        p=next(p for p in (3,7,11,19,23,31) if profile(d,p)[0] in (1,3))
        assert pell(n,p*p)==(1,0)

print("complete tame set and original 47-gate panel independently verified")
