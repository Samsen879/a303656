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

def tm(q):
    z=power(R,q)[1]*pow(5,-1,q)%q
    return t(z)%q

def norm(a):
    return a[0]**2+a[1]**2

def conj(a):
    return a[0],-a[1]

# Unchanged negative CRT and exact e=73.
ps=[4259,167,103,179,7,23,479,419,19,3,31,463,7,887,3,11,67,3,59,7,
    163,431,439,3,19,283,3,907,499,1439,23,1319,3,7,359,3,11,1907,787,7]
dyadic={24,27,28,30,31,38,39,43,44}
odd=[(2,73),(1,1),(1,8)]+[(1,o) for o in (32,34,36,37,40,41,42)]
odd += [(2,o) for o in range(-31,90,4) if o!=73]
assert len(ps)==len(odd)==len(set(odd))==40
assert 9**2-5*4**2==1 and R%4==2 and M%4==0 and 0<R<M
assert power(R,100)==power(M,100)==(1,0)
assert power(R,3)[1]==0 and power(M,3)==(1,0)
assert power(R//2,25)==(24,0) and power(M//2,25)==(1,0)
assert all((o//(o&-o))%4==3 and 4*(o&-o)<=64 for o in dyadic)
for (c,o),p in zip(odd,ps):
    q=p*p
    assert prime(p) and p%4==3 and power(M,q)==(1,0)
    v=(c*tm(q)+o)%q
    assert v and v%p==0
    if (c,o)==(2,73):
        assert p==4259 and v==p*4017

assert tm(13)==8 and (tm(7)+9)%7==3
assert all(power(M,p)==(1,0) and
           pow((tm(p)+o)%p,(p-1)//2,p)==p-1
           for p,o in ((13,0),(7,9),(7,25)))

# Sieve on the displacement alone.
def split_support(n):
    while n%2==0:
        n//=2
    p=3
    while p*p<=n:
        if n%p==0:
            if p%4==3:
                return False
            while n%p==0:
                n//=p
        p+=2
    return n%4!=3

S=[q for q in range(1,100001,3)
   if (q%8==1 or q%16==4 or q%32==8) and split_support(q)]
counts=[len(S)]
for p,A in [(13,17),(89,3349),(197,22106),(2129,231891),(4259,8554174),
            (1907,534882),(1439,1278538),(907,758696),(887,152139),
            (787,231738),(719,217032),(463,141932)]:
    mod=p*p
    assert prime(p) and power(M,mod)==(1,0) and (tm(mod)+9)%mod==A
    qr={x*x%p for x in range(1,p)}
    def passes(q):
        d=(q*A-4*(q-1)**2)%mod
        return d==0 or d%p in qr
    S=[q for q in S if passes(q)]
    counts.append(len(S))
assert counts==[4347,2034,992,488,246,134,65,31,12,5,2,2,0]
print("displacement sieve:",counts)

def divg(a,b):
    x,y=a
    u,v=b
    n=norm(b)
    r=(2*(x*u+y*v)+n)//(2*n)
    s=(2*(y*u-x*v)+n)//(2*n)
    return (r,s),(x-r*u+s*v,y-r*v-s*u)

def recover(T,q,J):
    assert T%2==0 and q>0 and J*J+4==q*(T+17-4*q)
    U=(2,J)
    G,V=(q,0),U
    while V!=(0,0):
        G,V=V,divg(G,V)[1]
    assert norm(G)==q
    v=conj(G)
    w,rem=divg(U,G)
    assert rem==(0,0)
    a=tuple(x-2*y for x,y in zip(w,v))
    b=tuple(x+2*y for x,y in zip(w,v))
    assert (norm(a),norm(b))==(T+9,T+25)
    return a,b

# Exact small polynomial controls, outside the literal progression.
assert recover(0,4,0)==((-3,0),(5,0))
T=t(12)
a,b=(1323,2940),(3163,624)
assert (norm(a),norm(b))==(T+9,T+25)
assert tuple((y-x)//4 for x,y in zip(a,b))==(460,-579)
assert tuple(map(norm,recover(T,546841,2118417)))==(T+9,T+25)
assert norm((2892,12555))==t(24)+9 and (t(24)+25)%121==33
assert norm((17600,78555))==t(60)+25 and (t(60)+9)%121==55
print("small positive:",T,a,b)

# Existing eight identities. Polynomial differences have degree <=4.
for z in range(5):
    x,y=20*z*z,10*z*z
    pairs=[(x-6*z,y+12*z),(x-4*z+2,y+8*z+1),(x+4,y+1),
           (x+3,y+3),(x+5,y-1),(x+2,y+5)]
    assert [norm(v)-t(z) for v in pairs]==[0,5,17,18,26,29]
    assert (10*z*z+3)*(50*z*z+3)==t(z)+9
    assert (50*z*z+9)**2+44==5*(t(z)+25)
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
