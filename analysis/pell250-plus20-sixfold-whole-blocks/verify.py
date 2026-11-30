from math import prod

R = 325711910198085528830610062016471656069548792375596036800256126308953374926215221730060151779947206951341890575036256
M = 1094676699539239024746596407024893750462971190055258714090303594983547356450906265233693200632403762672822004586418400

def pell(n,p):
    y,w,a,b = 1,0,39480499,2496966
    while n:
        if n&1:
            y,w = (y*a+250*w*b)%p,(y*b+w*a)%p
        a,b = (a*a+250*b*b)%p,2*a*b%p
        n //= 2
    return y,w

def take(xs,m):
    return prod(x for j,x in enumerate(xs) if m>>j&1)

def H(a,b,A,d):
    w = (a,2*a-1,4*a*a-3)
    y = (2*a*a-1,16*a**4-16*a*a+1)
    u = take(w,A)*take(y,d^3)
    v = 2*b*(2*a+1)*take(w,A^7)*take(y,d)
    return 20*u*u*v*v+1-u*u-v*v

def square_profile(c,p):
    v = 0
    while c%p == 0:
        c //= p
        v += 1
    assert v<4
    return v%2==0 and pow(c,(p-1)//2,p)==1

assert R%6==M%6==0
for p,ab in [(5,(1,4)),(49,(1,0)),(81,(1,72)),(283,(127,88))]:
    assert pell(R//6,p)==ab and pell(M//6,p)==(1,0)
out = []
for A in range(8):
    for d in range(4):
        q = take((),0)-1
        q += sum(v for i,v in enumerate((1,2,8)) if A>>i&1)
        q -= sum(v for i,v in enumerate((4,32)) if d>>i&1)
        c = -250*q-8316
        assert c
        if all(square_profile(c,p) for p in (3,7)):
            r = H(127,88,A,d)%283
            assert pow(r,141,283)==282
            out.append((A,d,r))
assert out==[(1,2,242),(2,0,184),(2,3,8),(4,0,239),(7,0,184)]
for p,e,c,r in [(283,41,1,48676),(4259,73,2,17108403)]:
    mod = p*p
    assert pell(M,mod)==(1,0)
    y,w = pell(R,mod)
    z = 2*y*w
    assert (c*(500*z**4+180*z*z)+e)%mod==r
print("Five local passes, all blocked at 283; e=73 verified")

from math import isqrt
def profile(n,p):
    v=0
    while n%p==0:n//=p;v+=1
    return v,n%p
n=R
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

for p in (243,16807):
    a,b=pell(R//6,p)
    assert H(a,b,4,0)%p==({243:81,16807:2401}[p])
a,b=pell(R//6,49)
for A in range(8):
    for d in range(4):
        ws=(a,2*a-1,4*a*a-3)
        ys=(2*a*a-1,16*a**4-16*a*a+1)
        u=2*(2*a+1)*take(ws,A)*take(ys,d^3);v=b*take(ws,A^7)*take(ys,d)
        assert (u%49,v%49,(20*u*u*v*v+1-u*u-v*v)%49)==(6,0,14)
for m in range(1,7):
    B=10**(50*m)
    a,b=pell(m,B); y,w=pell(6*m,B)
    assert y==(2*a*a-1)*(16*a**4-16*a*a+1)
    assert w==2*a*b*(2*a-1)*(4*a*a-3)*(2*a+1)
for z in range(5):
    assert (20*z*z+4)**2+(10*z*z+1)**2==500*z**4+180*z*z+17
print("all frozen gates, factorization, and sharp moving controls verified")
