from math import prod

R = 325711910198085528830610062016471656069548792375596036800256126308953374926215221730060151779947206951341890575036256
M = 1094676699539239024746596407024893750462971190055258714090303594983547356450906265233693200632403762672822004586418400
S = (3,7,11,19,23,31)
A0,A1 = prod(S),3*prod(S)
K = 254*prod(S[1:])

def pell(n,q):
    y,w,a,b = 1,0,39480499,2496966
    while n:
        if n&1:
            y,w = (y*a+250*w*b)%q,(y*b+w*a)%q
        a,b = (a*a+250*b*b)%q,2*a*b%q
        n //= 2
    return y,w

n = R+172*M
assert K==264952226 and R%128==M%128==96
assert pell(32,127)==(0,64) and pell(64,127)==(126,0)
assert pow(10,128,257)==256
assert pell(n,127**2)[0]==0 and pell(M*K,127**2)==(127**2-1,0)
assert pell(n,81)==(1,27) and pell(M,81)==(1,0)
assert [pell(n,p**3)[1]//p**2 for p in S[1:]]==[1,3,2,3,26]
assert all(pell(M*K,p**3)==(1,0) for p in S[1:])

def F(A,d,q):
    # Precision includes the denominators, so integer division is valid.
    y,w = pell(n,q*A*d)
    assert y%d==w%A==0
    return (5*(2*y*w)**2+1-(A*(y//d))**2-(d*(w//A))**2)%q

assert F(1,127,2048)==1792
assert F(A0,1,16)==F(A0,127,16)==8
assert F(A1,127,128)==16
assert all(F(A1,127,p)==1 for p in S+(127,))
for d,vals,chars in [(1,(1563,3948),(2466,1)),
                     (127,(1888,2232),(1,4258))]:
    assert tuple(F(A1,d,p) for p in (2467,4259))==vals
    assert tuple(pow(v,(p-1)//2,p) for v,p in zip(vals,(2467,4259)))==chars

q = 4259**2
assert pell(M,q)==(1,0)
y,w = pell(n,q)
z = 2*y*w
assert (2*(500*z**4+180*z*z)+73)%q==17108403
print("Literal odd-transfer controls and e=73 verified")

from math import isqrt
def profile(x,p):
    v=0
    while x%p==0:
        x//=p; v+=1
    return v,x%p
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

def power(a,b,D,e):
    y,w=1,0
    for _ in range(e):
        y,w=y*a+D*w*b,y*b+w*a
    return y,w
assert power(3,1,10,10)==(39480499,5*2496966)
assert isqrt(250)**2!=250
for b in range(127):
    y,w=pell(R+2*M*b,127**2)
    assert y%127==0
    assert ((-1)**b*(y//127))%127==(51+57*b)%127
for A in (A0,A1):
    for d in (1,127):
        assert (d*d-A*A)%8==0
assert all(pell(M,p*p)==(1,0) for p in (2467,4259))
print("literal complete gate replay and 127 lift affine test verified")
