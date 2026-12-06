from collections import defaultdict
from functools import cache
from itertools import product
from math import gcd, isqrt, lcm, prod

M,N=46189,11305
b,a=3**M,3**(2*N)
A,B=(b*b-a)//2,(b*b+a)//2
P=(73,1181,29,5501,53,956353,5301533)
C=(20748,45220,13260,184756,15708,20020,12540)
I=(7,11,19,23,31,101399)
F=prod(P[:5])
p,q=P[-2:]
Ds=sorted({x*x+y*y for x in range(11) for y in range(11)
           if gcd(x,y)==1 and 1<=x*x+y*y<=119 and (x*x+y*y)%6==1}
          -{13})
assert Ds==[1,25,37,61,73,85,97,109]
K=2*lcm(*Ds)*prod(P)
for i,d in enumerate(P,1):
    assert all(d%j for j in range(2,isqrt(d)+1))
    assert any((i&j).bit_count()%2 and pow(3,c,d)==1
               for j,c in enumerate(C,1))
assert A%16==0 and A%32!=0 and B%8==1

@cache
def cycl(g,d):
    z=3**(g*d)-1
    for e in range(1,d):
        if d%e==0:
            z,r=divmod(z,cycl(g,e))
            assert r==0
    return z

def vp(z,p):
    e=0
    while z%p==0:
        z//=p
        e+=1
    return e

def strip(z,ps):
    return z//prod(d**vp(z,d) for d in ps)

def tiles(g,ds,ps):
    return [(g*sum(gcd(j,d)==1 for j in range(1,d+1)),
             tuple(vp(z,p) for p in ps),strip(z,ps)%K)
            for d in ds for z in [cycl(g,d)]]

def states(items,n):
    S=[(0,(0,)*n,1,1)]
    for k,e,z in items:
        S=[r for h,f,x,y in S for r in
           ((h,f,x,y*z%K),(h+k,tuple(a+b for a,b in zip(f,e)),x*z%K,y))]
    return S

@cache
def directions(n,r,left):
    if 990*n>=1700*r or (25000*n<=3069*r if left else 4000*n<=99*r):
        return ()
    return tuple(D for D in Ds if
                 9801*(499**2*r**4+10**6*D*D*n**4)
                 <1836*10**7*D*n*n*r*r)

pow3=[1]
for j in range(2*N):
    pow3.append(3*pow3[-1]%K)

