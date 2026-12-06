import hashlib,pathlib,runpy,sys
from math import gcd
s=pathlib.Path(sys.argv[1])
assert hashlib.sha256(s.read_bytes()).hexdigest()=="d7a0c4783c59624f41eaf118a20f02a7b39c51389a949a92c0df725ba9f2754c"
r=runpy.run_path(str(s));r["frozen_controls"]()
E,S,pell,W,prime,mul=(r[k] for k in ("E","S","pell","W","prime","mul"))
t0=64631324164245514393583497656027420890866667
T0=280022543739129545452861894442299335787885807
A,B=E+S*t0,S*T0
Q=1621*(10079*1439*90227)**2
assert gcd(B,2*A)==600836544
def n(u):return A+B*u
def cap(u,v,a,b):
    n1,n2=n(u),n(v)
    k=gcd(a*(n1-n2),b*(n1+n2))
    assert (a*b*abs(u-v)*gcd(B,2*A))%k==0
    return k
def primitive(M,K):
    T=gcd(M,K)
    while T!=gcd(K,T*T):T=gcd(K,T*T)
    z=B*pell(2*K,M*M*T)[1]%(M*M*T)
    return T,gcd(M,z//gcd(M*T,z))
def unnormalized(M,K):
    z=B*pell(2*K,M*M)[1]%(M*M)
    return gcd(M,z//gcd(M,z))
def rd(u,p,e):return W(pell(n(u),p**e)[1])%(p**e)
def times(a,b):
    t=a[1]*b[1]
    return (a[0]*b[0]-49284*t,a[0]*b[1]+a[1]*b[0]-356*t)
def add(a,b):return (a[0]+b[0],a[1]+b[1])
def sub(a,b):return (a[0]-b[0],a[1]-b[1])
def D(k):
    x=(0,1);a,b=(2,0),x
    for c in bin(k)[2:]:
        aa=sub(times(a,a),(2,0));ab=sub(times(a,b),x);bb=sub(times(b,b),(2,0))
        a,b=(aa,ab) if c=="0" else (ab,bb)
    return a
def norm(v):return v[0]**2-356*v[0]*v[1]+49284*v[1]**2
q=2633
assert prime(q) and prime(10531) and prime(147449)
v=sub(D((q+1)//2),D((q-1)//2))
# Matrix of multiplication by X-2 is [[-2,-49284],[1,-358]].
det=2*358+49284
a,b=-358*v[0]+49284*v[1],-v[0]-2*v[1]
assert a%det==b%det==0
f=a//det,b//det
assert times((-2,1),f)==v and gcd(*f)==1
M=abs(norm(f));assert M.bit_length()==20515
k=cap(1191,2404,2633,1)
assert k==1582002620352 and k.bit_length()==41
assert gcd(M,pell(2*k,M)[1])==10531*147449
assert primitive(M,k)[1]==1
p=10531
assert pow(250,(p-1)//2,p)==p-1 and gcd(p,Q*B)==1
u,v=[pell(2*n(a),p) for a in (1191,2404)]
assert (u,v)==((5565,3935),(5565,6596)) and mul(u,v,p)==(1,0)
assert pell(2*k,p)==(1,0)
assert [rd(a,p,2)//p for a in (1191,2404)]==[2731,2369]
assert rd(1191,147449,1)==rd(2404,147449,1)==63914
assert pell(2*n(16831327),p)==u
assert pell(2*cap(1191,16831327,2633,1),p)==(3656,6078)
print("nonsplit primitive norm bits",M.bit_length(),"matched cap",k,"raw support",10531*147449,"normalized 1")

p=25799
for ab,k,t in [((103,5596),7750190581056,1),((78800094,220514001),199947166800663744,p)]:
    assert cap(*ab,12899,12899)==k and pell(2*k,p)==(1,0)
    assert primitive(p,k)==(t,1)
    assert unnormalized(p,k)==t
assert pell(2*B*12899,p)==(1,0) and pell(2*B*12899,p*p)!=(1,0)
print("ordinary and held split caps both normalize to one; held raw quotient flags 25799")
