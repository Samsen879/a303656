from math import isqrt, gcd
from fractions import Fraction as Q

R=118536220448448324881040462661376648365814827955343742729008547426606854213992029455971221942850
M=197610034105217857451706326510187516317533805946797985624389579928079576190362591495983225792027600
I, beta = (1,0),(9,4)

def prime(p):
    return p>1 and all(p%d for d in range(2,isqrt(p)+1))

def mul(a,b,q):
    y,w=a
    u,v=b
    return (y*u+5*w*v)%q,(y*v+w*u)%q

def inv(a,q):
    return a[0],-a[1]%q

def power(a,n,q):
    b=I
    while n:
        if n&1:
            b=mul(b,a,q)
        a=mul(a,a,q)
        n//=2
    return b

def at(n,q):
    return power(beta,n,q)

def param(s,q):
    d=pow(1-5*s*s,-1,q)
    return (1+5*s*s)*d%q,2*s*d%q

def t(z):
    return 500*z**4+180*z*z

def target(U,q):
    return t(U[1]*pow(5,-1,q)%q)%q

ps=[4259,167,103,179,7,23,479,419,19,3,31,463,7,887,3,11,67,3,59,7,
    163,431,439,3,19,283,3,907,499,1439,23,1319,3,7,359,3,11,1907,787,7]
dy={24,27,28,30,31,38,39,43,44}
odd=[(2,73),(1,1),(1,8)]+[(1,o) for o in (32,34,36,37,40,41,42)]
odd += [(2,o) for o in range(-31,90,4) if o!=73]
gates={(1,o) for o in dy}|(set(odd)-{(1,1),(1,8)})
assert len(gates)==47 and len(odd)==len(set(odd))==len(ps)==40
assert 9**2-5*4**2==1 and 0<R<M and R%4==2 and M%4==0
assert at(R,100)==at(M,100)==I
assert at(R//2,25)==(24,0) and at(M//2,25)==I
assert all((o//(o&-o))%4==3 and 4*(o&-o)<=64 for o in dy)
bad=dy|{o for c,o in odd if c==1}
for (c,o),p in zip(odd,ps):
    q=p*p
    assert prime(p) and p%4==3 and at(M,q)==I
    v=(c*target(at(R,q),q)+o)%q
    assert v and v%p==0
    if (c,o)==(2,73):
        assert (p,v)==(4259,17108403)
for p,O in [(3,(3,6,12,15,21,33)),(7,(13,20)),(11,(11,22))]:
    q=p*p
    assert at(M,q)==I
    for o in O:
        v=(target(at(R,q),q)+o)%q
        assert v and v%p==0
        bad.add(o)
assert len(bad)==28
sq64={j*j%64 for j in range(64)}
sums64={(a+b)%64 for a in sq64 for b in sq64}
bad|=set(range(45))-sums64
good={0,4,5,16,17,18,26,29}
assert len(bad)==33 and not bad&good
assert set(range(45))-bad-good=={2,9,10,25}

# offset, prime, chart parameter, sign, t mod p^2, odd order bound
rows=[(2,11,1,-1,20,55),(9,31,1,-1,146,465),
      (10,11,4,1,34,55),(25,179,1,-1,4808,15931)]
for e,p,s,sign,Z,h in rows:
    q=p*p
    assert prime(p) and p%4==3 and h%2==1
    U=mul((sign%q,0),param(s,q),q)
    assert target(U,q)==Z and (Z+e)%p==0 and (Z+e)%q!=0
    J=mul(U,inv(at(R,q),q),q)
    assert power(J,h,q)==power(at(M,q),h,q)==I
    for k in (0,1):
        L=at(R+M*k,q)
        V=mul(U,inv(L,q),q)
        assert power(V,h,q)==I
        for n in (1,2,4,128):
            y,w=power(V,pow(n,-1,h),q)
            assert gcd(y+1,p)==1
            s0=w*pow(y+1,-1,q)%q
            assert mul(L,power(param(s0,q),n,q),q)==U
    print("offset, prime, odd order bound:",e,p,h)

def norm(a,b):
    return a*a+b*b

# Differences are polynomials of degree <=4.
for z in range(5):
    x,y=20*z*z,10*z*z
    pairs=[(x-6*z,y+12*z),(x-4*z+2,y+8*z+1),(x+4,y+1),
           (x+3,y+3),(x+5,y-1),(x+2,y+5)]
    assert [norm(*v)-t(z) for v in pairs]==[0,5,17,18,26,29]
    assert 4*(1+5*z*z)*(4+25*z*z)==t(z)+16

# +4 uses u*z^2+w+v*Y with Y^2=1+125*z^2.
u,w,v=(10,20),(Q(4,5),Q(8,5)),(Q(-4,5),Q(2,5))
dot=lambda a,b:sum(x*y for x,y in zip(a,b))
assert dot(u,u)==500 and dot(u,v)==dot(w,v)==0
assert 2*dot(u,w)+125*dot(v,v)==180 and dot(w,w)+dot(v,v)==4

# +16 uses 2*(5*z+2*i)*(a+b*i) on the half-unit.
for y in range(5):
    a,b=Q(-6*y*y-16*y+15,25),Q(-8*y*y+12*y+20,25)
    assert norm(a,b)==Q((2*y*y-1)**2+24,25)
assert (-6+16+15)%25==(-8-12+20)%25==0
print("eight exact norm offsets",sorted(good))
print("47 negative rows; e73 residue",17108403)
