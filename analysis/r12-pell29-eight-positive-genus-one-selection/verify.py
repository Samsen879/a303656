from math import gcd, isqrt

R = 64098844271224292768182906498995100631730400250360817374431206372243434172569654265283474045279803595350999254197040
M = 183281618168257783784848912553768458289965175268648548028698265710479339561682118160092121730914621956177173154126561440

def power(a,n,q):
    def mul(a,b):
        y,w=a
        x,z=b
        return (y*x+29*w*z)%q,(y*z+w*x)%q
    b=(1,0)
    while n:
        if n&1:
            b=mul(b,a)
        a=mul(a,a)
        n//=2
    return b

def pell(n,q):
    return power((9801,1820),n,q)

def t(z):
    return 500*z**4+180*z*z

def norm(a,b):
    return a*a+b*b

def prime(p):
    return p>1 and all(p%i for i in range(2,isqrt(p)+1))

def vp(n,p):
    e=0
    while n%p==0:
        n//=p
        e+=1
    return e

assert 1+15==4**2 and 1+120==11**2 and 30-1==29
assert 110**2==5**4+450*5**2+225
Y,W=9801,1820
Z=3*W
assert Y*Y-29*W*W==1
assert (3*(Y*Y-11*W*W),36*Y*W)==(178869603,642161520)
assert (4*Y-40*W*Z,10*Y*Z+16*W)==(-397448796,535163720)
assert norm(178869603,642161520)==t(Z)+9
assert norm(-397448796,535163720)==t(Z)+16

base={0,5,17,18,26,29}
for z in range(5):  # 多项式等式的次数至多四
    a,b=20*z*z,10*z*z
    pairs=((a-6*z,b+12*z),(a-4*z+2,b+8*z+1),(a+4,b+1),
           (a+3,b+3),(a+5,b-1),(a+2,b+5))
    assert [norm(*g)-t(z) for g in pairs]==sorted(base)

assert 0<R<M and R%16==M%16==0
forms={(1,e) for e in (24,27,28,30,31,32,34,36,37,38,39,40,41,42,43,44)}
forms|={(2,e) for e in range(-31,90,4)}
rows=(
 (2,73,4259),(2,-19,19),(1,34,1907),(1,36,23),(2,53,227),
 (2,9,587),(1,37,107),(2,85,59),(2,89,383),(2,-31,31),
 (2,29,163),(2,37,719),(2,41,431),(2,45,2467),(1,41,103),
 (2,-23,283),(2,61,331),(2,5,1123),(2,65,223),(1,40,439),
 (2,1,179),(2,13,1523),(1,32,347),(2,25,1019),(2,81,1447),
 (2,49,23),(2,17,1399))
assert len(forms)==47 and len(rows)==27
for c,e,p in rows:
    q=p*p
    assert prime(p) and p%4==3 and pell(M,q)==(1,0)
    a=(c*t(3*pell(R,q)[1])+e)%q
    assert a and a%p==0
    if (c,e)==(2,73):
        assert a==4259*4017

# W 是 4 的倍数，Z=3W，因此 64|t、3^4|t。
assert all(pell(R,p*p)==pell(M,p*p)==(1,0) for p in (7,11))
for c,e in forms-{(c,e) for c,e,_ in rows}:
    j=vp(e,2)
    assert (j<=4 and e//2**j%4==3) or any(vp(e,p) in (1,3) for p in (3,7,11))
print("47 negative gates and unchanged e=73:",4259*4017)

for p,a,b,z,f in ((23,50,3,19,7),(23,250,1,19,22),(1907,125,1,23,1288)):
    assert pell(M,p)==(1,0) and 3*pell(R,p)[1]%p==z
    assert (1+a*pow(b,-1,p)*z*z)%p==f and pow(f,(p-1)//2,p)==p-1
print("disjoint from Pell-150, Pell-250 and Pell-125")

panel=((3,0),(7,0),(7,2),(11,0),(11,3),(19,0),(23,0),(23,3),
       (23,7),(23,8),(43,1),(43,14),(67,10),(67,20),(67,22),
       (103,25),(107,11))
bad=set()
for p,s in panel:
    assert prime(p) and p%4==3 and gcd(29,p)==1
    q=p*p
    d=pow(1-29*s*s,-1,q)
    P=((1+29*s*s)*d%q,2*s*d%q)
    h=p-(1 if pow(29,(p-1)//2,p)==1 else -1)
    two=h&-h
    assert R%two==M%two==0
    assert power(P,p*(h//two),q)==(1,0)
    value=t(3*P[1])%q
    bad.update(e for e in range(45) if (value+e)%p==0 and (value+e)%q)
good=set(range(45))-bad
assert good==base|{9,16}
print("translated power-cover positives:",sorted(good))
