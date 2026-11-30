from collections import Counter, defaultdict
from fractions import Fraction as F
from functools import cache
from itertools import product
from math import gcd, isqrt

J = 78013467072450
D = 661
E = (16421658242965910275055840472270471049,
     638728478116949861246791167518480580)
assert E[0]**2-D*E[1]**2 == 1

@cache
def fac(n):
    f=[]
    p=2
    while p*p<=n:
        e=0
        while n%p==0:n//=p;e+=1
        if e:f.append((p,e))
        p+=1
    if n>1:f.append((n,1))
    return f

@cache
def divisors(n):
    out=[1]
    for p,e in fac(n):out=[d*p**j for d in out for j in range(e+1)]
    return out

@cache
def roots(p,e):
    if D%p==0:return []
    a=[r for r in range(p) if (r*r-D)%p==0];m=p
    for _ in range(1,2*e):
        if p==2:a=[r+j*m for r in a for j in (0,1) if ((r+j*m)**2-D)%(2*m)==0]
        else:a=[r+m*((D-r*r)//m*pow(2*r,-1,p)%p) for r in a]
        m*=p
    return a

def crt(h):
    m=1;rs=[0]
    for p,e in fac(h):
        q=p**(2*e);inv=pow(m,-1,q)
        rs=[r+m*((t-r)*inv%q) for r in rs for t in roots(p,e)]
        m*=q
        if not rs:break
    return rs

def dot(a,b):return a[0]*b[0]+a[1]*b[1]
def det(a,b):return a[0]*b[1]-a[1]*b[0]
def gauss(a,b):
    if dot(a,a)>dot(b,b):a,b=b,a
    while True:
        n=dot(a,a)
        m=(2*dot(a,b)+n)//(2*n)
        b=(b[0]-m*a[0],b[1]-m*a[1])
        if dot(b,b)>=n:return a,b
        a,b=b,a

grids=boxes=0
@cache
def primitive(h,L):
    global grids,boxes
    m=h*h;rr=crt(h)
    B=((2*L+2*h-1)//h).bit_length()
    S=1<<(2*B+10);R=isqrt(D*S*S)
    z=h*(S<<B); center=(6*z,-3*z)
    out=set()
    for r in rr:
        grids+=1
        U=1<<B
        a,b=(U*S*m,U*S*m),(U*(S*r+R),U*(S*r-R))
        for j in range(B):
            boxes+=1
            U,V=1<<(B-j),1<<(B+j)
            a,b=gauss(a,b)
            aa=dot(a,a)
            assert aa>=z*z
            k0=det(a,center)//(4*det(a,b))
            for k in (k0,k0+1):
                v=(center[0]-4*k*b[0],center[1]-4*k*b[1])
                l0=dot(a,v)//(4*aa)
                for l in (l0,l0+1):
                    X=(l*a[0]+k*b[0])//U
                    Y=(l*a[1]+k*b[1])//V
                    assert (X+Y)%(2*S)==(X-Y)%(2*R)==0
                    x,y=(X+Y)//(2*S),(X-Y)//(2*R)
                    if 0<=x<=L and y>0 and x*x-D*y*y==-m and gcd(x,y)==1:
                        out.update({(x,y),(-x,y)})
            a,b=(a[0]//2,2*a[1]),(b[0]//2,2*b[1])
    return tuple(sorted(out))

def lattice_seeds(delta,xmax):
    return [(g*x,g*y) for h in divisors(delta) for g in [delta//h]
            for x,y in primitive(h,xmax//g)]

def cf(d):
    a0=isqrt(d)
    assert a0*a0<d
    m,t,a=0,1,a0
    p0,p1,q0,q1=0,1,1,0
    while True:
        p0,p1=p1,a*p1+p0
        q0,q1=q1,a*q1+q0
        yield p1,q1
        m=t*a-m
        t=(d-m*m)//t
        a=(a0+m)//t

@cache
def unit(d):
    return next((p,q) for p,q in cf(d) if p*p-d*q*q==1)

def compressed(d,delta,Xmax):
    Ymax=isqrt((Xmax*Xmax+delta*delta)//d)
    S=isqrt(delta**4//d)+1
    out=set()
    c=cf(d)
    h,k=1,0
    p,q=next(c)
    blocks=tests=0
    while q<=Ymax:
        pp,qq=next(c)
        assert abs(p*k-q*h)==1
        if q<qq:
            A=p*p-d*q*q
            B=p*h-d*q*k
            blocks+=1
            for s in range(-S,S+1):
                tests+=1
                D=d*s*s-A*delta*delta
                if D<0:continue
                t=isqrt(D)
                if t*t!=D:continue
                for z in {t,-t}:
                    if (z-s*B)%A:continue
                    r=(z-s*B)//A
                    x,y=r*p+s*h,r*q+s*k
                    if 0<=x<=Xmax and q<=y<qq and y<=Ymax:
                        assert x*x-d*y*y==-delta*delta
                        out.update({(x,y),(-x,y)})
        h,k=p,q
        p,q=pp,qq
    return sorted(out),blocks,tests

def old_bound(d,delta):
    p,_=unit(d)
    return delta*(isqrt(2*p)+1)//2+1
def sf(n):
    e=1
    for p in range(2,isqrt(n)+1):
        while n%(p*p)==0:n//=p*p;e*=p
    return n,e

@cache
def seeds(d,delta):
    return compressed(d,delta,old_bound(d,delta))[0]

S = 1 << 96
def log_series(x):
    assert 1 <= x <= 2
    r = (x-1)/(x+1)
    term, z = r, F(0)
    for j in range(48):
        z += 2*term/(2*j+1)
        term *= r*r
    return z, z + 2*term/(97*(1-r*r))

def enclose(pair):
    a,b = pair
    return a*S//1, -(-b*S//1)

ln2 = log_series(F(2))
L2 = enclose(ln2)
L5 = enclose(tuple(2*u+v for u,v in zip(ln2,log_series(F(5,4)))))

@cache
def logunit(p):
    a=p*S+isqrt((p*p-1)*S*S)
    k=a.bit_length()-1-96
    return enclose((k*ln2[0]+log_series(F(a,S<<k))[0],
                    k*ln2[1]+log_series(F(a+1,S<<k))[1]))

def window(J,B,delta,p):
    R=B.bit_length()-delta.bit_length()
    if (B<<max(-R,0)) < (delta<<max(R,0)):
        R-=1
    a,b=logunit(p)
    Nlo=J*L5[0]+R*L2[int(R<0)]
    K=R+3
    Nhi=J*L5[1]+K*L2[int(K>=0)]
    assert Nlo>0 and a>0
    return range(max(0,-(-(2*Nlo-b)//(2*b))), (2*Nhi+a)//(2*a)+1)

def mul(a,b,d,q):
    x,y=a; u,v=b
    return (x*u+d*y*v)%q,(x*v+y*u)%q

def power(u,n,d,q):
    s=(1,0)
    while n:
        if n&1:
            s=mul(s,u,d,q)
        n//=2
        u=mul(u,u,d,q)
    return s

def reject(J,B,delta,d,eps,rows,cs,K):
    if not rows:
        return 0,0,0,None
    ns=window(J,B,delta,eps[0])
    q=5**K
    probe=[(n,a,mul(a,power0,d,q)[0]) for n in ns
           for power0 in [power(eps,n,d,q)] for a in rows]
    previous=None
    for j in range(1,K+1):
        m=5**j
        residues={c%m for c in cs}
        survivors=[(n,a,x) for n,a,x in probe if x%m in residues]
        if not survivors:
            return j,len(ns),len(probe),previous
        previous=survivors[0]
    raise AssertionError((B,delta,cs,previous))

def groups661(H):
    filters=[(m,pow(5,J,m),{x*x%m for x in range(m)})
             for m in (64,3,7,11,13,17,19)]
    g=defaultdict(set)
    stats=Counter()
    for x,y in product(range(-H,H+1),repeat=2):
        A=x*x+y*y
        if isqrt(A)**2==A:continue
        stats['nonsquare']+=1
        delta=abs(6*x-25*y)
        if not delta:
            stats['collinear']+=1
            continue
        if not good(A):continue
        stats['5-good']+=1
        C=25*x+6*y
        if all((A+2*C*q+661*q*q)%m in sq for m,q,sq in filters):
            g[661,delta].add(C)
            stats['filtered']+=1
    assert stats == dict(nonsquare=1044808, collinear=40, **{'5-good':373544}, filtered=3308)
    return g

def groups100():
    g=defaultdict(set)
    total=active=0
    squares={j*j for j in range(101)}
    for A,B in product(range(2,101),repeat=2):
        if A in squares or B in squares:continue
        for C in range(-isqrt(A*B-1),isqrt(A*B-1)+1):
            delta=isqrt(A*B-C*C)
            if delta*delta!=A*B-C*C:continue
            total+=1
            if good(A):
                active+=1
                g[B,delta].add(C)
    assert (total,active)==(9422,2312)
    return g

def good(A):
    while A%25==0:A//=25
    return A%5 in (1,4)


def verify(groups, large):
    deps, widths = Counter(), Counter()
    seed_count = incidence = probes = 0
    for (B,delta),cs in sorted(groups.items()):
        assert max(delta,max(map(abs,cs))) < 20000 and B >= 2 and J >= 8
        if large:
            d, eps = D, E
            rows = lattice_seeds(delta, delta*((isqrt(2*E[0])+2)//2+1))
        else:
            d,_ = sf(B)
            eps,rows = unit(d),seeds(d,delta)
        assert all(y>0 and x*x-d*y*y == -delta*delta for x,y in rows)
        j,w,c,_ = reject(J,B,delta,d,eps,rows,cs,8)
        deps[j]+=1
        widths[w]+=1
        seed_count+=len(rows)
        incidence+=len(rows)*len(cs)
        probes+=c
    out=(len(groups),sum(map(len,groups.values())), seed_count, incidence, probes,
         tuple(sorted(widths.items())),tuple(deps[j] for j in range(9)))
    print(out)
    return out

def controls():
    assert list(window(4,5,12,9)) == [2]
    assert mul((6,6),power((9,4),2,5,100000),5,100000) == (3126,1398)
    assert 29+2*625+5*625**2 == 1398**2
    x,y = 90,-282
    assert (x*x+y*y,25*x+6*y,abs(6*x-25*y)) == (87624,558,7590)
    n = 1453471151205
    a = (1554367423047867,60457885791357)
    assert a[0]**2-661*a[1]**2 == -7590**2
    assert list(window(J,661,7590,E[0])) == [n]
    assert power(E,2,661,5)==(1,0) and power(E,2,661,25)[1]%25 != 0
    assert mul(a,E,661,5)[1] != 0
    q=5**8
    def trace(i):
        return mul(a,power(E,i,661,q),661,q)[0]
    assert trace(n)==558+5**7
    assert trace(n+2*5**6)==558
    # Native critical phase with two roots, checked by a direct orbit oracle.
    B,delta,d,eps = 50,2,2,(3,2)
    ns = list(window(J,B,delta,eps[0]))
    assert ns == [71228496880318,71228496880319,71228496880320]
    step = power(eps,6,d,q)
    xy = mul((-2,2),power(eps,5,d,q),d,q)
    assert step[0]%5==1 and step[1]%5==0 and step[1]%25!=0
    assert xy[0]%5==36%5 and xy[1]%5==0
    assert (36**2+delta**2)//(d*5**2)==26
    roots=[]
    for t in range(5**6):
        if xy[0]==36:
            roots.append(t)
        xy=mul(xy,step,d,q)
    assert roots==[9471,13965]
    assert (ns[1]-5)//6%5**6==6094
    print("positive index 2; native regular and two-root controls pass")

if __name__ == '__main__':
    controls()
    assert verify(groups100(),False)==(954,2312,2644,6372,3852,
        ((0,245),(1,351),(2,336),(3,22)),(245,103,205,224,137,32,3,3,2))
    assert verify(groups661(512),True)==(2519,3307,75072,127232,75072,
        ((1,2519),),(0,490,386,705,637,222,60,17,2))
