from math import gcd,isqrt,lcm

Q=103*131*151
P=127*Q
G,D=72*P*P,16*Q*Q
C,U,W=20186395111860173428050,696150,156026934144900
K=C-U*((P+1)//2)
labels=((C,C),(K+U,U),(K,U+W))
mods=(64,27,103,127,131,151)
L=lcm(*mods)
def mu(k):
    return (2+L*k)**2+179**2
assert mu(0)==32045
assert tuple(D*mu(0)%m for m in mods)==(16,2,0,73,0,0)
assert G*D*mu(2**100)<2**512 and C>512

def shifts(m):
    M=G*m
    H,*h=[(pow(3,a,M)+pow(5,b,M))%M for a,b in labels]
    ds=[(H-z)%M for z in h]
    assert all(z%G==0 for z in ds)
    return tuple(z//G for z in ds)

def res(k,m):
    return tuple((D*mu(k)+a)%m for a in shifts(m))

A=sum((-1)**i*5**(20-5*i)*3**(5*i) for i in range(5))
p,q=751,117825508651
assert A==p*q==88486956996901
assert (U//2)%50==25 and all(e%U==0 for pair in labels for e in pair)
for m in (p,q):
    assert m%4==3 and all(m%d for d in range(2,isqrt(m)+1))
    z=5*pow(3,-1,m)%m
    assert pow(z,50,m)==1 and pow(z,25,m)==m-1 and pow(z,10,m)!=1
assert tuple(gcd(A,a) for a in res(0,A))==(1,1)

def roots(i,p):
    assert gcd(D*L,p)==1
    z=(-shifts(p)[i]*pow(D,-1,p)-179**2)%p
    r=pow(z,(p+1)//4,p)
    if r*r%p!=z:
        return ()
    assert r!=0
    return tuple(sorted(((-2+t)*pow(L,-1,p))%p for t in (r,-r)))

def lift(k,i,p):
    a=res(k,p*p)[i]
    assert a%p==0
    return k+p*((-(a//p)*pow(2*D*L*(2+L*k),-1,p))%p)

assert roots(0,p)==roots(1,p)==(488,546)
a,b=shifts(p*p)
assert (b-a)%(p*p)==450*p
assert res(2741,p*p)==(685*p,384*p)
assert 384*pow(685,-1,p)%p==256**2%p

assert roots(0,q)==()
ks=roots(1,q)
assert ks==(115189462480,116399368424)
ls=tuple(lift(k,1,q) for k in ks)
assert ls==(7793450167201337115328,3344162253799731893047)
assert tuple(res(k,q*q)[1] for k in ks)==(104767369414*q,34897310903*q)
assert all(res(k,q*q)[1]==0 for k in ls)

ss=(3**6+5,3**4+5,3**2+5)
assert ss==(734,86,14) and 734<752<=1468
assert [h+x*x+y*y for h,(x,y) in zip(ss,((3,3),(15,21),(3,27)))]==[752]*3
assert all((752-h)%9==0 and (752-h)%27 for h in ss[1:])
print(A,ks,ls)
print("k=0: no hit; k=2741: both valuations 1, ratio a local square")
print("n=752: actual integer triple, early valuations (2,2) at 3")
