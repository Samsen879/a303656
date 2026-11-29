R = 325711910198085528830610062016471656069548792375596036800256126308953374926215221730060151779947206951341890575036256
M = 1094676699539239024746596407024893750462971190055258714090303594983547356450906265233693200632403762672822004586418400

def pell(n,q):
    y,w,a,b = 1,0,39480499,2496966
    while n:
        if n&1:
            y,w = (y*a+250*w*b)%q,(y*b+w*a)%q
        a,b = (a*a+250*b*b)%q,2*a*b%q
        n //= 2
    return y,w

def profile(x,p):
    v = 0
    while x%p == 0:
        v += 1
        x //= p
    return v,x%p

assert pell(R,81)==(1,27) and pell(M,81)==(1,0)
assert pell(R,49)==pell(M,49)==(1,0)
assert profile(R,2)[0]==profile(M,2)[0]==5
ok = []
for j in range(1,106):
    v,u = profile(1-4**j,3)
    assert v<7
    if v%2 or u!=1:
        continue
    v,u = profile(1-4**j,7)
    assert v<4
    if v%2==0 and u in (1,2,4):
        ok.append(j)
assert ok==[105]

K = 2**99
k = (-(R//32)*pow(M//32,-1,K))%K
assert k==97609437682704055324309562771
n = R+M*(k+K)
assert pell(n,2**106)[1]==2**105
for p,expected in [(3,9),(7,196)]:
    q = p**3
    y,w = pell(n,q)
    d = pow(2,105,q)
    assert (5*(2*y*w)**2+1-(d*y)**2-(w*pow(d,-1,q))**2)%q==expected
q = 4259**2
y,w = pell(n,q)
z = 2*y*w
assert (2*(500*z**4+180*z*z)+73)%q==17108403
print("cutoff 105, literal local passes, and e=73 verified")

from math import isqrt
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
assert 3*306==1836//2
for e in (-1,1):
    assert 4094**2+(3+e*306)**2==5*1836**2+1+e*1836
def coord(N):
    return {z for z in range(isqrt(N)+1) if isqrt(N-z*z)**2==N-z*z}
assert coord(733)=={2,27} and coord(709)=={15,22}
print("all literal negative gates and both off-orbit controls verified")
