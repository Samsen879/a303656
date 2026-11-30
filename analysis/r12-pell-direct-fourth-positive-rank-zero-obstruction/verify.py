from math import isqrt

def screen(a,b,ps,signed,mods):
    ds=[1]
    for p in ps:
        ds += [p*d for d in ds]
    if signed:
        ds += [-d for d in ds]
    assert all(b%d==0 for d in ds)
    out=[]
    for q in mods:
        sq={x*x%q for x in range(q)}
        ds=[d for d in ds if any(
            v in sq for r in range(q) for v in
            ((d*r**4+a*r*r+b//d)%q, ((b//d)*r**4+a*r*r+d)%q)
        )]
        out.append(set(ds))
    return out

assert screen(75,900,(2,3,5),True,(16,27)) == [
    {-15,-3,1,5},{-15,1}]
assert screen(-150,2025,(3,5),False,(81,125)) == [
    {1,5,15},{1,15}]
assert screen(345,-1125,(3,5),True,(27,125)) == [
    {-15,-5,1,3},{-5,1,3}]
assert screen(-690,123525,(3,5,61),False,(16,243)) == [
    {1,5,61,305},{1,61}]

def count(a,b,p):
    assert b%p and (a*a-4*b)%p
    s={z*z%p for z in range(1,p)}
    vals=(x*(x*x+a*x+b)%p for x in range(p))
    return 1+sum((v==0)+2*(v in s) for v in vals)

assert [count(75,900,p) for p in (7,13)]==[8,12]
assert [count(345,-1125,p) for p in (7,11)]==[4,10]
print("both rank-zero and torsion certificates verified")

R=65396421571633785192988665795799908976761183832315208965600461190487137424689259487378897397395758565835217697830340
M=773907807641020057780009262531832291005138444959113164889440712048735469690575180412179232966502654800735695276005814074240

def pell(n,q):
    def mul(a,b):
        y,w=a
        x,z=b
        return (y*x+29*w*z)%q,(y*z+w*x)%q
    a,b=(1,0),(9801,1820)
    while n:
        if n&1:
            a=mul(a,b)
        b=mul(b,b)
        n//=2
    return a

def t(z):
    return 500*z**4+180*z*z

def T(n,q):
    return t(3*pell(n,q)[1])%q

def prime(p):
    return p>1 and all(p%i for i in range(2,isqrt(p)+1))

assert 9801**2-29*1820**2==1 and 1820%4==0
t0=t(5460)
assert 640162002**2+185898800**2==t0+4
assert 251872962**2+617191837**2==t0+13
assert 430672944**2+508808970**2==t0+36
assert (2*t0+73)%4259**2==8362993

for p in (23,43,59):
    assert pell(R,p)==pell(M,p)==(1,0)
for h,p,v in ((1,31,27),(20,47,3)):
    assert prime(p) and p%4==3 and pell(M,p*p)==(1,0)
    assert (T(R,p*p)+h)%(p*p)==p*v

forms={(1,h) for h in (24,27,28,30,31,32,34,36,37,38,39,40,41,42,43,44)}
forms|={(2,h) for h in range(-31,90,4)}
rows=(
 (2,73,4259),(1,34,1907),(2,53,227),(2,9,587),(1,36,719),
 (2,-19,19),(1,37,107),(2,85,1019),(2,37,83),(1,40,439),
 (2,41,431),(2,45,2467),(2,1,179),(2,13,1523),(2,89,383),
 (2,5,1123),(2,-23,23),(2,29,127),(2,49,347),(1,32,31),
 (2,-31,1447),(2,17,1399),(2,25,751),(2,61,103),
 (2,65,223),(2,81,2459),(1,41,419))
assert len(forms)==47 and len(rows)==27
for c,h,p in rows:
    q=p*p
    a=(c*T(R,q)+h)%q
    assert prime(p) and p%4==3 and a and a%p==0
    assert pell(M,q)==(1,0)
    if (c,h)==(2,73):
        assert a==4259*4017

def vp(n,p):
    e=0
    while n%p==0:
        n//=p
        e+=1
    return e

# W 是 4 的倍数且 Z=3W，所以 64|t、3^4|t。
assert all(pell(R,p*p)==pell(M,p*p)==(1,0) for p in (7,11))
for c,h in forms-{(c,h) for c,h,_ in rows}:
    j=vp(h,2)
    assert (j<=4 and h//2**j%4==3) or any(
        vp(h,p) in (1,3) for p in (3,7,11))
assert all((T(R,p)+h)%p for _,_,p in rows for h in (4,13))
print("47 gates, e=73 and the physical controls verified")
