from fractions import Fraction as F
from hashlib import sha256
from itertools import combinations
from math import gcd, isqrt, lcm, prod

A=3**540-3**113+7986363
t=5**10
g=[A]+[0]*19+[-1]+[0]*6+[1]
n=t**27-t**20+A
D=21**2*(100**2+173**2)
C,rem=divmod(n,D)
assert not rem and C.bit_length()==832 and n%2
assert n==3**540+5**270+7986363-3**113-5**200
assert gcd(n,27*t**26-20*t**19)==1 and gcd(C,2*D)==1
assert sha256(str(C).encode()).hexdigest()=="1d7133d0279c32a30104a1fa3bc341bd1ac849c382fde9819570c0aa9845d7d2"

def trim(xs,p):
    out=[x%p for x in xs]
    while out and out[-1]==0:
        out.pop()
    return out

def reduce_poly(a,b,p):
    out=trim(a,p)
    z=pow(b[-1],-1,p)
    while len(out)>=len(b):
        k=len(out)-len(b)
        v=out[-1]*z
        for j,w in enumerate(b):
            out[k+j]=(out[k+j]-v*w)%p
        out=trim(out,p)
    return out

def pgcd(a,b,p):
    while b:
        a,b=b,reduce_poly(a,b,p)
    z=pow(a[-1],-1,p)
    return [v*z%p for v in a]

def add(a,b):
    out=[0]*max(len(a),len(b))
    for i,v in enumerate(a):
        out[i]+=v
    for i,v in enumerate(b):
        out[i]+=v
    return out

def scale(a,k):
    return [v*k for v in a]

def multiply(a,b,p):
    raw=[0]*(len(a)+len(b))
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            raw[i+j]+=x*y
    return reduce_poly(raw,g,p)

def ppow(x,k,p):
    y=[1]
    for bit in bin(k)[2:]:
        y=multiply(y,y,p)
        if bit=="1":
            y=multiply(y,x,p)
    return y

def ev(f,x):
    acc=0
    for c in reversed(f):
        acc=acc*x+c
    return acc

for p,d in [(2,8),(5,10)]:
    assert pgcd(trim(g,p),trim([j*x for j,x in enumerate(g)][1:],p),p)==[1]
    seen=[]
    f=[0,1]
    for j in range(1,14):
        f=ppow(f,p,p)
        q=pgcd(trim(g,p),trim(add(f,[0,-1]),p),p)
        if q!=[1]:
            seen.append((j,len(q)-1))
    assert seen==[(d,d)]
    # The degree-d factor is irreducible; the remaining degree < 28
    # cannot split without another irreducible factor of degree <= 13.
    print("FIELD",p,d,27-d)

u=[t,-1]
def digits(x):
    return [(x>>j)&7 for j in range(0,81,3)]
