from math import isqrt

R=325711910198085528830610062016471656069548792375596036800256126308953374926215221730060151779947206951341890575036256
M=1094676699539239024746596407024893750462971190055258714090303594983547356450906265233693200632403762672822004586418400
K=18160658398237794025414
I=(1,0)
beta=(39480499,2496966)

def pell(n,q):
    def mul(a,b):
        y,z=a
        u,v=b
        return (y*u+250*z*v)%q,(y*v+z*u)%q
    a,g=I,beta
    while n:
        if n&1:
            a=mul(a,g)
        g=mul(g,g)
        n//=2
    return a

def t(z):
    return 500*z**4+180*z*z

assert beta[0]**2-250*beta[1]**2==1 and beta[1]%2==0
assert pell(R,3)==pell(M,3)==I
assert pell(2*R,16)[0]==1 and pell(2*M,16)[0]==1
p=79
assert pell(2*M,p)==I
Y,Z=pell(2*R,p)
U=Z*pow(3,-1,p)%p
assert (1+30*U*U)%p==0 and (1+150*U*U)%p==p-4
G=45*(p-4)%p
assert G==57 and pow(G,39,p)==p-1

sq={x*x%p for x in range(p)}
for b in range(1,p):
    choices=[x*x%p for x in range(1,p) if (G-b*b*x*x)%p in sq]
    assert {(x+y)%p for x in choices for y in sq} >= set(range(1,p))

for k,a in ((47,8),(K,34)):
    q=p**3
    Y,Z=pell(2*(R+M*k),q)
    U=Z*pow(3,-1,q)%q
    assert (1+30*U*U)%q==a*p*p
    assert (Y*Y-2250*U*U)%q==1
    assert (225*(1+30*U*U)-3*Y*Y-222)%q==0
    assert (45*(1+150*U*U)-3*Y*Y-42)%q==0
assert pow(8,39,p)==1 and pow(34,39,p)==p-1

forms={(1,e) for e in (24,27,28,30,31,32,34,36,37,38,39,40,41,42,43,44)}
forms|={(2,e) for e in range(-31,90,4)}
rows=((1,32,2467),(1,34,563),(1,36,443),(1,37,2143),(1,40,463),(1,41,283),
 (2,1,487),(2,5,307),(2,9,163),(2,13,331),(2,17,479),(2,25,151),
 (2,29,643),(2,37,227),(2,41,467),(2,45,787),(2,49,1051),(2,53,751),
 (2,61,431),(2,65,359),(2,73,4259),(2,81,347),(2,85,211),(2,89,587))
fixed=(3,7,11,19,23,31)
assert all(pell(R,p*p)==pell(M,p*p)==I for p in fixed)

def vp(e,p):
    n=0
    while e%p==0:
        e//=p
        n+=1
    return n

assigned={(c,e) for c,e,_ in rows}
assert len(forms)==47 and assigned<=forms
for c,e,p in rows:
    assert p%4==3 and all(p%d for d in range(2,isqrt(p)+1))
    q=p*p
    assert pell(M,q)==I
    z=pell(2*R,q)[1]
    v=(c*t(z)+e)%q
    assert v and v%p==0
    if e==73:
        assert v==4259*4017
for c,e in forms-assigned:
    n=vp(e,2)
    assert (n<=4 and e//2**n%4==3) or any(vp(e,p) in (1,3) for p in fixed)
print("Matched 79 controls and all 47 negative gates verified")
