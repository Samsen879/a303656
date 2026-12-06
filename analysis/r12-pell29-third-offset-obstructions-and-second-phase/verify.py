from math import isqrt

R0=64098844271224292768182906498995100631730400250360817374431206372243434172569654265283474045279803595350999254197040
M0=183281618168257783784848912553768458289965175268648548028698265710479339561682118160092121730914621956177173154126561440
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

def candidates(c,e,p):
    sq={i*i%p for i in range(p)}
    zs={z for z in sq if (c*(500*z*z+180*z)+e)%p==0}
    assert 0 not in zs
    a=[a for a in sq if (a+15)%p in sq and (a+120)%p in sq
       and any((1+(30-a)*pow(9,-1,p)*z)%p in sq for z in zs)]
    return zs,sorted(a)

zs,C=candidates(1,37,107)
assert zs=={23} and C==[1,10,12,14,49,87,92]
sq={i*i%107 for i in range(107)}
assert 33**2%107==19
assert all(not all((780+a+s*180*33)%107 in sq
                   for s in (-1,1)) for a in C)
zs,C=candidates(1,36,23)
assert zs=={16} and C==[1,3,8]
assert all((a+60)%23 not in {i*i%23 for i in range(23)} for a in C)

# e=73 a lui seul permet les deux tests locaux, avec des unités.
p=4259
sq={i*i%p for i in range(1,p)}
zs,C=candidates(2,73,p)
assert zs=={3496} and {1,33}<=set(C)
assert 1136**2%p==19
assert all((781+s*180*1136)%p in sq for s in (-1,1))
assert 93 in sq and (33+60*pow(13,-1,p))%p in sq
assert all((1+(30-a)*pow(9,-1,p)*3496)%p in sq for a in (1,33))
a=3496
f=1000*a*a+360*a+73
b=a+p*((4017-f//p)*pow((2000*a+360)%p,-1,p)%p)
assert (1000*b*b+360*b+73)%(p*p)==p*4017

for p,h in ((23,36),(107,37)):
    a=(T(R0,p*p)+h)%(p*p)
    assert pell(M0,p*p)==(1,0) and a and a%p==0
for p,v in ((23,9),(43,21),(59,3)):
    q=p*p
    assert prime(p) and p%4==3 and pell(M0,q)==(1,0)
    assert (T(R0,q)+13)%q==v*p
    assert pell(R,p)==pell(M,p)==(1,0)
    assert (T(R,p)+13)%p==13
print("two direct obstructions; three native blockers removed")

t0=t(5460)
assert t0==444365752646088000
for h,a,b in ((4,640162002,185898800),(13,251872962,617191837),
              (9,178869603,642161520),(16,-397448796,535163720),
              (36,430672944,508808970)):
    assert a*a+b*b==t0+h
assert (2*t0+73)%(4259**2)==8362993

forms={(1,h) for h in (24,27,28,30,31,32,34,36,37,38,39,40,41,42,43,44)}
forms|={(2,h) for h in range(-31,90,4)}
rows=(
 (2,73,4259),(1,34,1907),(2,53,227),(2,9,587),(1,36,719),
 (2,-19,19),(1,37,107),(2,85,1019),(2,37,83),(1,40,439),
 (2,41,431),(2,45,2467),(2,1,179),(2,13,1523),(2,89,383),
 (2,5,1123),(2,-23,23),(2,29,127),(2,49,347),(1,32,31),
 (2,-31,1447),(2,17,1399),(2,25,751),(2,61,103),
 (2,65,223),(2,81,2459),(1,41,419))
assert 0<R<M and 9801**2-29*1820**2==1 and 1820%4==0
assert len(forms)==47 and len(rows)==27
for c,h,p in rows:
    q=p*p
    a=(c*T(R,q)+h)%q
    assert prime(p) and p%4==3 and a and a%p==0
    assert pell(M,q)==(1,0)
    if (c,h)==(2,73):
        assert a==4259*4017

def vp(n,p):
    v=0
    while n%p==0:
        n//=p
        v+=1
    return v

assert all(pell(R,p*p)==pell(M,p*p)==(1,0) for p in (7,11))
for c,h in forms-{(c,h) for c,h,_ in rows}:
    j=vp(h,2)
    assert (j<=4 and h//2**j%4==3) or any(vp(h,p) in (1,3) for p in (3,7,11))
print("new eight-positive progression: 47 gates, e=73 =",4259*4017)
