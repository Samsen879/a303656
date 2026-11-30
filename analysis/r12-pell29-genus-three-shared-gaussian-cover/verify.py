from fractions import Fraction as Q
from itertools import product
from math import gcd, isqrt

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
    return p>1 and (p==2 or p%2!=0 and
        all(p%i for i in range(3,isqrt(p)+1,2)))

def norm(z):
    x,y=z
    return x*x+y*y

def mul(a,b):
    x,y=a
    z,w=b
    return x*z-y*w,x*w+y*z

def sub(a,b):
    return a[0]-b[0],a[1]-b[1]

def D(K,t):
    return 4*K*(t+4)-(K-9)**2

t0=t(5460)
a,b=(640162002,185898800),(251872962,617191837)
assert norm(a)==t0+4 and norm(b)==t0+13
assert norm((430672944,508808970))==t0+36
g=sub(a,b)
K,V=norm(g),2*(a[1]*g[0]-a[0]*g[1])
assert (K,V)==(336782062348804969,696559761207464148)
assert V*V==D(K,t0)

F=((2113,(33,32)),(52575219196177,(6299064,3591241)))
G=((13,(3,2)),(298116001,(17199,1520)),(114660001,(9360,5201)))
assert t0+4==4*F[0][0]*F[1][0]
assert t0+13==G[0][0]*G[1][0]*G[2][0]
assert all(prime(p) and p%4==1 and norm(w)==p for p,w in F+G)

def reps(seed,factors):
    out=set()
    for zs in product(*[(w,(w[0],-w[1])) for _,w in factors]):
        x=seed
        for z in zs:
            x=mul(x,z)
        out.update(mul(x,u) for u in ((1,0),(-1,0),(0,1),(0,-1)))
    return out

F,G=reps((2,0),F),reps((1,0),G)
Ks={norm(sub(x,y)) for x in F for y in G}
assert (len(F),len(G),len(Ks))==(16,32,64)
for r,m,ps,wanted in ((R0,M0,(43,11),[2,0]),
                       (R,M,(11,179,19,37),[20,4,1,0])):
    left=set(Ks)
    counts=[]
    for p in ps:
        assert pell(m,p)==(1,0)
        sq={x*x%p for x in range(p)}
        left={k for k in left if D(k,T(r,p))%p in sq}
        counts.append(len(left))
    assert counts==wanted
    assert pell(m,4259**2)==(1,0)
    assert (2*T(r,4259**2)+73)%(4259**2)==4259*4017
    assert (T(r,4259)+4)%4259==2097
    assert T(r,81)==0 and pell(m,81)==(1,0)
    print("integer seed covers:",[64]+counts)
assert pow(2097,2129,4259)==4258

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
assert 9801**2-29*1820**2==1 and 1820%4==0
for c,h,p in rows:
    q=p*p
    res=(c*T(R,q)+h)%q
    assert prime(p) and p%4==3 and res and res%p==0
    assert pell(M,q)==(1,0)
    if (c,h)==(2,73):
        assert res==4259*4017

def vp(n,p):
    v=0
    while n%p==0:
        n//=p
        v+=1
    return v

assert all(pell(R,p*p)==pell(M,p*p)==(1,0) for p in (7,11))
for c,h in forms-{(c,h) for c,h,_ in rows}:
    j=vp(h,2)
    assert (j<=4 and h//2**j%4==3) or any(
        vp(h,p) in (1,3) for p in (3,7,11))
print("47 negative gates and e=73 verified")

# 有理旋转通过指定局部检查，但在同一指数类的模 29 上失败。
def DK(s,q):
    d=1+s*s
    if gcd(d,q)!=1:
        return 0
    inv=pow(d,-1,q)
    rot=((1-s*s)*inv%q,2*s*inv%q)
    return D(norm(sub(a,mul(b,rot))),T(R,q))%q

ps=sorted({p for _,_,p in rows}|{2,3,5,7,11,13,19,23,37,43,47,59,179})
s,m=0,1
for p in ps:
    q=256 if p==2 else p
    assert pell(M,q)==(1,0)
    sq={x*x%q for x in range(q)}
    u=next(u for u in range(q) if (r:=DK(u,q)) and r in sq
           and (p!=2 or vp(r,2)<=5))
    s+=m*((u-s)*pow(m,-1,q)%q)
    m*=q
assert DK(s,256)==144
assert pell(M,29)==(1,0) and DK(s,29)==18 and pow(18,14,29)==28
b1=mul(b,(Q(1-s*s,1+s*s),Q(2*s,1+s*s)))
g=sub(a,b1)
v=2*(a[1]*g[0]-a[0]*g[1])
assert norm(b1)==t0+13 and v*v==D(norm(g),t0)
print("rational rotation: gate-prime support, exact veto at 29")
