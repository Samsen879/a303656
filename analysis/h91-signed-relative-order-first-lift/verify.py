import hashlib,pathlib,runpy,sys
from math import gcd
s=pathlib.Path(sys.argv[1])
assert hashlib.sha256(s.read_bytes()).hexdigest()=="d7a0c4783c59624f41eaf118a20f02a7b39c51389a949a92c0df725ba9f2754c"
r=runpy.run_path(str(s));r["frozen_controls"]()
E,S,pell,W,prime=(r[k] for k in ("E","S","pell","W","prime"))
t0=64631324164245514393583497656027420890866667
T0=280022543739129545452861894442299335787885807
A,B=E+S*t0,S*T0
C=10079*1439*90227;Q=1621*C*C
def F(y):return (((y+356)*y+49286)*y+356)*y+1
def dF(y):return ((4*y+1068)*y+98572)*y+356
def H(x):return (x-49284)*x+28164
def J(x):return (x+356)*x+49284
def D(k,t,m):
    a,b=2,t
    for x in bin(k)[2:]:
        cc=(a*a-2)%m;ab=(a*b-t)%m;bb=(b*b-2)%m
        a,b=(cc,ab) if x=="0" else (ab,bb)
    return a
p=25799;m=p*p
assert prime(p) and gcd(Q,p)==1 and pow(250,(p-1)//2,p)==1
rr=pow(250,(p+1)//4,p); r0=min(rr,p-rr)
rr=r0+p*((250-r0*r0)//p*pow(2*r0,-1,p)%p)
assert rr*rr%m==250
def unit(u):
    x,z=pell(2*(A+B*u),m)
    return (x+rr*z)%m
def root(Y):
    y=Y%p
    assert F(y)%p==0 and dF(y)%p
    z=y-p*(F(y)//p*pow(dF(y),-1,p)%p)
    assert F(z)%m==0
    return z%m
def e(y,Y):
    u=(Y*pow(y,-1,m)-1)%m
    assert u%p==0
    return u//p
def tr(x):return (x+pow(x,-1,m))%m
def qu(a,b,aa,bb):
    return pow(a*pow(b,-1,m)%m,aa,m)*pow(a*b,-bb,m)%m
def valuation1(z):
    if z%p:return 0
    return 2 if z%m==0 else 1
u1,u2=103,5596
old1,old2=unit(u1),unit(u2)
y1,y2=root(old1),root(old2)
assert tr(y1)%p!=tr(y2)%p
xi,eta=y1*pow(y2,-1,m)%m,y1*y2%m
x,xx=tr(xi),tr(eta)
assert H(x)%m==H(xx)%m==0 and (x+xx)%m==49284
assert prime(12899) and all(pow(u,12899,p)==1 and u%p!=1 for u in (xi,eta))
assert (pow(xi,2294,p)-eta)%p==0 and eta%p not in (1,p-1)
def term(z,a,b):return (D(a,z,m)-D(b,(49284-z)%m,m))%m
nn=term(x,2294,1)*term(xx,2294,1)%m
assert nn==p*10274
assert pell(2*B*12899,p)==(1,0) and pell(2*B*12899,m)!=(1,0)
for i,aa in enumerate((59157108,59208704)):
    assert aa%12899==2294 and aa%p==(1 if i==0 else p-1)
    omega=pow(xi,aa,p); assert omega==eta%p
    spec=term(x,aa,1)
    assert spec%p==0
    L=spec//p
    sk=(omega-pow(omega,-1,p))%p
    for u,v in ((103,5596),(78800094,220514001)):
        assert u%12899==103 and v%12899==5596
        y,z=unit(u),unit(v)
        c=(qu(y,z,aa,1)-1)%m
        assert c%p==0
        s1,s2=e(y1,y),e(y2,z)
        assert (L*pow(sk,-1,p)-c//p+(aa-1)*s1-(aa+1)*s2)%p==0
        print("relative lift",aa,u,v,L,c//p,s1,s2)
        if u!=103:assert c==0
for u,v,depths in ((103,92401133,(1,2)),(103,133329660,(2,1))):
    a,b=unit(u),unit(v)
    assert (valuation1(F(a)),valuation1(F(b)))==(1,1)
    companions=(valuation1((a*pow(b,-1,m)-xi)%m),valuation1((a*b-eta)%m))
    assert companions==depths[::-1]  # report orders sum before quotient
    print("companion depths quotient/product",u,v,companions)
p=10531;m=p*p
assert pow(250,(p-1)//2,p)==p-1
a,b,c=(A+B*u for u in (1191,6274210,17172197))
def read(n):return W(pell(n,m)[1])%m
assert pell(a+b,m)==(1,0) and pell(a+c,p)==(1,0) and pell(a+c,m)!=(1,0)
assert read(a)==read(b)==2731*p and read(c)==0
x,z=pell(b-a,m)
assert (10000*read(a)-J(2*x))%m==0
print("PASS: signed ray native controls and nonsplit inverse fold")
