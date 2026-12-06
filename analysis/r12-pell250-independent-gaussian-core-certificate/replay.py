from fractions import Fraction as Q
from math import gcd, isqrt

R = 325711910198085528830610062016471656069548792375596036800256126308953374926215221730060151779947206951341890575036256
M = 1094676699539239024746596407024893750462971190055258714090303594983547356450906265233693200632403762672822004586418400
beta = (39480499, 2496966)

def mul(z,w,d=-1):
    a,b = z
    c,f = w
    return a*c+d*b*f, a*f+b*c

def norm(z):
    return z[0]**2+z[1]**2

def ggcd(z,w):
    while w != (0,0):
        n = norm(w)
        a,b = mul(z,(w[0],-w[1]))
        q = (2*a+n)//(2*n),(2*b+n)//(2*n)
        a,b = mul(w,q)
        z,w = w,(z[0]-a,z[1]-b)
    return z

def crt(x,y,a,b):
    return x+a*((y-x)*pow(a,-1,b)%b)

U = 21680
A,B = 1+30*U*U,1+150*U*U
a,b,s = 13369,70503360001,79*13
Y = crt(5230,9186658946,a,b)
J = crt(4354,13190304398,a,b)
assert A==a*s*s and B==b and A%79**3 != 0
assert gcd(Y,a*b)==1 and (Y*Y+74)%a==(Y*Y+14)%b==0
assert (J*J-74)%a==(J*J-14)%b==0
W = 1+2250*U*U
assert (Y*Y-W)%(a*b)==0 and isqrt(W)**2 != W
z = ggcd((a*b,0),(J,Y))
pair = tuple(3*s*x for x in z)
assert pair==(75707601372,56706806325) and norm(pair)==9*A*B
T = 5*A//79**2
delta = 157*T*T+152*T-1
assert delta==20035996820774284
assert delta-isqrt(delta)**2==1020795
print("off-orbit coordinates:", pair, "nonsquare Delta:", delta)

def pell(e,n):
    a,b = (1,0),beta
    while e:
        if e&1:
            a = tuple(x%n for x in mul(a,b,250))
        b = tuple(x%n for x in mul(b,b,250))
        e //= 2
    return a

def point(k,n):
    return pell(2*(R+M*k),n)

def target(z):
    return 500*z**4+180*z*z

def prime(p):
    return p>1 and all(p%d for d in range(2,isqrt(p)+1))

assert beta[0]**2-250*beta[1]**2==1 and beta[1]%2==0
fixed = (3,7,11,19,23,31)
assert all(pell(R,p*p)==pell(M,p*p)==(1,0) for p in fixed)
assert pow(2,18,37)==36
k,p = 18160658398237794025414,1525331
assert prime(p) and p%4==3
Z = point(k,p*p)[1]
assert (50*Z*Z+3)%(p*p)==19790*p
Z = point(k,79**3)[1]
assert (1+30*(Z*pow(3,-1,79**3))**2)%79**3==34*79**2

forms = {(1,e) for e in (24,27,28,30,31,32,34,36,37,38,39,40,41,42,43,44)}
forms |= {(2,e) for e in range(-31,90,4)}
rows = (
 (1,32,2467),(1,34,563),(1,36,443),(1,37,2143),(1,40,463),(1,41,283),
 (2,1,487),(2,5,307),(2,9,163),(2,13,331),(2,17,479),(2,25,151),
 (2,29,643),(2,37,227),(2,41,467),(2,45,787),(2,49,1051),(2,53,751),
 (2,61,431),(2,65,359),(2,73,4259),(2,81,347),(2,85,211),(2,89,587))
for c,e,p in rows:
    n=p*p
    assert prime(p) and p%4==3 and pell(M,n)==(1,0)
    w=(c*target(point(0,n)[1])+e)%n
    assert w and w%p==0
    if (c,e)==(2,73):
        assert w==4259*4017

def vp(n,p):
    v=0
    while n%p==0:
        n//=p
        v+=1
    return v

for c,e in forms-{(c,e) for c,e,_ in rows}:
    v=vp(e,2)
    assert (v<=4 and e//2**v%4==3) or any(vp(e,p) in (1,3) for p in fixed)
assert len(forms)==47
print("native B obstruction and all 47 negative gates verified")

assert 2**387<R<2**388
assert 2**26<beta[0]+15*beta[1]<beta[0]+16*beta[1]<2**27
assert Q(7,5)*30**6*81*Q(7,4)*16*Q(12,5)<6*10**12
assert 2*6*10**12*Q(26,25)+1<13*10**12
for F,C,d0 in ((12,4*10**14,10**94),(60,2*10**15,10**93)):
    assert 2*13*10**12*F*Q(26,25)**2<C
    assert C*d0*272**3<R
assert 897*10**88<10**93
print("squarefree and affine exclusion margins verified")
