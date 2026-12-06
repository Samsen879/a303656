from math import gcd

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

def P(k,q):
    return pell(2*(R+M*k),q)

def F(k,s,q):
    z = P(k,q)[1]
    return (5*z*z+s*z+1)%q

for p,h,rows in [
    (1423,89,[(21,1,327,480,2335),(59,-1,1080,943,31921)]),
    (491,41,[(1,-1,228,24,9677),(33,1,381,467,8233)])
]:
    assert pell(2*M,p)!=(1,0) and pell(2*M*h,p)==(1,0)
    a,b = pell(2*M*h,p*p)
    assert a==1 and b%p==0 and b!=0
    assert pell(2*M*h*p,p*p)==(1,0)
    assert pell(2*M*h*p*p,p**3)==(1,0)
    assert [(r,s) for r in range(h) for s in (1,-1) if F(r,s,p)==0] == [
        (r,s) for r,s,_,_,_ in rows]
    for r,s,u,v,miss in rows:
        y,z = P(r,p)
        assert F(r,s,p*p)==p*u
        assert (10*z+s)*(b//p)*y%p==v
        assert miss==r+h*(-u*pow(v,-1,p)%p)

a,b = 89*1423,41*491
assert gcd(a,b)==1 and a*b==2549530757
assert (1422*b,2*490,b-2*490)==(28626282,980,19151)
k = 345115410
assert (k%a,k%b)==(2335,9677)
assert F(k,1,1423**3)==128*1423**2
assert F(k,-1,491**3)==165*491**2
q = 4259**2
assert pell(M,q)==(1,0)
z = P(k,q)[1]
assert (2*(500*z**4+180*z*z)+73)%q==17108403
print("Direct cover, exact even-valuation survivor, and e=73 verified")

from math import isqrt
def profile(n,p):
    v=0
    while n%p==0:n//=p;v+=1
    return v,n%p
n=R+M*k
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

for p in (19,491,1423,2411):
    assert p%4==3 and all(p%d for d in range(2,isqrt(p)+1))
assert P(0,19)[1]==0 and pell(2*M,19)==(1,0)
assert P(0,2411)==(254,1296) and pell(2*M,2411)==(1,0)
assert all(F(0,s,p)!=0 for p in (19,2411) for s in (1,-1))
assert a*b//89==28646413 and 1422*980==1393560
assert (a*1423)*(b*491)==1781339293200601
print("full preserved gate panel and derivative stationary controls verified")
