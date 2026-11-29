from math import isqrt
from fractions import Fraction as Q

R = 118536220448448324881040462661376648365814827955343742729008547426606854213992029455971221942850
M = 197610034105217857451706326510187516317533805946797985624389579928079576190362591495983225792027600
beta = (9,4)

def prime(p):
    return p>1 and all(p%d for d in range(2,isqrt(p)+1))

def mul(a,b,q):
    y,w = a
    u,v = b
    return (y*u+5*w*v)%q,(y*v+w*u)%q

def power(n,q):
    a,b = (1,0),beta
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

# Existing CRT. 38 odd-prime gates, nine dyadic gates, two extra controls.
ps=[4259,167,103,179,7,23,479,419,19,3,31,463,7,887,3,11,67,3,59,7,
    163,431,439,3,19,283,3,907,499,1439,23,1319,3,7,359,3,11,1907,787,7]
dyadic={24,27,28,30,31,38,39,43,44}
odd=[(2,73),(1,1),(1,8)]+[(1,o) for o in (32,34,36,37,40,41,42)]
odd += [(2,o) for o in range(-31,90,4) if o!=73]
assert len(ps)==len(odd)==len(set(odd))==40
assert 9**2-5*4**2==1 and 0<R<M and R%4==2 and M%4==0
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

assert power(M,7)==power(M,17)==(1,0)
assert (tm(7)+17)%7==4 and (tm(17)+17)%17==14
assert tm(81)==0

def pell_orbit(a,c,p,T):
    # c=1 uses (J,h)=(2*a,2); c=4 uses (J,h)=(a,1).
    # U+V sqrt(D) is epsilon^2.
    assert c in (1,4)
    D=(a*a+c)%p
    if c==1:
        start=(2*a%p,2%p)
        U,V=(2*a*a+1)%p,2*a%p
    else:
        start=(a%p,1)
        half=pow(2,-1,p)
        U,V=(a*a+2)*half%p,a*half%p
    j,h=start
    rows=[]
    while True:
        assert (j*j-D*h*h)%p==(-4)%p
        rows.append((j,h,(T*T-16*D*h*h)%p))
        j,h=(U*j+D*V*h)%p,(V*j+U*h)%p
        if (j,h)==start:
            return rows

for a in (5,12):
    rows=pell_orbit(a,1,17,14)
    assert len(rows)==4 and {r for j,h,r in rows}=={11}
    assert pow(11,8,17)==16
print("a^2+1 family: four orbit residues, discriminant 11 mod 17")

for p,T,passed in [(7,4,[0,3,4,7]),(17,14,[1,2,5,6])]:
    qr={x*x%p for x in range(p)}
    for a in (3,p-3):
        rows=pell_orbit(a,4,p,T)
        assert len(rows)==8
        assert [n for n,(j,h,r) in enumerate(rows) if r in qr]==passed
    print("a^2+4 family:",p,passed)
assert not {0,3,4,7}&{1,2,5,6}

# Same assigned squarefree kernels, local hits on the literal targets.
d,e=193,13*193
assert prime(d) and prime(13) and e==2509
for p,T,x in [(7,4,2),(17,14,1)]:
    q=d*x*x%p
    C=(T-4*q)%p
    j2=(q*C-4)%p
    assert q*C%p
    assert pow(C*pow(e,-1,p)%p,(p-1)//2,p)==1
    assert pow(j2,(p-1)//2,p)==1
# At 2 and 3 put q=1, C=t+13 and J^2=t+9.
assert d%8==1 and e%8==13%8
assert d%3==e%3==13%3==1 and tm(81)==0
print("13: same assigned kernels pass locally at 2,3,7,17")

# Explicit unbounded families, without squarefreeness assumptions.
assert 12%4==0 and 12%17 in (5,12) and 12%3==0
assert 204%4==204%17==204%3==0
assert 3%2==1 and 714%2==714%7==714%17==714%3==0

# True integer pair off the literal CRT, from the a^2+4 family.
a=1635
T=a*a+8
assert a%2==1 and a%7 in (3,4) and a%17 in (3,14)
assert (T-17)%64==0 and a%3==0
assert a*a==T-17+9 and a*a+4*4==T-17+25
assert a*a+4==1*(T-4)
assert (T%7,T%17)!=(4,14)
print("off-progression integer positive:",T-17,(a,0),(a,4))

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
