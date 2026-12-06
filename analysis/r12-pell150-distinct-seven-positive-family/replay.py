from fractions import Fraction as Q
from math import gcd, isqrt

R = 230440496724844249130362289009522543243672347904841595001205504437894454185045498613405298176
M = 246565885945030389352973252606985563009577692597855070655480048153734685784806050668113777839600
RF = 325711910198085528830610062016471656069548792375596036800256126308953374926215221730060151779947206951341890575036256
MF = 1094676699539239024746596407024893750462971190055258714090303594983547356450906265233693200632403762672822004586418400

def power(D,x,n,p):
    def mul(a,b):
        y,w=a
        u,v=b
        return (y*u+D*w*v)%p,(y*v+w*u)%p
    a=(1,0)
    while n:
        if n&1:
            a=mul(a,x)
        x=mul(x,x)
        n//=2
    return a

def pell(n,p):
    return power(150,(49,4),n,p)

def t(z):
    return 500*z**4+180*z*z

def vp(n,p):
    s=0
    while n%p==0:
        n//=p
        s+=1
    return s

def prime(p):
    return p>1 and all(p%i for i in range(2,isqrt(p)+1))

assert 0<R<M and R%16==M%16==0 and 49**2-150*4**2==1
forms={(1,e) for e in (24,27,28,30,31,32,34,36,37,38,39,40,41,42,43,44)}
forms|={(2,e) for e in range(-31,90,4)}
rows=(
 (2,73,4259),(2,81,1399),(2,41,163),(2,53,211),(1,34,59),(1,41,2143),
 (2,29,283),(2,49,383),(2,5,167),(1,32,479),(1,36,47),(1,40,443),
 (2,-19,1319),(2,-23,23),(2,37,643),(2,1,227),(1,37,359),
 (2,65,19),(2,89,1439),(2,9,59),(2,17,107),(2,25,47),
 (2,61,431),(2,45,487),(2,85,787),(2,-31,31),(2,13,907))
for c,e,p in rows:
    q=p*p
    assert prime(p) and p%4==3 and pell(M,q)==(1,0)
    a=(c*t(3*pell(R,q)[1])+e)%q
    assert a and a%p==0
    if (c,e)==(2,73):
        assert a==4259*4017

# W est divisible par 4, Z=3W, donc 64|t et 3^4|t.
# Pour p=7,11, ces identités donnent également p^4|t.
assert all(pell(R,p*p)==pell(M,p*p)==(1,0) for p in (7,11))
assert len(forms)==47 and len(rows)==27
for c,e in forms-{(c,e) for c,e,_ in rows}:
    j=vp(e,2)
    assert (j<=4 and e//2**j%4==3) or any(vp(e,p) in (1,3) for p in (3,7,11))
print("47 gates, e=73:",4259*4017)

def norm(a,b):
    return a*a+b*b

base={0,5,17,18,26,29}
for z in range(5):
    x,y=20*z*z,10*z*z
    pairs=((x-6*z,y+12*z),(x-4*z+2,y+8*z+1),(x+4,y+1),
           (x+3,y+3),(x+5,y-1),(x+2,y+5))
    assert [norm(*g)-t(z) for g in pairs]==sorted(base)
assert norm(1323,2940)==t(12)+9
assert pell(R,5)[0]==pell(M,5)[0]==1
for y in range(5):
    assert norm(y*(y+4),y*(2-2*y))==5*y*y*(y*y+4)

# 清分母后的次数至多 16，17 个有理点核对原三条恒等式。
for s in range(17):
    H=1-250*s*s
    y,w=Q(1+250*s*s,H),Q(2*s,H)
    z=2*y*w
    assert norm(20000*w**4+280*w*w,10000*w**4-360*w*w-1)==t(z)+1
    assert norm(1400*w**3*y-40*w*w-4,200*w**3*y+20*w*y+280*w*w)==t(z)+16
    assert norm((-6*y*y+16*y+15)/25,(-8*y*y-12*y+20)/25)==1+10*z*z
    assert norm(200*w*w+2,-100*w*w+3)==13+50*z*z
    assert (1+10*z*z)*(13+50*z*z)==t(z)+13

for p,a,b,z,f in ((163,250,1,16,105),(211,125,1,204,7),
                  (1399,100,3,1310,556)):
    assert pell(M,p)==(1,0) and 3*pell(R,p)[1]%p==z
    assert (1+a*pow(b,-1,p)*z*z)%p==f and pow(f,(p-1)//2,p)==p-1

def surviving(D,c,a,R,M,panel):
    bad=set()
    for p,s in panel:
        assert prime(p) and p%4==3 and gcd(D,p)==1
        q=p*p
        den=pow(1-D*s*s,-1,q)
        P=(1+D*s*s)*den%q,2*s*den%q
        order=p-(1 if pow(D,(p-1)//2,p)==1 else -1)
        two=order&-order
        assert R%two==M%two==0
        assert power(D,P,p*(order//two),q)==(1,0)
        z=c*power(D,P,a,q)[1]
        bad.update(h for h in range(45) if (t(z)+h)%p==0 and (t(z)+h)%q)
    return set(range(45))-bad

P150=((7,0),(11,0),(11,3),(19,0),(19,2),(19,6),(19,7),(19,9),
      (23,1),(23,4),(23,6),(23,9),(43,0),(43,1),(43,13),(43,19),
      (47,17),(59,20),(59,24),(67,31),(167,20),(179,42))
P250=((3,0),(7,0),(11,0),(11,1),(19,0),(19,9),(23,1),(31,8),
      (31,9),(31,10),(31,11),(31,13),(31,15),(43,0),(59,23),
      (67,8),(67,23),(179,2))
a=surviving(150,3,1,R,M,P150)
b=surviving(250,1,2,RF,MF,P250)
assert a==base|{9} and b==base|{1,13,16}
print("translated power-cover offsets:",sorted(a),sorted(b))
