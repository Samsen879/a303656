from math import isqrt, gcd, prod
from itertools import combinations
from fractions import Fraction as Q

R=325711910198085528830610062016471656069548792375596036800256126308953374926215221730060151779947206951341890575036256
M=1094676699539239024746596407024893750462971190055258714090303594983547356450906265233693200632403762672822004586418400
B=(39480499,2496966)
I=(1,0)
p=1423
assert B[0]**2-250*B[1]**2==1 and B[1]%2==0

def fac(n):
    for l in range(2,isqrt(n)+1):
        if l*l>n:
            break
        if n%l==0:
            yield l
            while n%l==0:
                n//=l
    if n>1:
        yield n

def mul(a,b,m):
    y,z=a
    u,v=b
    return (y*u+250*z*v)%m,(y*v+z*u)%m

def P(n,m):
    a,b=I,B
    while n:
        if n&1:
            a=mul(a,b,m)
        b=mul(b,b,m)
        n//=2
    return a

def point(k,m):
    return P(2*(R+M*k),m)

def f(k,s,m):
    z=point(k,m)[1]
    return (5*z*z+s*z+1)%m

def order(q,h):
    assert list(fac(q))==[q] and q%4==3
    assert P(2*M*h,q)==I
    assert all(P(2*M*(h//l),q)!=I for l in fac(h))
    a,b=P(2*M*h,q*q)
    assert a==1 and b and b%q==0
    return b//q

def affine(q,h,r,s,gamma):
    y,z=point(r,q)
    assert f(r,s,q)==0 and f(r,-s,q)
    a=f(r,s,q*q)//q
    b=(10*z+s)*gamma*y%q
    assert b and f(r+h,s,q*q)==q*((a+b)%q)
    j=-a*pow(b,-1,q)%q
    assert f(r+h*j,s,q*q)==0
    return a,b,j

def sqrtq(a,q):
    x=pow(a%q,(q+1)//4,q)
    return {x,-x%q} if (x*x-a)%q==0 else set()

for q,h,E in [(491,41,[(1,-1),(33,1)]),(p,89,[(21,1),(59,-1)])]:
    g=order(q,h)
    assert E==[(r,s) for r in range(h) for s in (1,-1) if f(r,s,q)==0]
    for r,s in E:
        a,b,j=affine(q,h,r,s,g)
        if (q,r)==(p,21):
            assert (a,b,j)==(327,480,26) and (r+h*j)%p==912

data=[
 (662409347,232751,[(71543363,1),(320681077,-1)],
  320681077,-1,11250435286,933,660099109),
 (1609888283,565667,[(146477417,1),(211198524,-1),(541921484,1),(606642591,-1)],
  146477417,1,57297511428,1224,633734352),
 (1802847083,633467,[(184831536,1),(429378058,-1),(680437592,-1),(835195543,1)],
  184831536,1,26326114225,974,1247839394),
 (2118992147,744551,[(101641236,-1),(907079455,1)],
  907079455,1,63417347762,884,806905405)]
U=[89,41,p,491]+[v for row in data for v in row[:2]]
assert all(gcd(a,b)==1 for a,b in combinations(U,2))
assert 744551==37*20123 and list(fac(744551))==[37,20123]

for q,tau,E,r,s,k,u,v in data:
    h=p*tau
    assert 2*h==q-1
    gamma=order(q,h)
    d=min(sqrtq(250,q))
    assert d
    y0,z0=point(0,q)
    inv=pow((y0+d*z0)%q,-1,q)
    candidates=set()
    for sign in (1,-1):
        for delta in sqrtq(-19,q):
            z=(delta-sign)*pow(10,-1,q)%q
            for y in sqrtq(1+250*z*z,q):
                if pow((y+d*z)*inv%q,h,q)==1:
                    candidates.add(((y,z),sign))
    assert candidates=={(point(i,q),sign) for i,sign in E}
    assert len(candidates)==len(E) and all(0<=i<h for i,_ in E)
    assert [(i,sgn) for i,sgn in E if i%p==912]==[(r,s)]
    for i,sgn in E:
        lift=affine(q,h,i,sgn,gamma)
        if (i,sgn)==(r,s):
            print(q,lift)
    assert k%89==21 and k%h==r and 0<u<p and 0<v<q
    assert f(k,1,p**3)==u*p*p and f(k,-1,p)
    assert f(k,s,q*q)==v*q and f(k,-s,q)
    assert all(f(k,sgn,b) for b in [491]+[row[0] for row in data if row[0]!=q]
               for sgn in (1,-1))

D0=(Q(39,41)+Q(2,41*492))/1424
assert D0==Q(9595,14362464)
D=D0*prod(1-Q(q,tau*(q+1)) for q,tau,*_ in data)
print('loss:',format(float(D0-D),'.12g'))

forms={(1,e) for e in (24,27,28,30,31,32,34,36,37,38,39,40,41,42,43,44)}
forms|={(2,e) for e in range(-31,90,4)}
pinned=[
 (1,32,2467),(1,34,563),(1,36,443),(1,37,2143),(1,40,463),(1,41,283),
 (2,1,487),(2,5,307),(2,9,163),(2,13,331),(2,17,479),(2,25,151),
 (2,29,643),(2,37,227),(2,41,467),(2,45,787),(2,49,1051),(2,53,751),
 (2,61,431),(2,65,359),(2,73,4259),(2,81,347),(2,85,211),(2,89,587)]
fixed=(3,7,11,19,23,31)
assert all(P(R,l*l)==P(M,l*l)==I for l in fixed)

def vp(n,l):
    v=0
    while n%l==0:
        n//=l
        v+=1
    return v

for c,e,l in pinned:
    assert l%4==3 and list(fac(l))==[l] and P(M,l*l)==I
    z=point(0,l*l)[1]
    v=(c*(500*z**4+180*z*z)+e)%(l*l)
    assert v and v%l==0
    if (c,e)==(2,73):
        assert v==4259*4017
    forms.remove((c,e))
for c,e in forms:
    a=vp(e,2)
    assert (a<=4 and e//2**a%4==3) or any(vp(e,l) in (1,3) for l in fixed)
assert len(forms)+len(pinned)==47
print('47 frozen gates PASS')