x=digits(513794427461381121160503)
y=digits(2254133759375617868422420)
assert reduce_poly(add(add(multiply(x,x,8),multiply(y,y,8)),scale(u,-1)),g,8)==[]
xy=trim(add(x,y),2)
assert pgcd(trim(g,2),xy,2)==[1]
h=ppow(xy,lcm(2**8-1,2**19-1)-1,2)
assert multiply(xy,h,2)==[1]
for d in (8,16,32,64):
    err=add(add(multiply(x,x,2*d),multiply(y,y,2*d)),scale(u,-1))
    assert all(v%d==0 for v in err)
    kick=multiply([v//d for v in err],h,2)
    x,y=add(x,scale(kick,d//2)),add(y,scale(kick,d//2))
    assert reduce_poly(add(add(multiply(x,x,2*d),multiply(y,y,2*d)),scale(u,-1)),g,2*d)==[]
print("DYADIC lifted through 128 on both places")

q=17
mod=q**3
r,= (r for r in range(5,mod,q) if ev(g,r)%mod==0)
i,= (i for i in range(4,mod,q) if (i*i+1)%mod==0)
assert (r,i)==(3796,2928)
# Synthetic division Horner recurrence for the cofactor.
h=[g[-1]]
for c in g[-2:0:-1]:
    h.append((c+r*h[-1])%mod)
h=h[::-1]
assert ev(g,r)%mod==0
e=scale(h,pow(ev(h,r),-1,mod))
assert reduce_poly(add(multiply(e,e,mod),scale(e,-1)),g,mod)==[]
other=add([1],scale(e,-1))
left=add(scale(e,q*q),scale(other,q))
right=multiply(u,add(e,scale(other,q)),mod)
xx=scale(add(left,right),pow(2,-1,mod))
yy=scale(add(left,scale(right,-1)),pow(2*i,-1,mod))
assert reduce_poly(add(add(multiply(xx,xx,mod),multiply(yy,yy,mod)),scale(u,-q*q)),g,mod)==[]
assert (ev(xx,r)+i*ev(yy,r))%(q*q)==0
lam=(t-r)*pow(2,-1,q)%q
assert lam==2
assert trim(xx,q)==trim(scale(e,lam),q) and trim(yy,q)==trim(scale(e,lam*i),q)
print("AUX",q,53,r,i,lam)

# Determinant norm of theta+i in the basis (1,theta,theta^2).
# Multiplication by theta has columns (0,1,0),(0,0,1),(2,0,0).
def norm_theta(a,b,m):
    return a**3+m*b**3

assert norm_theta(1,1,2)==3
def mul(z,w):
    a,b=z
    c,d=w
    return a*c-b*d,a*d+b*c
def conj(z):
    return z[0],-z[1]
def gn(z):
    return sum(a*a for a in z)
def gdiv(z,w):
    return tuple(F(a,gn(w)) for a in mul(z,conj(w)))
def exact(z,w):
    q=gdiv(z,w)
    assert all(v.denominator==1 for v in q)
    return tuple(map(int,q))
def gg(z,w):
    while w!=(0,0):
        q=tuple(round(x) for x in gdiv(z,w))
        z,w=w,tuple(a-b for a,b in zip(z,mul(q,w)))
    return z
def drop(z,d):
    h=gg(z,d)
    w=exact(z,mul(h,conj(exact(d,h))))
    assert gn(w)*gn(d)==gn(z)
    return w
z=(2,-1)
d=(2,1)
assert gn(drop(mul(mul(z,z),z),mul(d,d)))==5
z1=mul(mul((7,0),(1,1)),mul(mul(z,z),mul((3,2),(3,2))))
d1=mul(mul((7,0),(1,1)),mul(d,(3,-2)))
assert gn(drop(z1,d1))==65
print("GAUSSIAN recovery tested with opposed split, inert and ramified factors")

# Independent reconstruction of the literal #1549 target. This is separate
# from the archived full panel replay.
cs=(20748,45220,13260,184756,15708,20020,12540)
ps=(73,1181,29,5501,53,956353,5301533)
lim=101399
prime=bytearray(b"\1")*(lim+1)
prime[:2]=b"\0\0"
for p in range(2,isqrt(lim)+1):
    if prime[p]:
        prime[p*p:lim+1:p]=b"\0"*(((lim-p*p)//p)+1)
k=8732953510580026147810689787569370037240378698023
M=2*prod(p*p for p in ps)
for p in range(3,lim+1,4):
    if not prime[p]:
        continue
    aa=[pow(3,j//2,p) for j in cs]
    bad={v%p for a in aa for v in (a,-a)}
    pick=next(j for j in range(15) if (aa[3]+2*j*j)%p not in bad)
    k=(k+M*((pick-k)*pow(M,-1,p)%p))%(M*p)
    M*=p
assert M.bit_length()==73201 and k.bit_length()==73200
b=3**46189
aa=[3**(j//2) for j in cs]
U=b*b+2*k*k
H=25+b**4
N=25+U*U
assert H<N<2*H and N-H==(2*k*b)**2+(2*k*k)**2
R=[(U-a)*(U+a) for a in aa]
p=86975743
assert all(p%d for d in range(2,isqrt(p)+1)) and p%4==3
assert (U-aa[1])%(p*p)==86697693*p and (U+aa[1])%p
assert R[1]%(p*p)==11241147*p
def vp(n,p):
    k=0
    while n%p==0:
        n//=p
        k+=1
    return k,n
Frows=[]
for j,r in enumerate(R,1):
    assert vp(r,2)[0]==3
    for i,p0 in enumerate(ps,1):
        assert vp(r,p0)[0]==((i&j).bit_count()&1)
    Frows.append(r//(8*prod(p0 for i,p0 in enumerate(ps,1) if (i&j).bit_count()&1)))
assert {gcd(a,b) for a,b in combinations(Frows,2)}=={5,65,85,81185}
shared=(5,13,17,1249)
assert all(any(vp(r,j)[0]&1 for r in R) for j in shared)
parts=[]
for a in aa:
    for v in (U-a,U+a):
        for p0 in (2,3,*ps,*shared):
            _,v=vp(v,p0)
        parts.append(v)
assert all(gcd(a,b)==1 for a,b in combinations(parts,2))
named={0:(4729,),1:(821,),2:(p,),3:(2557,41221),8:(32569,),11:(36877,)}
known={p0 for vals in named.values() for p0 in vals}
assert len(known)==7 and not known.intersection({2,3,*ps,*shared})
for j,v in enumerate(parts):
    for p0 in named.get(j,()):
        assert all(p0%d for d in range(2,isqrt(p0)+1))
        a,v=vp(v,p0)
        assert a==1
    if j==6:
        assert v==k*k
    else:
        assert isqrt(v)**2!=v and all(v%p0 for p0 in known)
assert len(shared)+len(known)+13==24
print("FANO literal split valuations",49,"odd inert",p,1,"external odd support >=",24)
