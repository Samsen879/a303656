from fractions import Fraction as Q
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

def D(K,t):
    return 4*K*(t+4)-(K-9)**2

# 有效界的有理裕量。
for n in (R0,R):
    assert 2**384<n<2**385
    assert 10**16*(3*10**92)*270**3<n
assert 385*7<2700 and 384*2>230*3
assert 2**14<9801+1820*5<9801+1820*6<2**15
assert 28*2>18*3 and 30*7<22*10
assert Q(7,5)*30**6*81*Q(7,4)*16*Q(12,5)<6*10**12
assert 4*6*10**12*Q(26,25)+1<3*10**13
assert 450**2*5>1200*29**2 and 2*2820<5*1200
assert 450**2*5<35**2*29**2 and 144**2*5<12**2*29**2
assert 29**2*223*235<5*10**7 and 2820<15*200
assert Q(21,5)*Q(56,5)*3*10**13<2*10**15

def completed(K,V,W):
    a,b=K.numerator,K.denominator
    S=900*W*W+18
    F=25*a*a+770*a*b+2025*b*b
    assert V*V==D(K,t(3*W)) and (b*V).denominator==1
    assert (5*b*V)**2-5*a*b*S*S==-F

A=(640162002,185898800)
B=(251872962,617191837)
t0=t(5460)
assert sum(x*x for x in A)==t0+4 and sum(x*x for x in B)==t0+13
for C in (B,(Q(3*B[0]-4*B[1],5),Q(4*B[0]+3*B[1],5))):
    u,w=A[0]-C[0],A[1]-C[1]
    completed(Q(u*u+w*w),Q(2*(A[1]*u-A[0]*w)),1820)
assert 430672944**2+508808970**2==t0+36

sq={x*x%256 for x in range(256)}
assert {k%32 for k in range(256) if D(k,0)%256 in sq}=={5,9,25,29}
for rr,mm in ((R0,M0),(R,M)):
    assert pell(mm,4259**2)==(1,0)
    assert (2*T(rr,4259**2)+73)%(4259**2)==4259*4017
    assert T(rr,64)==T(rr,81)==0
    for K,s in ((5,1),(145*11**2,29)):
        assert (5*K)%s==0 and isqrt(5*K//s)**2==5*K//s
        assert K%32 in (5,9,25,29)
        f=D(K,T(rr,4259))%4259
        assert f==(-K*K-112*K-81)%4259 and pow(f,2129,4259)==1
print("completed norm, quantitative constants and local controls verified")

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
    assert p%4==3 and all(p%j for j in range(2,isqrt(p)+1))
    assert res and res%p==0 and pell(M,q)==(1,0)
    if (c,h)==(2,73):
        assert res==4259*4017

def vp(n,p):
    e=0
    while n%p==0:
        n//=p
        e+=1
    return e

assert all(pell(R,p*p)==pell(M,p*p)==(1,0) for p in (7,11))
for c,h in forms-{(c,h) for c,h,_ in rows}:
    j=vp(h,2)
    assert (j<=4 and h//2**j%4==3) or any(
        vp(h,p) in (1,3) for p in (3,7,11))
print("all 47 gates and e=73 verified")
