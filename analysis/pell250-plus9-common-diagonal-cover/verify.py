R = 325711910198085528830610062016471656069548792375596036800256126308953374926215221730060151779947206951341890575036256
M = 1094676699539239024746596407024893750462971190055258714090303594983547356450906265233693200632403762672822004586418400
K = 18160658398237794025414
r_coeff = 506357813880467874188077253645904019464622396919690441561430013279087688970

def pell(n,m):
    y,w,a,b = 1,0,39480499,2496966
    while n:
        if n&1:
            y,w = (y*a+250*w*b)%m,(y*b+w*a)%m
        a,b = (a*a+250*b*b)%m,2*a*b%m
        n //= 2
    return y,w

def U(k,m):
    return pell(2*(R+M*k),m)[1]*pow(3,-1,m)%m

p,q = 79,1525331
assert pell(2*M,p)==(1,0) and U(0,p)==34
assert (1+30*U(0,p)**2)%p==0
assert pow(120,39,p)==78 and pow(-4*pow(5,-1,p)%p,39,p)==78

D = 30*(1+r_coeff*r_coeff)
u = U(K,p**3)
assert (1+D*u*u)%p**3==25*p*p
assert pow((1+D*U(K,q)**2)%q,(q-1)//2,q)==1
assert (1+150*U(K,q*q)**2)%(q*q)==19790*q*pow(3,-1,q*q)%(q*q)

m = 4259**2
assert pell(M,m)==(1,0)
z = 3*U(K,m)%m
assert (2*(500*z**4+180*z*z)+73)%m==17108403
print("Common-cover obstruction, independent local control, and e=73 verified")

from math import isqrt
def profile(n,p):
    e=0
    while n%p==0:n//=p;e+=1
    return e,n%p
n=R+M*K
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

assert r_coeff%(79**2)==(-237)%(79**2) and r_coeff%q==0
assert (1+D*U(K,8)**2)%8==1
assert D%3==D%5==0
for p in ({p for _,_,p,_,_ in rows}|{7,11,19,23,31})-{79,3,5}:
    val=(1+D*U(K,p)**2)%p
    assert pow(val,(p-1)//2,p)==1,(p,val)
assert 9801**2-29*1820**2==1
assert 9801**2+1820**2==1+30*1820**2
assert 9801**2+(11*1820)**2==1+150*1820**2
print("all original negative gates and first-factor local square controls checked")
