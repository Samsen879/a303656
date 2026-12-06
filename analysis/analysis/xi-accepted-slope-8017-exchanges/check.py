from functools import cache
from itertools import product
from math import gcd, isqrt, prod

F = (73,1181,29,5501,53,956353,5301533)
I = (7,11,19,23,31,101399)
E = (20748,45220,13260,184756,15708,20020,12540)
B,C = 3**92378,3**22610
A,S = (B-C)//2,(B+C)//2

def mul(z,w):
    a,b=z
    c,d=w
    return a*c-b*d,a*d+b*c

def norm(z):
    return z[0]**2+z[1]**2

def gg(z,w):
    while w!=(0,0):
        a,b=mul(z,(w[0],-w[1]))
        t=norm(w)
        q=((2*a+t)//(2*t),(2*b+t)//(2*t))
        p=mul(q,w)
        z,w=w,(z[0]-p[0],z[1]-p[1])
    return z

@cache
def phi(g,d):
    v=3**(g*d)-1
    ds=sorted({r for i in range(1,isqrt(d)+1) if d%i==0
               for r in (i,d//i)})
    for j in ds[:-1]:
        v,r=divmod(v,phi(g,j))
        assert r==0
    return v

def blocks(g,D):
    return prod(v//(v&-v) for d in D for v in [phi(g,d)])

# Original accepted five-row witness and both literal norm coordinates.
aa=2*blocks(19,(1,3,6,17,18,34,36,153,204,216,408,459,612,1224,3672))
bb=97*3**951*blocks(1,(432,816,912,2448,5168,139536))
aa,r=divmod(aa,7)
assert r==0 and A%aa==S%bb==0
ss,tt=A//aa,S//bb
r,j=3,-2
x,y=r*ss-j*tt-13*(r*aa-j*bb),j*ss+r*tt-13*(j*aa+r*bb)
assert x%26==y%26==0
x,y=x//26,y//26
U=B+2*(x*x+y*y)
assert B*B<U*U<=2*B*B+25
assert U%2**32==174009051 and U%3==2 and U%64==27
for label,pair in ((4,((x,y),(x+r*aa-j*bb,y+j*aa+r*bb))),
                   (2,((x+r*aa,y+j*aa),(x-j*bb,y+r*bb)))):
    assert norm(mul((2,0),mul(*pair)))==U*U-3**E[label-1]

def row(u,j,p):
    return all((v%p==0)==bool((i&j).bit_count()%2) and v!=0
               for i,e in enumerate(E,1)
               for v in [(u*u-pow(3,e,p*p))%(p*p)])

assert tuple(p for j,p in enumerate(F,1) if row(U,j,p))==F[:5]
assert all((U*U-pow(3,e,p))%p for p in I for e in E)

g=gcd(aa,bb)
m,n=bb//g,aa//g
W=(S//m,A//n)
M=(m*m+n*n)*norm(W)
s=isqrt(U*U-M)
assert s*s==U*U-M and B*B<M
X,Y=U-s,U+s
assert X*Y==M and X%2==Y%2==1 and (X%3,Y%3)==(1,0)
V=isqrt(2*B*B+25)
d=isqrt(V*V-M)
lo,hi=V-d,V+d
assert lo<=X<=Y<=hi

heads=[r for r in range(1,384,6)
       if ((X%128)*r+(Y%128)*pow(r,-1,128)-54)%128==0]
assert len(heads)==8

base=((1,6,67,72),(1,503,678,1180),(1,14,15,28),
      (1,2027,3474,5500),(1,16,37,52),
      (228788,449901,506452,727565),
      (553871,661532,4640001,4747662))
for j,(p,rs) in enumerate(zip(F,base),1):
    assert M%p and all(p%d for d in range(2,isqrt(p)+1))
    assert all((pow(3,e,p)==1)==bool((i&j).bit_count()%2)
               for i,e in enumerate(E,1))
    assert len(set(rs))==4 and all(0<r<p for r in rs)
    # Nonzero leading coefficient and four roots exhaust the quartic.
    assert all((((X%p)*r*r+Y%p)**2-4*r*r)%p==0 for r in rs)

def merge(rs,m,ss,n):
    v=pow(m,-1,n)
    return [a+m*((b-a)*v%n) for a in rs for b in ss],m*n

def reconstruct(r,N):
    a,b=r,N
    p0,p1,q0,q1=0,1,1,0
    while b:
        t,c=divmod(a,b)
        a,b=b,c
        p0,p1=p1,t*p1+p0
        q0,q1=q1,t*q1+q0
        n=r*q1-N*p1
        if n>0 and 2*n*q1<N and gcd(n*q1,N)==1:
            yield n,q1

# Independent exhaustive control for the continued-fraction routine.
for N in (47,105):
    want={r:set() for r in range(N)}
    for a in range(1,N):
        for b in range(1,(N-1)//(2*a)+1):
            if gcd(a,b)==1 and gcd(a*b,N)==1:
                want[a*pow(b,-1,N)%N].add((a,b))
    assert all(set(reconstruct(r,N))==v for r,v in want.items())

def physical(a,b,reads):
    return all(row((x*a*pow(b,-1,q)+y*b*pow(a,-1,q))*inv%q,j,p)
               for j,p,q,x,y,inv in reads)

jobs=[
    ((6,),1,(232274,4041,3050,0)),
    ((7,),1,(239870,3893,2936,0)),
    ((6,),8017,(232526,4082,3123,0)),
    ((7,),8017,(241410,4075,3025,0)),
    ((6,7),1,(1216741,16325,12280,0)),
]
hint=(26832721513,19363468117)
found=False
for extra,s,expected in jobs:
    rs,N=heads,384
    reads=[]
    for j in (*range(1,6),*extra):
        p=F[j-1]
        rs,N=merge(rs,N,base[j-1],p)
        q=p*p
        reads.append((j,p,q,X%q,Y%q,pow(2,-1,q)))
    assert len(rs)==len(set(rs))
    counts=[0]*4
    for r in rs:
        for a,b1 in reconstruct(s*r%N,N):
            b=s*b1
            if gcd(a,b)!=1:
                continue
            counts[0]+=1
            if not lo*b<=X*a<=hi*b:
                continue
            counts[1]+=1
            if not physical(a,b,reads):
                continue
            counts[2]+=1
            if extra==(7,) and s==1 and (a,b)==hint:
                assert (gcd(X,b),gcd(Y,a))==(8017,1)
                found=True
            if X%b==Y%a==0:
                counts[3]+=1
    assert tuple(counts)==expected
    print(extra,s,N,tuple(counts),flush=True)

assert found and all(8017%d for d in range(2,isqrt(8017)+1))
assert X%8017==0 and X%8017**2 and Y%8017
out=[gg(direction,(8017,0)) for direction in ((-m,n),(m,n))]
assert all(norm(w)==8017 for w in out)
assert norm(gg(W,(8017,0)))==1
print("actual outgoing prime",8017,out)

# Distinguish the accepted slope from the stripped fixed-Xi residuals.
T=3**34884
C1,r=divmod(185*(T*T+1)+306*T,26**2*17*2956614893)
C2,s=divmod(185*(T*T+1)-306*T,8**2*17*353*1093*3557)
assert r==s==0 and gcd(C1*C2,8017)==1
