from functools import cache
from math import gcd, isqrt, prod

F = (73,1181,29,5501,53,956353,5301533)
I = (7,11,19,23,31,101399)
labels = (20748,45220,13260,184756,15708,20020,12540)
b,c = 3**46189,3**11305
B,C = b*b,c*c
A,S = (B-C)//2,(B+C)//2
assert gcd(A,S)==C and B>2*C

def mul(z,w):
    a,b=z
    c,d=w
    return a*c-b*d,a*d+b*c

def cj(z):
    return z[0],-z[1]

def sub(z,w):
    return z[0]-w[0],z[1]-w[1]

def norm(z):
    return z[0]**2+z[1]**2

def div(z,w):
    a,b=mul(z,cj(w))
    n=norm(w)
    assert a%n==b%n==0
    return a//n,b//n

def gg(z,w):
    while w!=(0,0):
        a,b=mul(z,cj(w))
        n=norm(w)
        q=((2*a+n)//(2*n),(2*b+n)//(2*n))
        z,w=w,sub(z,mul(w,q))
    return z

def gp(z,k):
    r=(1,0)
    while k:
        if k&1:
            r=mul(r,z)
        z=mul(z,z)
        k//=2
    return r

def v3(n):
    lo,hi=0,n.bit_length()+1
    while lo+1<hi:
        m=(lo+hi)//2
        if n%3**m:
            hi=m
        else:
            lo=m
    return lo

def strip2(w):
    k=0
    while norm(w)%2==0:
        k+=1
        w=div(w,(1,1))
    return w,k

def slope(m,n):
    assert m>0 and n>0 and gcd(m,n)==1
    assert S%m==A%n==0
    W=(S//m,A//n)
    assert C%gcd(*W)==0
    return W,(m*m+n*n)*norm(W)

def height(U):
    return b**4<U*U<=2*b**4+25

def recover(m,n,U):
    W,M=slope(m,n)
    assert height(U) and U*U>=M
    d=isqrt(U*U-M)
    assert d*d==U*U-M
    X,Y=U-d,U+d
    assert X>0 and X*Y==M

    k=v3(gcd(*W))
    W0,j=strip2(tuple(x//3**k for x in W))
    assert gcd(*W0)==1
    e=(X&-X).bit_length()-1
    f=v3(X)
    assert f%2==0 and f<=2*k
    X0=X//(2**e*3**f)
    coordinates=[]
    for direction,target in (((-m,n),-B),((m,n),C)):
        Z=mul(direction,W)
        assert Z[0]==target and norm(Z)==M
        H,i=strip2(direction)
        assert gcd(*H)==1 and e<=i+j
        d1=gcd(X0,norm(H))
        d2=X0//d1
        assert norm(W0)%d2==0
        pi,theta=gg(H,(d1,0)),gg(W0,(d2,0))
        assert (norm(pi),norm(theta))==(d1,d2)
        P=mul(mul(pi,theta),mul(gp((1,1),e),(3**(f//2),0)))
        Q=cj(div(Z,P))
        assert (norm(P),norm(Q))==(X,Y)
        w=div(sub(mul(P,P),mul(Q,Q)),(2,0))
        assert norm(w)==U*U-target*target
        coordinates.append(w)
    return coordinates,(X,Y),M

def mark(U,j,p):
    return all((v%p==0)==bool((i&j).bit_count()%2) and v!=0
               for i,e in enumerate(labels,1)
               for v in [(U*U-pow(3,e,p*p))%(p*p)])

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

# Original accepted witness in its D=13 construction.
aa=2*blocks(19,(1,3,6,17,18,34,36,153,204,216,408,459,612,1224,3672))
bb=97*3**951*blocks(1,(432,816,912,2448,5168,139536))
aa,rem=divmod(aa,7)
assert rem==0 and A%aa==S%bb==0
ss,tt=A//aa,S//bb
r,j=3,-2
x,y=div((r*ss-j*tt-13*(r*aa-j*bb),
         j*ss+r*tt-13*(j*aa+r*bb)),(26,0))
U=B+2*(x*x+y*y)
assert height(U) and U%3==2 and U%64==27
for label,pair in ((4,((x,y),(x+r*aa-j*bb,y+j*aa+r*bb))),
                   (2,((x+r*aa,y+j*aa),(x-j*bb,y+r*bb)))):
    assert norm(mul((2,0),mul(*pair)))==U*U-3**labels[label-1]
assert U%2**32==174009051
assert tuple(p for j,p in enumerate(F,1) if mark(U,j,p))==F[:5]
assert all((U*U-pow(3,e,p))%p for p in I for e in labels)

g=gcd(aa,bb)
m,n=bb//g,aa//g
_,_,M=recover(m,n,U)
print("five-row slope",m.bit_length(),n.bit_length(),
      "U mod 2^32",U%2**32)

# The same U in the accepted slope and in the fixed-Xi slope.
Wfixed,Mfixed=slope(153,104)
assert (U%11,M%11,Mfixed%11)==(8,4,1)
print("trace mod 11",U%11,M%11,Mfixed%11)

# Separate fixed-Xi split-weight control, with its own actual coordinates.
T=3**34884
L2=div((13*(T-1),4*(T+1)),(32,8))
assert norm(L2)%353==0
D=3**22614*(norm(L2)//353)
R=norm(Wfixed)
assert R%D==0
U2=(25*D+1369*(R//D))//2
_,xy,_=recover(153,104,U2)
assert height(U2) and U2%64==27 and U2%3==0
assert set(xy)=={25*D,1369*(R//D)}
print("fixed-Xi control",U2%64,U2%3)

assert 25*(B-C)**2>9*(2*B*B+25)
print("all ordinary-height slopes lie between 1/3 and 3")

# Independent check of the dyadic branches modulo 128.
assert A%32==16 and S*S%128==113
A128=A%128
states={j:set() for j in range(5)}
for m0 in range(1,128,2):
    x0=S*pow(m0,-1,128)%128
    for n0 in range(1,128):
        j=(n0&-n0).bit_length()-1
        if j>4:
            continue
        for y0 in range(128):
            if (n0*y0-A128)%128:
                continue
            d=(27**2-(m0*m0+n0*n0)*(x0*x0+y0*y0))%128
            states[j].add(d)
assert all(d%8==7 for j in (0,4) for d in states[j])
assert states[2]=={72}
assert all(d%32==4 for j in (1,3) for d in states[j])
print("dyadic trace branch",[j for j in states
                            if all(d%32==4 for d in states[j])])
