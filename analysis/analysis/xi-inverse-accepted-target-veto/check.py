from functools import cache
from math import gcd, isqrt, prod

F = (73,1181,29,5501,53,956353,5301533)
I = (7,11,19,23,31,101399)
L = (20748,45220,13260,184756,15708,20020,12540)
b,c,T = 3**46189,3**11305,3**34884
A,B = (b*b-c*c)//2,(b*b+c*c)//2
assert A%104 == B%153 == 0
Xi = (B//153,-(A//104))
h,scale = 185**2,3**22608
assert gcd(*Xi)==scale and Xi[0]%2==1 and Xi[1]%2==0
Q = tuple(t//scale for t in Xi)

def mul(z,w):
    a,b = z
    c,d = w
    return a*c-b*d,a*d+b*c

def cj(z):
    return z[0],-z[1]

def sub(z,w):
    return z[0]-w[0],z[1]-w[1]

def norm(z):
    return z[0]**2+z[1]**2

def div(z,w):
    a,b = mul(z,cj(w))
    n = norm(w)
    assert a%n==b%n==0
    return a//n,b//n

def gg(z,w):
    while w!=(0,0):
        a,b = mul(z,cj(w))
        n = norm(w)
        t = ((2*a+n)//(2*n),(2*b+n)//(2*n))
        z,w = w,sub(z,mul(w,t))
    return z

R = norm(Xi)
M = h*R
assert gcd(R,h)==1 and R%2==1 and M>b**4
assert R//scale**2==norm(Q) and norm(Q)%3

def height(u):
    return b**4<u*u<=2*b**4+25

def decode(u):
    if u<=0 or u*u<M:
        return "negative",()
    a = u*u-M
    v = isqrt(a)
    if v*v!=a:
        return "nonsquare",()
    ds = tuple(sorted({t//h for t in (u-v,u+v) if t%h==0}))
    return ("ok" if ds else "split sign"),ds

def coordinates(D):
    assert R%D==0
    l,r = 0,45217
    while l+1<r:
        m = (l+r)//2
        if D%3**m==0:
            l=m
        else:
            r=m
    assert l%2==0
    d = D//3**l
    w = gg(Q,(d,0))
    assert norm(w)==d
    g = cj(mul((3**(l//2),0),w))
    f = div(Xi,cj(g))
    assert mul(cj(g),f)==Xi and norm(g)==D
    u,r = divmod(h*D+norm(f),2)
    assert r==0
    for t,k in ((b,(-153,104)),(c,(153,104))):
        z = mul(k,g)
        coord = div(sub(mul(z,z),mul(f,f)),(2,0))
        assert norm(coord)==u*u-t**4
    return u

# Genuine ordinary-height inverse using the already-known factor 353.
L2 = div((13*(T-1),4*(T+1)),(32,8))
assert norm(L2)%353==0
D = scale*(norm(L2)//353)
U = coordinates(D)
assert height(U) and U%64==27 and U%3==0
assert decode(U)==("ok",(D,))
print("genuine height inverse",D.bit_length(),U%64,U%3)

# Square discriminant at ordinary height with incompatible signs.
q = 3**6*D
assert R%q==0
t1,t2 = 25*q,1369*(R//q)
assert t1*t2==M
U,v = (t1+t2)//2,abs(t1-t2)//2
assert U*U-v*v==M and height(U) and U%64==27
assert (t1%h,t2%h)==(19650,15059)
assert decode(U)==("split sign",())
print("square but wrong signs",t1%h,t2%h,U%64)

# Positive inverse controls in both unit-3 chambers.
for d in (1093,scale**2):
    U=coordinates(d)
    assert U%3==2 and not height(U)
    assert decode(U)==("ok",(d,))
    print("genuine outside-height chamber",d.bit_length(),U%3)

def mark(u,j,m):
    p=F[j-1]
    return all((v%p==0)==bool((i&j).bit_count()%2) and (m==p or v!=0)
               for i,e in enumerate(L,1)
               for v in [(u*u-pow(3,e,m))%m])

def divisors(n):
    return sorted({d for i in range(1,isqrt(n)+1)
                   if n%i==0 for d in (i,n//i)})

@cache
def phi(g,d):
    v=3**(g*d)-1
    for j in divisors(d)[:-1]:
        v,r=divmod(v,phi(g,j))
        assert r==0
    return v

def blocks(g,S):
    return prod(x//(x&-x) for d in S for x in [phi(g,d)])

# Accepted five-row witness in the original D=13 chart.
r,j=3,-2
aa=2*blocks(19,(1,3,6,17,18,34,36,153,204,216,408,459,612,1224,3672))
bb=97*3**951*blocks(1,(432,816,912,2448,5168,139536))
aa,rem=divmod(aa,7)
assert rem==0 and A%aa==B%bb==0
ss,tt=A//aa,B//bb
x,y=div((r*ss-j*tt-13*(r*aa-j*bb),
         j*ss+r*tt-13*(j*aa+r*bb)),(26,0))
u=b*b+2*(x*x+y*y)
assert height(u) and u%3==2 and u%64==27
for row,pair in ((4,((x,y),(x+r*aa-j*bb,y+j*aa+r*bb))),
                 (2,((x+r*aa,y+j*aa),(x-j*bb,y+r*bb)))):
    assert norm(mul((2,0),mul(*pair)))==u*u-3**L[row-1]
assert u%2**32==174009051
assert tuple(p for j,p in enumerate(F,1) if mark(u,j,p*p))==F[:5]
assert all((u*u-pow(3,e,p))%p for p in I for e in L)
assert (u%11,(u*u-M)%11)==(8,8)
assert pow(8,5,11)==10 and decode(u)==("nonsquare",())
print("accepted five-row target",u%2**32,"Xi veto",11,u%11,(u*u-M)%11)

def sq(a,p):
    return a%p==0 or pow(a,(p-1)//2,p)==1

# Exact unary residue counts, without traversing the joint modulus.
counts=[]
for p in I:
    assert M%p and all(e%2==0 for e in L)
    forbidden={s*pow(3,e//2,p)%p for e in L for s in (1,-1)}
    # r -> (r+M/r)/2 is two-to-one except at r^2=M.
    total=(p-1)//2+int(sq(M,p))
    counts.append((p,p-len(forbidden),
                   total-sum(sq(a*a-M,p) for a in forbidden)))
assert counts==[(7,3,2),(11,5,2),(19,15,8),(23,15,9),
                (31,23,11),(101399,101385,50694)]
safe=[a for a in range(11) if all((a*a-pow(3,e,11))%11 for e in L)]
allowed=[a for a in safe if sq(a*a-M,11)]
assert safe==[0,2,3,8,9] and allowed==[2,9]
print("mod-11 inert-safe and Xi-safe",safe,allowed)
print("inert counts",counts)

def merge(a,m,b,n):
    return a+m*((b-a)*pow(m,-1,n)%n),m*n

# An integer U with six full rows and the inherited obstructed phase.
p=F[5]
def um(d):
    m=p*p
    return (h*d+(R%m)*pow(d,-1,m))*pow(2,-1,m)%m

t=next(um(56834+p*k) for k in range(5)
       if mark(um(56834+p*k),6,p*p))
a,m=u%(64*3),64*3
for q in I:
    a,m=merge(a,m,u%q,q)
for q in F:
    a,m=merge(a,m,t if q==p else u%(q*q),q*q)
lo=max(b*b+1,isqrt(M)+1)
v=lo+(a-lo)%m
assert height(v) and v%64==27 and v%3==2
assert tuple(q for j,q in enumerate(F,1) if mark(v,j,q*q))==F[:6]
assert all((v*v-pow(3,e,q))%q for q in I for e in L)
assert (v*v-M)%11==8 and decode(v)==("nonsquare",())
print("six-row integer target rejected by frozen phase",v%11,t)
