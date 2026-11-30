from ast import Assign, Name, literal_eval, parse
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import isqrt, prod
from pathlib import Path

need={"R","M","K","T","K0","A","bans"}
data={}
for row in parse(Path("sources/pr-1436/verify.py").read_text()).body:
    if isinstance(row,Assign) and isinstance(row.targets[0],Name) and row.targets[0].id in need:
        name=row.targets[0].id
        data[name]=dict(literal_eval(row.value.args[0])) if name=="bans" else literal_eval(row.value)
assert data.keys()==need
R,M,K,T=(data[x] for x in ("R","M","K","T"))

def pell(n,q):
    u,v=1,0
    for b in bin(n)[2:]:
        u,v=(u*u+250*v*v)%q,2*u*v%q
        if b=="1":
            u,v=(39480499*u+250*2496966*v)%q,(2496966*u+39480499*v)%q
    return u,v

def tval(z):
    return 500*z**4+180*z*z

for p in (4,11):
    assert pell(2*R,p)[1]==0 and pell(2*M,p)==(1,0)
p=5483
assert all(p%d for d in range(2,isqrt(p)+1)) and pow(11,(p-1)//2,p)==p-1
for a,depth,unit in [(274,1,2678),(4895700,2,4491)]:
    k=data["K0"]+a*data["A"]
    assert all(a%p0!=bad for p0,bad in data["bans"].items())
    q=p**(depth+1)
    z=pell(2*(R+M*k),q)[1]
    assert (100*z**4+36*z*z+5)%q==p**depth*unit
    e=pell(2*(R+M*k),4259**2)[1]
    assert (2*tval(e)+73)%(4259**2)==4259*4017
print("REAL_NORM 5483",[(274,1,2678),(4895700,2,4491)])

def add(a,b):
    return tuple(x+y for x,y in zip(a,b))
def scale(a,k):
    return tuple(k*x for x in a)
def mul(a,b):
    x,y=a
    u,v=b
    return x*u-y*v,x*v+y*u
def conj(a):
    return a[0],-a[1]
def norm(a):
    return sum(x*x for x in a)
def div(a,b):
    return tuple(F(n,norm(b)) for n in mul(a,conj(b)))
def exact(a,b):
    parts=div(a,b)
    assert all(x.denominator==1 for x in parts)
    return tuple(map(int,parts))
def gcdg(a,b):
    while b!=(0,0):
        q=tuple(round(z) for z in div(a,b))
        a,b=b,add(a,scale(mul(q,b),-1))
        assert norm(b)<norm(a)
    return a

def reconstruct(z,D,C):
    X=(4,-C)
    g=exact(gcdg((D,0),X),(1,1))
    assert norm(g)==D
    result=set()
    A0=50*z*z+9
    for unit in ((1,0),(-1,0),(0,1),(0,-1)):
        h=mul(unit,g)
        B=conj(h)
        P=exact(X,h)
        V=tuple((x-y)//2 for x,y in zip(P,B))
        assert tuple(2*v+b for v,b in zip(V,B))==P
        zeta=add(add(mul(V,V),mul(V,B)),scale(mul(B,B),3))
        assert mul(mul(h,h),zeta)==(8-A0*D,-2*C)
        assert scale(zeta,D*D)!=(8-A0*D,-2*C)
        assert norm(zeta)==25*(100*z**4+36*z*z+5)
        for pi in ((2,1),(2,-1)):
            xy=div(zeta,pi)
            if all(v.denominator==1 for v in xy):
                assert norm(xy)==tval(z)+25
                result.add(tuple(sorted(abs(int(a)) for a in xy)))
    assert result
    return result
for z,u,v,D,want in ((4,384,105,202,(219,288)),(12,8792,2615,6682,(2156,2397))):
    assert u*u-11*v*v==100*z**4+36*z*z+5
    assert 10*u-2*(50*z*z+9)==11*D and D%40==2
    options=reconstruct(z,D,10*v)
    assert want in options
    print("RECOVERY",z,sorted(options))
assert (159539423112,249554927749) in reconstruct(115092,362,30968090)
print("ORIENTATION g^2 verified for all four gcd associates in three positive controls")

# Exact polynomial identity; each variable has degree <= 4.
def square_target(z,r,h=181):
    return 44*h*h*r**4+400*h*z*z*r*r+72*h*r*r-16
def baseline(z,j):
    return F(6000,181)*z*z+F(1076,543)*j*z+F(2*(6941*j*j+733050),610875)
def err(z,j):
    return (F(176*j**3,10125)+F(32*j,5))*z+F(9416*j**4,11390625)+F(1624*j*j,5625)-F(544,25)
for z,j in product(range(5),repeat=2):
    assert square_target(z,F(20*z+j,181))==baseline(z,j)**2+err(z,j)
assert 610875%181==610875%543==0
assert F(176,10125)+F(32,5)+F(9416,11390625)+F(1624,5625)<10
assert F(10,100000)<F(12000,181*610875)
assert 100*181+11*20**2==150**2
# The slope-divisibility rule needs 5 absent from h.
assert 5*(100+11*5*2**2)==40**2
q=100*8*5*11*181
m=181*q
j=16759
assert m==1441484000 and pell(10*M*T,m)==(1,0)
z=pell(2*(R+M*K),m)[1]
assert (20*z+j)%181==0 and R>100000*j**3
r=(20*z+j)//181
assert r%10==9 and (362*r*r)%40==2
f= square_target(z,r)
assert f%100==0
units=[(f//100)%p for p in (8,5,11,181)]
assert units==[1,1,3,65]
assert all(a and any(x*x%p==a for x in range(p)) for a,p in zip(units,(8,5,11,181)))
print("H181",25,j,units)

# Build the native prime rows directly from finite norm kernels.
P=(7,11,13,17,19,23,31,43,47,59,67,71)
J=(11,13,67)
T=tuple(p for p in P if p not in J)
tau=F(421,500)
def orbit(base,p):
    vals=[1]
    while vals[-1]*base%p!=1:
        vals.append(vals[-1]*base%p)
    return vals

def row(p):
    shifts=Counter((x+y)%p for x,y in product(orbit(3,p),orbit(5,p)))
    ker=Counter((x*x+y*y)%p for x,y in product(range(p),repeat=2))
    return [F(sum(n*ker[(k-s)%p] for s,n in shifts.items()),p*sum(shifts.values()))-1 for k in range(p)]
rows={p:row(p) for p in P}
assert all(sum(vals)==0 for vals in rows.values())
var={p:sum(x*x for x in rows[p])/p for p in T}
vt=sum(var.values())
lo=sum(min(rows[p]) for p in T)
def hist(ps):
    h=Counter({F(0):1})
    for p in ps:
        accum=Counter()
        for x,c in h.items():
            for y,d in Counter(rows[p]).items():
                accum[x+y]+=c*d
        h=accum
    return h
hc,ht=hist(J),hist(T)
qfull=prod(P)
b=prod(J)
law=sum(n*m for a,n in hc.items() for s,m in ht.items() if 1+a+s<=tau)
assert (qfull,b,law)==(130760811228023977,9581,25263630439200)

def upper_sqrt(x):
    den=10**7
    j=isqrt(x.numerator*den*den//x.denominator)
    return F(j+int(F(j*j,den**2)<x),den)

def setup(a):
    gap=1+a-tau
    if gap+lo>0:
        return None
    assert gap>0
    z=vt/gap
    c=1/(z+gap)**2
    return z,c
active=[(a,n,*s) for a,n in hc.items() if (s:=setup(a)) is not None]
assert sum(n for _,n,_,_ in active)==20 and len({(z,c) for _,_,z,c in active})==1
haar=cost=F(0)
for a,n,z,c in active:
    mu=c*(vt+z*z)
    haar+=n*mu
    this=mu
    for p in T:
        vals=[c*(x*x-var[p]-2*z*x) for x in rows[p]]
        assert sum(vals)==0
        this+=p*upper_sqrt(sum(x*x for x in vals)/p)
    for p,s in combinations(T,2):
        this+=p*s*upper_sqrt((2*c)**2*var[p]*var[s])
    cost+=n*this
haar/=b
assert cost<13653 and F(13653)/(F(3*10**11,216)-1)<F(1,10**5)
assert 216*(F(law)/(F(law,qfull)+F(1,10**5))-1)>2*10**19
X=2**22
n0=X+1+(11-X-1)%216
N=0
hits=[]
total=F(0)
for n in range(n0,2*X+1,216):
    N+=1
    a=sum(rows[p][n%p] for p in J)
    zc=setup(a)
    if zc is None:
        continue
    z,c=zc
    s=sum(rows[p][n%p] for p in T)
    total+=c*(s-z)**2
    if 1+a+s<=tau:
        hits.append(n)
assert N==19418 and hits==[5087243,6100283,7315931]
assert [x*10**12//1 for x in (haar,total/N,total/N-haar)]==[547999370,503772815,-44226555]
print("PROXY",b,qfull,law,20,N,hits)
