from math import gcd

def N(v):
    return v[0]**2+v[1]**2

def bar(v):
    return v[0],-v[1]

def mul(v,w):
    a,b=v
    c,d=w
    return a*c-b*d,a*d+b*c

def add(v,w):
    return v[0]+w[0],v[1]+w[1]

def sc(t,v):
    return t*v[0],t*v[1]

def div(v,w):
    x,y=mul(v,bar(w))
    n=N(w)
    return None if x%n or y%n else (x//n,y//n)

def ggcd(v,w):
    while w!=(0,0):
        x,y=mul(v,bar(w))
        n=N(w)
        q=((2*x+n)//(2*n),(2*y+n)//(2*n))
        v,w=w,add(v,sc(-1,mul(q,w)))
    return v

def lift(D,E,m,r,s,u):
    eta=gcd(r,s)
    gamma=ggcd((m,0),(r,s))
    g=gcd(m,r*r+s*s)
    assert N(gamma)==g
    ell=m//g
    if D%(4*ell) or E%eta:
        return None
    beta=div((r,s),sc(eta,gamma))
    a,b=bar(gamma)
    c,d=beta
    HD,HE=D//(4*ell),E//eta
    F=(2*d*HD-b*HE,a*HE-2*c*HD)
    A=(-2*d*m+b*eta*N(beta),2*c*m-a*eta*N(beta))
    assert a*d-b*c==s//eta
    B=div(F,bar(u))
    if B is None:
        return None
    z=div(add(B,mul(A,u)),(2*(s//eta),0))
    if z is None:
        return None
    return z,add(z,sc(2*ell,mul(bar(gamma),u))),add(z,sc(eta,mul(beta,u)))

H,h1,h2=[3**a+5**b for a,b in ((4,3),(0,0),(2,1))]
D,E=H-h1,H-h2
assert D%39 and 1<gcd(39,(-16)**2+24**2)<39
z=lift(D,E,39,-16,24,(0,1))
assert z==((-8,-2),(4,16),(-16,-2))
assert [H+N(z[0]),h1+N(z[1]),h2+N(z[2])]==[274]*3
assert H<274<=2*H

# 两条位移可取整，两个有理内容门均通过，完整除法仍可失败。
m,r,s=17,30,-18
gamma=ggcd((m,0),(r,s))
u=div((-20,-12),div((m,0),gamma))
assert u is not None
assert D%(4*(m//N(gamma)))==0 and E%gcd(r,s)==0
assert lift(D,E,m,r,s,u) is None

Q=103*131*151
P=127*Q
G=72*P*P
C,U,W=20186395111860173428050,696150,156026934144900
K=C-U*(P+1)//2

def diff(q):
    g=G*q
    h=[(pow(3,a,g)+pow(5,b,g))%g for a,b in
       ((C,C),(K+U,U),(K,U+W))]
    out=[divmod((h[0]-x)%g,G) for x in h[1:]]
    assert all(rem==0 for _,rem in out)
    return tuple(val for val,_ in out)

M=675000972338472822528
J=10365650245270976988438013361782940918538375160204728973056
m=1+113*J
r=2*m+23116972699994078524-2
s=m+334106340319952614135-1
assert J%M==0 and J%41==37 and m%41==0
assert gcd(gcd(r,s),m)==1
assert (r*r+s*s)%41==40 and diff(41)==(8,40)

v=(34067174218295160770//2,70239850202420745448//2)
n=N(v)

def local(q):
    D,E=diff(8*q)
    A=(D//4*pow(n,-1,q)-1)%q
    B=m*m*E-m*r*(D//2)+(2*m*r-r*r-s*s)*n
    c=2 if q%2==0 else 1
    assert B%c==0
    B=B//c*pow(2*m*s*n//c,-1,q)%q
    return mul((A,B),v)

qs=(64,27,103,127,131,151)
assert tuple(N(local(q))%q for q in qs)==(16,2,0,73,0,0)
p=19427
early=add(local(p*p),sc(2,v))
assert all(x%p==0 for x in early)
assert any(x%(p*p) for x in early)
print("PASS: m=39 split rescue; native t=113 veto at 41")
