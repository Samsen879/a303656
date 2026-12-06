from fractions import Fraction as Q
from math import gcd, isqrt, lcm, prod

R = 325711910198085528830610062016471656069548792375596036800256126308953374926215221730060151779947206951341890575036256
M = 1094676699539239024746596407024893750462971190055258714090303594983547356450906265233693200632403762672822004586418400

def pell(n,m):
    y,z,a,b = 1,0,39480499,2496966
    while n:
        if n&1:
            y,z = (y*a+250*z*b)%m,(y*b+z*a)%m
        a,b = (a*a+250*b*b)%m,2*a*b%m
        n //= 2
    return y,z

def point(k,m):
    return pell(2*(R+M*k),m)

def F(k,s,m):
    z = point(k,m)[1]
    return (5*z*z+s*z+1)%m

rows = {
    1423:(89,[(21,1,480,26,1112),(59,-1,943,358,1292)]),
    491:(41,[(1,-1,24,236,258),(33,1,467,200,304)]),
    2671:(89,[(22,1,1781,1767,2357),(58,-1,890,2137,509)]),
}
for p,(h,branches) in rows.items():
    assert p%4==3
    assert all(x%d for x in (p,h) for d in range(2,isqrt(x)+1))
    assert pell(2*M,p)!=(1,0) and pell(2*M*h,p)==(1,0)
    a,b = pell(2*M*h,p*p)
    assert a==1 and b and b%p==0
    assert {(r,s) for r in range(h) for s in (1,-1) if not F(r,s,p)} == {
        (r,s) for r,s,_,_,_ in branches}
    for r,s,c,d0,d1 in branches:
        y,z = point(r,p)
        assert (10*z+s)*(b//p)*y%p==c!=0
        j = 0
        for i,d in enumerate((d0,d1)):
            m = p**(i+2)
            v = F(r+h*j,s,m)
            assert v%(m//p)==0 and (v//(m//p)+c*d)%p==0
            j += d*p**i
            assert F(r+h*j,s,m)==0

H = lcm(*(h for h,_ in rows.values()))
assert gcd(H,prod(rows))==1
roots = {p:{r for r,_,_,_,_ in rr} for p,(_,rr) in rows.items()}
assert roots[1423].isdisjoint(roots[2671])
def weight(k,ps):
    return prod(Q(1,p+1) for p in ps if k%rows[p][0] in roots[p])

assert sum(weight(k,(1423,491)) for k in range(21,H,89))/41==Q(9595,14362464)
assert sum(weight(k,rows) for k in range(H))/H==Q(4040732755,4447277134)
m = 4259**2
assert pell(M,m)==(1,0)
z = point(0,m)[1]
assert (2*(500*z**4+180*z*z)+73)%m==17108403
print("All-depth lift data, both densities, and e=73 verified")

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

print("full original 47-gate panel verified")
