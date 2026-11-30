from itertools import product
from math import factorial, isqrt, prod

R = 325711910198085528830610062016471656069548792375596036800256126308953374926215221730060151779947206951341890575036256
M = 1094676699539239024746596407024893750462971190055258714090303594983547356450906265233693200632403762672822004586418400
beta = (39480499, 2496966)

def square(n):
    return n >= 0 and isqrt(n)**2 == n

def products(gs):
    return [prod(g for g,b in zip(gs,bits) if b)
            for bits in product((0,1), repeat=len(gs))]

for a,b,c in ((74,75,298),(14,15,58)):
    assert b-a==1 and 4*a+2==c
    assert not any(square(x) for x in products((10,a,b))[1:])
    assert not any(square(-x) for x in products((10,-a,-b)))

J=129**20
bound=factorial(20)*128**19*2*(J-1)*(J.bit_length()+4097)
assert bound < 2*R
print("upper bound for 2*m:",bound)

def pell(e,n):
    def mul(a,b):
        x,y=a
        u,v=b
        return (x*u+250*y*v)%n,(x*v+y*u)%n
    a,b=(1,0),beta
    while e:
        if e&1:
            a=mul(a,b)
        b=mul(b,b)
        e//=2
    return a

def ss(a,b):
    out=[0]*(2*max(len(a),len(b))-1)
    for v in (a,b):
        for i,x in enumerate(v):
            for j,y in enumerate(v):
                out[i+j]+=x*y
    return out

assert ss((15,16,-6),(20,-12,-8))==[625,0,-100,0,100]
assert ss((2,0,200),(3,0,-100))==[13,0,200,0,50000]
assert pell(R,25)[0]==pell(M,25)[0]==1
assert (15+16-6)%25==(20-12-8)%25==0
print("native +13 identity verified")

def prime(p):
    return p>1 and all(p%i for i in range(2,isqrt(p)+1))

def target(z):
    return 500*z**4+180*z*z

assert beta[0]**2-250*beta[1]**2==1 and beta[1]%2==0
fixed=(3,7,11,19,23,31)
assert all(pell(R,p*p)==pell(M,p*p)==(1,0) for p in fixed)
forms={(1,e) for e in (24,27,28,30,31,32,34,36,37,38,39,40,41,42,43,44)}
forms|={(2,e) for e in range(-31,90,4)}
rows=(
 (1,32,2467),(1,34,563),(1,36,443),(1,37,2143),(1,40,463),(1,41,283),
 (2,1,487),(2,5,307),(2,9,163),(2,13,331),(2,17,479),(2,25,151),
 (2,29,643),(2,37,227),(2,41,467),(2,45,787),(2,49,1051),(2,53,751),
 (2,61,431),(2,65,359),(2,73,4259),(2,81,347),(2,85,211),(2,89,587))
for c,e,p in rows:
    n=p*p
    assert prime(p) and p%4==3 and pell(M,n)==(1,0)
    v=(c*target(pell(2*R,n)[1])+e)%n
    assert v and v%p==0
    if (c,e)==(2,73):
        assert v==4259*4017

def vp(n,p):
    v=0
    while n%p==0:
        n//=p
        v+=1
    return v

# beta 的第二坐标为偶数，故 64|t。
# 受保护奇素数处 beta^m 为模 p² 单位元，故 p⁴|t。
for c,e in forms-{(c,e) for c,e,_ in rows}:
    v=vp(e,2)
    assert (v<=4 and e//2**v%4==3) or any(vp(e,p) in (1,3) for p in fixed)
assert len(forms)==47
print("all 47 negative gates and e=73 verified")
