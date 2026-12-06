from math import isqrt
from fractions import Fraction as Q

R = 118536220448448324881040462661376648365814827955343742729008547426606854213992029455971221942850
M = 197610034105217857451706326510187516317533805946797985624389579928079576190362591495983225792027600
beta = (9,4)

def prime(p):
    return p>1 and all(p%d for d in range(2,isqrt(p)+1))

def mul(a,b,q):
    y,w=a
    u,v=b
    return (y*u+5*w*v)%q,(y*v+w*u)%q

def power(n,q):
    a,b=(1,0),beta
    while n:
        if n&1:
            a=mul(a,b,q)
        b=mul(b,b,q)
        n//=2
    return a

def t(z):
    return 500*z**4+180*z*z

def shifted(k,q):
    z=power(R+M*k,q)[1]*pow(5,-1,q)%q
    return t(z),(50*z*z+9)%q

# The 47 original negatives and two extra controls.
ps=[4259,167,103,179,7,23,479,419,19,3,31,463,7,887,3,11,67,3,59,7,
    163,431,439,3,19,283,3,907,499,1439,23,1319,3,7,359,3,11,1907,787,7]
dyadic={24,27,28,30,31,38,39,43,44}
odd=[(2,73),(1,1),(1,8)]+[(1,o) for o in (32,34,36,37,40,41,42)]
odd += [(2,o) for o in range(-31,90,4) if o!=73]
assert len(odd)==len(set(odd))==len(ps)==40
assert 9**2-5*4**2==1 and 0<R<M and R%4==2 and M%4==0
assert power(R,100)==power(M,100)==(1,0)
assert power(R//2,25)==(24,0) and power(M//2,25)==(1,0)
assert all((x//(x&-x))%4==3 and 4*(x&-x)<=64 for x in dyadic)
for (c,o),p in zip(odd,ps):
    q=p*p
    assert prime(p) and p%4==3 and power(M,q)==(1,0)
    v=(c*shifted(0,q)[0]+o)%q
    assert v and v%p==0
    if (c,o)==(2,73):
        assert p==4259 and v==p*4017

def reduced(delta):
    out=[]
    for a in range(1,isqrt(delta//3)+1):
        for b in range(-a,a+1):
            if (b*b+delta)%(4*a):
                continue
            c=(b*b+delta)//(4*a)
            if a<=c and (b>=0 or (a<c and abs(b)<a)):
                out.append((a,b,c))
    return out

assert reduced(71)==[(1,1,18),(2,-1,9),(2,1,9),(3,-1,6),
                     (3,1,6),(4,-3,5),(4,3,5)]
assert reduced(31)==[(1,1,8),(2,-1,4),(2,1,4)]

def form(f,r,s):
    a,b,c=f
    return a*r*r+b*r*s+c*s*s

def egcd(a,b):
    if b==0:
        return abs(a),1 if a>=0 else -1,0
    d,x,y=egcd(b,a%b)
    return d,y,x-(a//b)*y

def trace(X,delta):
    assert X>0 and X%2==1 and delta in (31,71)
    for f in reduced(delta):
        a,b,c=f
        S=isqrt(2*a*X//delta)
        for s in range(-S,S+1):
            B=isqrt(2*a*X-delta*s*s)
            lo=-((B+b*s)//(2*a))
            hi=(B-b*s)//(2*a)
            for r in range(lo,hi+1):
                A=form(f,r,s)
                if not 0<A<=X//2:
                    continue
                G=4*A*(X-A)-delta
                if G<0:
                    continue
                root=isqrt(G)
                if root*root!=G:
                    continue
                d,i,j=egcd(r,s)
                if d!=1:
                    continue
                b0=2*a*r*(-j)+b*(r*i-s*j)+2*c*s*i
                for y in (root,-root):
                    if (y-b0)%(2*A):
                        continue
                    k=(y-b0)//(2*A)
                    v=(-j+k*r,i+k*s)
                    assert r*v[1]-s*v[0]==1 and A+form(f,*v)==X
                    return 2*A-X,y
    return None

def reduced_class(a,b,c):
    while True:
        k=(a+b)//(2*a)
        b,c=b-2*a*k,c-b*k+a*k*k
        if a<=c:
            return a,abs(b) if a==c or abs(b)==a else b,c
        a,b,c=c,-b,a

def norm(xy):
    return xy[0]**2+xy[1]**2

def divide5(x,y):
    for s in (1,-1):
        a,b=2*x+s*y,2*y-s*x
        if a%5==b%5==0:
            return a//5,b//5
    raise AssertionError("norm not divisible by 5")

# Full decisions on small exact polynomial controls.
for z,o,delta in [(24,2,71),(4,2,71),(24,10,31)]:
    X=50*z*z+9
    assert X*X-delta==5*(t(z)+o)
    xy=trace(X,delta)
    print("small trace",z,o,xy)
    if (z,o)==(24,2):
        assert xy is not None and norm(divide5(*xy))==t(z)+o
    else:
        assert xy is None
assert (t(4)+2)%31**2==186
assert 268**2<1+125*24**2<269**2

# Exact modular controls at the two literal indices.
p,k=823,557
assert prime(p) and p%4==3
assert power(M,p*p)==(1,74070)
assert (shifted(0,p*p)[0]+2)%(p*p)==196*p
v,X=shifted(k,p**3)
assert (v+2)%p**3==241*p*p
x,y=p,477*p
assert (x*x+y*y-(X*X-71))%p**3==0
A=(X+x)*pow(2,-1,p**3)%p**3
C=(X-x)*pow(2,-1,p**3)%p**3
assert (4*A*C-y*y-71)%p**3==0
print("literal +2: k=0 rejected at 823; k=557 passes that place")

# Actual Pell controls outside the literal progression.
def exact(n):
    y,w=1,0
    for _ in range(n):
        y,w=9*y+20*w,4*y+9*w
    assert y*y-5*w*w==1 and w%5==0
    return y,w//5

_,z=exact(5)
assert z==83204 and (t(z)+2)%23**2==276
_,z=exact(10)
assert z==154800875592
X=50*z*z+9
for o,delta,xy,K in [
    (2,71,(-1165646244448800540766431,277253544756012970620707),(2,1,9)),
    (10,31,(-1134166262000897915355617,386351634416470326255719),(2,1,4)),
]:
    x,y=xy
    assert norm(xy)==X*X-delta==5*(t(z)+o)
    assert reduced_class((X+x)//2,y,(X-x)//2)==K
    out=divide5(x,y)
    assert norm(out)==t(z)+o
    print("off-progression Pell m=10",o,out,K)
assert (2*t(z)+73)%4259**2==12372775!=4259*4017

# Existing eight identities. Differences have degree at most four.
for z in range(5):
    x,y=20*z*z,10*z*z
    pairs=[(x-6*z,y+12*z),(x-4*z+2,y+8*z+1),(x+4,y+1),
           (x+3,y+3),(x+5,y-1),(x+2,y+5)]
    assert [norm(v)-t(z) for v in pairs]==[0,5,17,18,26,29]
    assert 4*(1+5*z*z)*(4+25*z*z)==t(z)+16
u,w,v=(10,20),(Q(4,5),Q(8,5)),(Q(-4,5),Q(2,5))
def dot(a,b):
    return sum(x*y for x,y in zip(a,b))
assert dot(u,u)==500 and dot(u,v)==dot(w,v)==0
assert 2*dot(u,w)+125*dot(v,v)==180 and dot(w,w)+dot(v,v)==4
for y in range(5):
    a,b=Q(-6*y*y+16*y+15,25),Q(-8*y*y-12*y+20,25)
    assert norm((a,b))==Q((2*y*y-1)**2+24,25)
assert (-6+16+15)%25==(-8-12+20)%25==0
print("eight positives, 47 negatives, e73 =",4259*4017)