def crt(zs):
    return sum(z*(F//t)*pow(F//t,-1,t) for z,t in zip(zs,P))%F

keys={crt(zs) for zs in product((1,-1),repeat=5)}
assert len(keys)==32
R=tiles(1,[16*k for k in range(1,8722) if 8721%k==0],(2,17,97))
assert tuple(map(sum,zip(*(e for _,e,_ in R))))==(1,2,1)

@cache
def right_menu(e):
    h,t,j=e
    out=[]
    for i,k,delta in product(range(3),range(2),range(-12,11)):
        a,b=17**i*97**k,17**(2-i)*97**(1-k)
        n,r=a*3**max(delta,0),2**h*17**t*97**j*3**max(-delta,0)
        ds=directions(n,r,False)
        if ds:
            out.append((delta,a,b,ds))
    return out

bucket={D:(defaultdict(set),defaultdict(set)) for D in Ds}
for k,e,v,t in states(R,3):
    for delta,j,l,ds in right_menu(e):
        h=M+delta-k
        if not 0<h<2*N:
            continue
        v0,t0=v*j*pow3[h]%K,t*l*pow3[2*N-h]%K
        VV,TT=v0*v0%K,t0*t0%K
        for D in ds:
            Y=TT+D*D*VV
            Bp,Bq=bucket[D]
            tr=Y%(2*D*F)
            Bp[Y%(2*D*p)].add(tr)
            Bq[Y%(2*D*q)].add(tr)

@cache
def left_menu(e,delta):
    j,k,t,l=e
    rem=2**j*5**k*7**t*19**l
    out=[]
    for h,i,f,g in product((1,3),range(2),range(2),range(3)):
        a=2**h*5**i*7**f*19**g
        b=2**(4-h)*5**(1-i)*7**(1-f)*19**(2-g)
        ds=directions(a*3**max(delta,0),rem*3**max(-delta,0),True)
        if ds:
            out.append((a,b,ds))
    return out

def join(g):
    n=2*(M-N)//g
    left=tiles(g,[d for d in range(1,n+1) if n%d==0],(2,5,7,19))
    assert len(left)==32
    assert tuple(map(sum,zip(*(e for _,e,_ in left))))==(5,1,1,2)
    tail=defaultdict(list)
    for k,e,x,y in states(left[16:],4):
        tail[k].append((e,x,y))
    shifts=[d for d in range(-12,12) if (M+d)%g==0]
    count={D:[0]*5 for D in Ds}
    for k,e,x,y in states(left[:16],4):
        for delta in shifts:
            for f,z,t in tail.get(M+delta-k,()):
                u0=x*z%K
                s0=y*t*pow3[2*N]%K
                for a,b,ds in left_menu(tuple(c+d for c,d in zip(e,f)),delta):
                    u,s=u0*a%K,s0*b%K
                    UU,SS=u*u%K,s*s%K
                    for D in ds:
                        X=SS+D*D*UU
                        c=count[D]
                        c[0]+=1
                        for i,(r,Bk) in enumerate(zip((p,q),bucket[D]),1):
                            for sign in (2*D,-2*D):
                                for y0 in Bk.get((sign-X)%(2*D*r),()):
                                    c[i]+=1
                                    z=(X+y0)%(2*D*F)
                                    assert z%(2*D)==0
                                    if z//(2*D) in keys:
                                        c[i+2]+=1
    return count

want=[
    [11488507,1110670,145341],[7452188,55071,8367],
    [5647528,34922,11986],[3129924,32803,3462],
    [2756228,21783,1186],[1569434,11280,462],
    [1225630,4851,314],[536401,800,101]]
total={D:[0]*5 for D in Ds}
for g in (19,17,9):
    for D,got in join(g).items():
        total[D]=[a+b for a,b in zip(total[D],got)]
assert list(total.values())==[r+[0,0] for r in want]
print(total)

def blocks(g,ds,ps):
    return prod(strip(cycl(g,d),ps) for d in ds)

def literal(u,v,r,j):
    D=r*r+j*j
    assert gcd(r,j)==1 and A%u==B%v==0
    s,t=A//u,B//v
    x=r*s-j*t-D*(r*u-j*v)
    y=j*s+r*t-D*(j*u+r*v)
    assert x%(2*D)==y%(2*D)==0
    x,y=x//(2*D),y//(2*D)
    U=b*b+2*(x*x+y*y)
    Z=s*s+t*t+D*D*(u*u+v*v)
    assert 2*D*U==Z and b**4<U*U<=2*b**4+25
    for i,((aa,bb),(cc,dd)) in (
        (4,((x,y),(x+r*u-j*v,y+j*u+r*v))),
        (2,((x+r*u,y+j*u),(x-j*v,y+r*v)))):
        assert 4*((aa*cc-bb*dd)**2+(aa*dd+bb*cc)**2)==U*U-3**C[i-1]
    marks=[]
    for i,p in enumerate(P,1):
        res=[(U*U-pow(3,c,p*p))%(p*p) for c in C]
        if all(res) and all((z%p==0)==bool((i&j).bit_count()%2)
                            for j,z in enumerate(res,1)):
            marks.append(p)
    inert=tuple(p for p in I if any((U*U-pow(3,c,p))%p==0 for c in C))
    return U,Z,tuple(marks),inert

u=2*blocks(19,(2,4,6,8,9,12,18,24,34,51,54,72,108,136,306,459,918,1224,3672),(2,))
assert 250*u>=31*b
U,Z,r,i=literal(u,3**4084*blocks(1,(16,48,144,272,304,912,139536),(2,)),6,1)
assert (U%2**32,U%3,U%64,r,i)==(1730741291,2,43,P[:5],(11,))
assert [(U*U-pow(3,c,121))%121 for c in (C[0],C[4])]==[66,66]
U,Z,r,i=literal(u,3**4447*blocks(1,(48,816,139536),(2,17,97)),3,-8)
assert (U%2**32,U%73,U%64)==(1801797739,6,43)
assert Z%73==0 and Z%(146*73)==876
print("PASS")
