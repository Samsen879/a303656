from math import isqrt

R = 325711910198085528830610062016471656069548792375596036800256126308953374926215221730060151779947206951341890575036256
M = 1094676699539239024746596407024893750462971190055258714090303594983547356450906265233693200632403762672822004586418400

def mul(a,b,m):
    y,z = a
    u,v = b
    return (y*u+250*z*v)%m,(y*v+z*u)%m

def power(a,n,m):
    b = (1,0)
    while n:
        if n&1:
            b = mul(b,a,m)
        a = mul(a,a,m)
        n //= 2
    return b

def P(k,m):
    return power((39480499,2496966),2*(R+M*k),m)

def F(k,s,m):
    z = P(k,m)[1]
    return (5*z*z+s*z+1)%m

p,q,h = 1423,475283,167*1423
assert all(x%d for x in (p,q,167) for d in range(2,isqrt(x)+1))
assert q-1==2*h and pow(250,(q-1)//2,q)==1
G = power((39480499,2496966),2*M,q)
assert power(G,h,q)==(1,0)
assert all(power(G,h//d,q)!=(1,0) for d in (p,167))
A = P(0,q)
Ai = (A[0],-A[1]%q)
c = pow(-19%q,(q+1)//4,q)
assert c*c%q==-19%q
roots = set()
for s in (1,-1):
    for v in (c,-c):
        z = (v-s)*pow(10,-1,q)%q
        u = (1+250*z*z)%q
        y = pow(u,(q+1)//4,q)
        if y*y%q==u:
            for yy in {y,-y%q}:
                if power(mul(Ai,(yy,z),q),h,q)==(1,0):
                    roots.add((yy,z,s))
assert roots=={(*P(59607,q),1),(*P(88489,q),-1)}
assert [r%p for r in (59607,88489)]==[1264,263]
assert 2335%p==912
assert F(1010171,1,p*p)==1083*p and F(1010171,1,q*q)==29949*q
assert F(2335,1,p**3)==1288*p**2
assert F(140833799,1,p**4)==1191*p**3
z = P(0,4259**2)[1]
assert power((39480499,2496966),M,4259**2)==(1,0)
assert (2*(500*z**4+180*z*z)+73)%4259**2==17108403
print("Native pinned mismatch, parity controls, and e=73 verified")

z0,z1=power((39480499,2496966),2*M*h,q*q)
assert z0==1 and z1%q==0 and z1
for k0,s,slope in ((59607,1,240434),(88489,-1,234849)):
    y,z=P(k0,q)
    assert (10*z+s)*y*(z1//q)%q==slope
    assert (F(k0+h,s,q*q)-F(k0,s,q*q))%(q*q)==q*slope
def pell(n,m):
    return power((39480499,2496966),n,m)
def profile(n,p):
    e=0
    while n%p==0:n//=p;e+=1
    return e,n%p
n=R+1010171*M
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

print("full frozen 47-gate panel and exact unit slopes verified")
