from math import gcd, isqrt, prod

R = 325711910198085528830610062016471656069548792375596036800256126308953374926215221730060151779947206951341890575036256
M = 1094676699539239024746596407024893750462971190055258714090303594983547356450906265233693200632403762672822004586418400
beta = (39480499,2496966)

def prime(p):
    return p>1 and all(p%d for d in range(2,isqrt(p)+1))

def mul(u,v,m):
    x,y=u
    a,b=v
    return (x*a+250*y*b)%m,(x*b+y*a)%m

def pell(e,m):
    a,b=(1,0),beta
    while e:
        if e&1:
            a=mul(a,b,m)
        b=mul(b,b,m)
        e//=2
    return a

def factors(z,m):
    return (10*z*z+3)%m,(50*z*z+3)%m

def val(u,p):
    assert u
    n=0
    while u%p==0:
        u//=p
        n+=1
    return n,u

def chi(u,p):
    assert u%p
    return int(pow(u%p,(p-1)//2,p)==p-1)

assert beta[0]**2-250*beta[1]**2==1
assert ((-180)**2-16400,(-176)**2-16400)==(2**7*5**3,16*911)
assert 58**2-4==2**5*3*5*7
assert 298**2-4==2**5*3*5**2*37
assert all(prime(p) for p in (101,113,7177,911))
assert (M%101,M%113,M%7177)==(85,0,4459)
for S in ((2,5,41,911),(2,3,5,37),(2,3,5,7)):
    assert gcd(M*prod(S)*113,101*7177)==1

p=145681
q=p*p
s=54180
d=607
assert prime(p) and p%40==1 and prime(d) and p-1==240*d
assert (s*s-250)%p==0 and gcd(4*M,p-1)==240
sp=(s+p*((250-s*s)//p)*pow(2*s,-1,p))%q
assert sp==256598421 and sp*sp%q==250
be=(beta[0]+beta[1]*sp)%q
W0,g=pow(be,4*R,q),pow(be,4*M,q)
assert (W0,g)==(14905458440,15925537641)
assert g%p!=1 and pow(g,d,p)==1
assert pow(g,d,q)==15609427789 and pow(g,d*p,q)==1

hits=[]
w=W0%p
for k in range(d):
    x=(w+pow(w,-1,p))%p
    if x in (-298%p,-58%p):
        y,v=pell(R+M*k,q)
        b1,b2=factors(2*y*v,q)
        hits.append((k,x-p,b1,b2))
    w=w*(g%p)%p
assert hits==[(186,-298,6986715079,13710621622),
              (455,-298,12643799671,20773090821)]
assert [v[2]//p for v in hits]==[47959,86791]
assert all(v[2]%p==0 and v[2] and v[3]%p for v in hits)
assert (chi(p,5),chi(p,7177))==(0,1)

rows=((3,5),(113,12),(5,6),(101,12),(7177,7))
def column(a,b):
    out=0
    for i,(l,mask) in enumerate(rows):
        va,ua=val(a,l)
        vb,ub=val(b,l)
        bits=(va%2)+2*chi(ua,l)+4*(vb%2)+8*chi(ub,l)
        out|=(bin(bits&mask).count("1")%2)<<i
    return out+32*((val(a,5)[0]+val(a,29)[0])%2)

assert column(p,1)==16 and column(5,1)==48 and 16^48==32

p=269
assert prime(p) and (121**2-250*97**2)%p==1
assert factors(2*121*97,p)[1]==0
assert (chi(p,5),chi(p,7177))==(0,1)
assert pell(M,p)==(1,0) and pell(R,p)==(134,249)
assert all(factors(2*134*249,p))

p=4259
q=p*p
assert prime(p) and p%4==3 and pell(M,q)==(1,0)
y,w=pell(R,q)
z=2*y*w%q
assert (2*(500*z**4+180*z*z)+73)%q==p*4017
print("PASS: actual column 16, absent-orbit control, e=73",hits)
