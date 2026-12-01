from functools import cache
from itertools import product
from math import gcd, isqrt, prod

F = (73,1181,29,5501,53,956353,5301533)
I = (7,11,19,23,31,101399)
L = (20748,45220,13260,184756,15708,20020,12540)
roots = ((23,35,38,50),(198,491,690,983),(2,14,15,27),
         (156,2286,3215,5345),(18,26,27,35),
         (56834,97603,858750,899519),
         (1469838,1904494,3397039,3831695))
K = (353,1093,3557,2956614893)
b,c,T = 3**46189,3**11305,3**34884
A,B = (b*b-c*c)//2,(b*b+c*c)//2
assert A%104 == B%153 == 0
Xi = (B//153,-(A//104))
R,h = Xi[0]**2+Xi[1]**2,185**2
C1,r = divmod(185*(T*T+1)+306*T,26**2*17*K[-1])
C2,s = divmod(185*(T*T+1)-306*T,8**2*17*prod(K[:-1]))
assert r==s==0 and R==3**45216*prod(K)*C1*C2
assert Xi[0]%2==1 and Xi[1]%2==0
assert all(all(p%d for d in range(2,isqrt(p)+1)) for p in (*F,*I))
assert gcd(h*R,prod(F)*prod(I))==1

def U(d,m):
    if m%2==0:
        return ((h*d+(R%(2*m))*pow(d,-1,2*m))%(2*m))//2
    return (h*d+(R%m)*pow(d,-1,m))*pow(2,-1,m)%m

def mark(u,j,m):
    p=F[j-1]
    return all((v%p==0)==bool((i&j).bit_count()%2) and (m==p or v!=0)
               for i,e in enumerate(L,1)
               for v in [(u*u-pow(3,e,m))%m])

def read(d,j,m):
    return mark(U(d,m),j,m)

def menu(j):
    p=F[j-1]
    m=p*p
    out={}
    # A mandatory hit gives a quartic with nonzero leading coefficient.
    assert len(set(roots[j-1]))==4 and h%p
    for d in roots[j-1]:
        assert read(d,j,p)
        slope=U(d,p)*(h-(R%p)*pow(d,-2,p))%p
        assert slope
        holes=set()
        for i,e in enumerate(L,1):
            if (i&j).bit_count()%2:
                v=(U(d,m)**2-pow(3,e,m))%m
                assert v%p==0
                holes.add(d+p*(-(v//p)*pow(slope,-1,p)%p))
        assert len(holes)==4
        assert all(not read(x,j,m) for x in holes)
        out[d]=holes
    return out

menus=[menu(j) for j in range(1,8)]
ratios=[]
for p,data in zip(F,menus):
    m=p*p
    table={}
    for r,H in data.items():
        for s,J in data.items():
            k=s*pow(r,-1,p)%p
            fail=set.intersection(
                *({y*pow(x,-1,m)%m for y in J} for x in H))
            table[k]=table[k]&fail if k in table else fail
    assert len(table)==6 and set.union(*table.values())=={1,m-1}
    ratios.append(set(table))
print("all seven shallow-repair exceptions: exactly +/-1")

us=[prod(s) for s in product(*((1,q) for q in K))]
pairs={(v//gcd(v,u),u//gcd(v,u)) for u in us for v in us if v!=u}
counts=[len(pairs)]
for i,p in enumerate(F[:2]):
    pairs={(n,d) for n,d in pairs if n*pow(d,-1,p)%p in ratios[i]}
    counts.append(len(pairs))
assert counts==[80,2,0]
print("known-only repair projection",counts)

def norm(z):
    return z[0]**2+z[1]**2

def cj(z):
    return z[0],-z[1]

def mul(z,w):
    a,b=z
    c,d=w
    return a*c-b*d,a*d+b*c

def sub(z,w):
    return z[0]-w[0],z[1]-w[1]

def div(z,w):
    a,b=mul(z,cj(w))
    n=norm(w)
    assert a%n==b%n==0
    return a//n,b//n

def ggcd(z,w):
    while w!=(0,0):
        a,b=mul(z,cj(w))
        n=norm(w)
        z,w=w,sub(z,mul(w,((2*a+n)//(2*n),(2*b+n)//(2*n))))
    return z

def check_coords(g,f,d):
    assert mul(cj(g),f)==Xi and norm(g)==d
    u,r=divmod(h*d+norm(f),2)
    assert r==0 and u*u>2*b**4+25
    for z,t in ((mul((-153,104),g),b),(mul((153,104),g),c)):
        w=div(sub(mul(z,z),mul(f,f)),(2,0))
        assert norm(w)==u*u-t**4
    return u

scale=3**22608
assert gcd(*Xi)==scale
Q=tuple(x//scale for x in Xi)
D=1372393753*C2
d=ggcd(Q,(D,0))
assert norm(d)==D
g,f=cj(d),div(Xi,d)
wi,wo=ggcd(f,(K[-1],0)),ggcd(d,(353,0))
assert norm(wi)==K[-1] and norm(wo)==353
g1=mul(div(g,cj(wo)),cj(wi))
f1=mul(div(f,wi),wo)
D1=D//353*K[-1]
u0,u1=check_coords(g,f,D),check_coords(g1,f1,D1)
assert D%53==D1%53==35
assert (D%53**2,D1%53**2)==(1519,300)
assert mark(u0,5,53) and not mark(u0,5,53**2)
assert mark(u1,5,53**2)
assert (K[-1]*pow(353,-1,53**2)%(53**2)-1)//53==16
print("genuine Xi row-53 repair outside ordinary height",1519,300,16)

def merge(a,m,b,n):
    return a+m*((b-a)*pow(m,-1,n)%n),m*n

def ceil(a,b):
    return -(-a//b)

# Full-height CRT control. All rows use one common transfer.
coords=[(128,37,1),(3,1,1)]
for j,p in enumerate(F,1):
    m=p*p
    if j==6:
        r,H=next(iter(menus[j-1].items()))
        d=next(x for x in sorted(H) if x*(1+p)%m not in H)
        coords.append((m,d,1+p))
        continue
    if j==7:
        d=next(x for x in range(1,p) if x not in menus[j-1])
    else:
        r,H=next(iter(menus[j-1].items()))
        d=next(r+p*k for k in range(5) if r+p*k not in H)
    coords.append((m,d,1))
for p in I:
    d=next(x for x in range(1,p)
           if all((U(x,p)**2-pow(3,e,p))%p for e in L))
    coords.append((p,d,1))

x,t,M=0,0,1
for m,d,r in coords:
    x,M1=merge(x,M,d,m)
    t,_=merge(t,M,r-1,m)
    M=M1
den=16*M+1
num=den+t
assert den<num<17*M+1
V=isqrt(2*b**4+25)
J=isqrt(V*V-h*R)
lo,hi=ceil(V-J,h),(V+J)//h
x0=ceil(lo,den)
x=x0+(x-x0)%M
D,D1=den*x,num*x
assert lo<=D<D1<=hi and h*R>b**4
assert read(D%F[5],6,F[5]) and R%D and R%D1

def passrows(d):
    assert U(d,64)==27 and U(d,3)==2
    assert all((U(d,p)**2-pow(3,e,p))%p for p in I for e in L)
    return tuple(p for j,p in enumerate(F,1) if read(d%(p*p),j,p*p))

assert passrows(D)==F[:5] and passrows(D1)==F[:6]
print("formal-height repair, divisibility fails",passrows(D1))

# Original five-row witness in its D=13 chart.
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

r,j=3,-2
aa=2*blocks(19,(1,3,6,17,18,34,36,153,204,216,408,459,612,1224,3672))
bb=97*3**951*blocks(1,(432,816,912,2448,5168,139536))
aa,rem=divmod(aa,7)
assert rem==0 and A%aa==B%bb==0
ss,tt=A//aa,B//bb
x,y=div((r*ss-j*tt-13*(r*aa-j*bb),
         j*ss+r*tt-13*(j*aa+r*bb)),(26,0))
u=b*b+2*(x*x+y*y)
n=25+u*u
assert 25+b**4<n<=2*(25+b**4) and u%3==2 and u%64==27
for row,pair in ((4,((x,y),(x+r*aa-j*bb,y+j*aa+r*bb))),
                 (2,((x+r*aa,y+j*aa),(x-j*bb,y+r*bb)))):
    assert norm(mul((2,0),mul(*pair)))==u*u-3**L[row-1]
assert u%2**32==174009051
assert tuple(p for j,p in enumerate(F,1) if mark(u,j,p*p))==F[:5]
assert all((u*u-pow(3,e,p))%p for p in I for e in L)
assert not any(mark(u,j,p) for j,p in ((6,F[5]),(7,F[6])))
print("true ordinary-height five-row control",u%2**32,
      "both missing fail at base")
