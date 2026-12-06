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

# Original 38 odd-prime gates, nine dyadic gates, two extra controls.
ps=[4259,167,103,179,7,23,479,419,19,3,31,463,7,887,3,11,67,3,59,7,
    163,431,439,3,19,283,3,907,499,1439,23,1319,3,7,359,3,11,1907,787,7]
dyadic={24,27,28,30,31,38,39,43,44}
odd=[(2,73),(1,1),(1,8)]+[(1,o) for o in (32,34,36,37,40,41,42)]
odd += [(2,o) for o in range(-31,90,4) if o!=73]
assert len(odd)==len(set(odd))==len(ps)==40
assert 9**2-5*4**2==1 and 0<R<M and R%4==2 and M%4==0
assert power(R,100)==power(M,100)==(1,0)
assert power(R,3)[1]==0 and power(M,3)==(1,0)
assert power(R//2,25)==(24,0) and power(M//2,25)==(1,0)
assert all((x//(x&-x))%4==3 and 4*(x&-x)<=64 for x in dyadic)
for (c,o),p in zip(odd,ps):
    q=p*p
    assert prime(p) and p%4==3 and power(M,q)==(1,0)
    v=(c*tm(q)+o)%q
    assert v and v%p==0
    if (c,o)==(2,73):
        assert p==4259 and v==p*4017

def Smod(p):
    u=power(R,p)[1]*pow(15,-1,p)%p
    return (3+150*u*u)%p

assert power(M,7)==power(M,17)==(1,0)
assert Smod(7)==1 and Smod(17)==8
assert (3+150*4**2)%32==3

def orbit(a,p,S):
    D=(a*a+1)%p
    U,V=(2*a*a+1)%p,2*a%p
    j,h=start=a%p,1
    qr={x*x%p for x in range(p)}
    rows,passes=[],[]
    while True:
        assert (j*j-D*h*h)%p==p-1
        r=(S*S-4*D*h*h)%p
        if r in qr:
            passes.append(len(rows))
        rows.append(r)
        j,h=(U*j+D*V*h)%p,(V*j+U*h)%p
        if (j,h)==start:
            return rows,passes

for a in (5,12):
    assert orbit(a,17,8)==([11]*4,[])
for p,S,aa,want in [(7,1,(3,4),[1,2,5,6]),(17,8,(7,10),[0,3,4,7])]:
    for a in aa:
        rows,flags=orbit(a,p,S)
        assert len(rows)==8 and flags==want
    print("single +9 orbit",p,want)
assert not {1,2,5,6}&{0,3,4,7}

# Same local kernel assignment (1,11882) at every named place.
D=109**2+1
assert D==2*13*457 and prime(457) and D%24==2
for p,q in [(7,2),(17,4)]:
    C=(Smod(p)-q)%p
    assert all(pow(r%p,(p-1)//2,p)==1 for r in
               (q,C*pow(D,-1,p),q*C-1))
# At 2 take q=9. At 3 take q=1.
assert ((3-9)//2)%8==(D//2)%8==5
assert (9*(3-9)-1)%8==1
assert (D%3,(-1)%3,(-2)%3)==(2,2,1)
print("D=11882: the same kernel assignment passes at 2,3,7,17")

def N(z):
    return z[0]**2+z[1]**2

def gmul(a,b):
    x,y=a
    u,v=b
    return x*u-y*v,x*v+y*u

def divg(a,b):
    x,y=a
    u,v=b
    n=N(b)
    r=(2*(x*u+y*v)+n)//(2*n)
    s=(2*(y*u-x*v)+n)//(2*n)
    return (r,s),(x-r*u+s*v,y-r*v-s*u)

def recover9(u,q,J):
    A,B=1+30*u*u,1+150*u*u
    S=3+150*u*u
    assert 0<q<S and q*(S-q)==J*J+1
    X=(1,J)
    g,r=(q,0),X
    while r!=(0,0):
        g,r=r,divg(g,r)[1]
    assert N(g)==q
    w,rem=divg(X,g)
    assert rem==(0,0)
    v=(g[0],-g[1])
    y=tuple(a+b for a,b in zip(w,v))
    z=tuple(a-b for a,b in zip(w,v))
    assert N(y)==5*A and N(z)==B
    for pi in ((2,1),(2,-1)):
        x,rem=divg(y,pi)
        if rem==(0,0):
            assert N(x)==A
            out=tuple(3*r for r in gmul(x,z))
            assert N(out)==t(3*u)+9
            return out
    raise AssertionError("missing prime above 5")

a=recover9(8,3578,-4643)
assert N(a)==t(24)+9 and (t(24)+25)%121==33
assert N((2892,12555))==t(24)+9
assert (t(60)+9)%121==55 and N((17600,78555))==t(60)+25
print("off-progression +9 control:",a)

# Existing eight positive identities. Differences have degree <=4.
def norm(x,y):
    return x*x+y*y

for z in range(5):
    x,y=20*z*z,10*z*z
    pairs=[(x-6*z,y+12*z),(x-4*z+2,y+8*z+1),(x+4,y+1),
           (x+3,y+3),(x+5,y-1),(x+2,y+5)]
    assert [norm(*v)-t(z) for v in pairs]==[0,5,17,18,26,29]
    assert 4*(1+5*z*z)*(4+25*z*z)==t(z)+16
u,w,v=(10,20),(Q(4,5),Q(8,5)),(Q(-4,5),Q(2,5))

def dot(a,b):
    return sum(x*y for x,y in zip(a,b))

assert dot(u,u)==500 and dot(u,v)==dot(w,v)==0
assert 2*dot(u,w)+125*dot(v,v)==180 and dot(w,w)+dot(v,v)==4
for y in range(5):
    a,b=Q(-6*y*y+16*y+15,25),Q(-8*y*y-12*y+20,25)
    assert norm(a,b)==Q((2*y*y-1)**2+24,25)
assert (-6+16+15)%25==(-8-12+20)%25==0
print("eight positives, 47 negatives, e73 =",4259*4017)
