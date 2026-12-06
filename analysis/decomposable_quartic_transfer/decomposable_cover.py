from math import gcd,isqrt

R=325711910198085528830610062016471656069548792375596036800256126308953374926215221730060151779947206951341890575036256
M=1094676699539239024746596407024893750462971190055258714090303594983547356450906265233693200632403762672822004586418400
ROWS=(
 (1,32,2467),(1,34,563),(1,36,443),(1,37,2143),(1,40,463),(1,41,283),
 (2,1,487),(2,5,307),(2,9,163),(2,13,331),(2,17,479),(2,25,151),
 (2,29,643),(2,37,227),(2,41,467),(2,45,787),(2,49,1051),(2,53,751),
 (2,61,431),(2,65,359),(2,73,4259),(2,81,347),(2,85,211),(2,89,587),
)
OLD={
 (1,32):47,(1,34):67,(1,36):43,(2,1):71,(2,5):79,
 (2,13):59,(2,17):103,(2,37):131,(2,53):83,(2,65):107,
 (2,81):127,(2,85):167,(2,89):139,
}
NEW={(2,29):179,(2,37):199,(2,41):191,(2,61):227}
SMALL=(3,7,11,19,23,31)
FORMS=[(1,d) for d in (24,27,28,30,31,32,34,36,37,38,39,40,41,42,43,44)]
FORMS += [(2,h) for h in range(-31,90,4)]
assert len(FORMS)==47

def prime(p):
    return p>1 and all(p%i for i in range(2,isqrt(p)+1))

def pell(e,m):
    def mul(a,b):
        x,y=a
        u,v=b
        return (x*u+250*y*v)%m,(x*v+y*u)%m
    a,b=(1,0),(39480499,2496966)
    while e:
        if e&1:
            a=mul(a,b)
        b=mul(b,b)
        e//=2
    return a

def crt(a,L,b,q):
    return a+L*((b-a)*pow(L,-1,q)%q)

def roots(n,p):
    x=pow(n%p,(p+1)//4,p)
    return {x,-x%p} if (x*x-n)%p==0 else set()

def tpoly(z):
    return 20*z*z*(z*z-1)

def candidate(t,p):
    return sorted(z for n in roots(1+t*pow(5,-1,p),p)
                  for z in roots((1+n)*pow(2,-1,p),p))

def norm_point(n,p,exclude=None):
    assert n%p
    for y in range(p):
        for x in sorted(roots(n-y*y,p)):
            if x and x!=exclude:
                x+=p*(((n-y*y-x*x)//p)*pow(2*x,-1,p)%p)
                return x,y
    raise AssertionError("missing unit coordinate")

witness={}
prior={}
for c,h,pell_p in ROWS:
    p=OLD.get((c,h),pell_p)
    q=p*p
    if p==pell_p:
        y,w=pell(R,q)
        Z=2*y*w%q
        target=(500*Z**4+180*Z*Z)%q
        assert pell(M,q)==(1,0)
    else:
        target=(p-h)*pow(c,-1,q)%q
    assert prime(p) and p%4==3 and (c*target+h)%p==0 and (c*target+h)%q
    prior[c,h]=(p,target)
    zs=candidate(target,p)
    if (c,h) in NEW:
        assert not zs
        p=NEW[c,h]
        q=p*p
        target=(p-h)*pow(c,-1,q)%q
        zs=candidate(target,p)
    assert prime(p) and p%4==3 and target%p
    z=zs[0]
    z+=p*(((target-tpoly(z))//p)*pow(40*z*(2*z*z-1),-1,p)%p)
    assert (tpoly(z)-target)%q==0 and (z*z-1)%p
    witness[c,h]=(p,target,z%q)
assert sum(prior[k]==v[:2] for k,v in witness.items())==20
assert witness[2,73][:2]==prior[2,73]
assert len({p for p,_,_ in witness.values()})==24

data=[(256,(17,12,5,1,2))]+[(p**4,(1,0,1,1,0)) for p in SMALL]
for p,_,z in witness.values():
    q=p*p
    x,b=norm_point(z*z-1,p,z%p)
    D=(z-x)%q
    U,V=norm_point(D,p)
    data.append((q,(z,b,D,U,V)))

Q=1
state=(0,)*5
for q,values in data:
    z,b,D,U,V=values
    assert gcd(D,q)==1 and (b*b+D*D+1-2*D*z)%q==0
    assert (U*U+V*V-D)%q==0
    state=tuple(crt(x,Q,y,q) for x,y in zip(state,values))
    Q*=q
z0,b0,D0,U0,V0=state
V=V0 or Q
a=V
while gcd(a,Q)>1:
    a//=gcd(a,Q)
U=crt(U0,Q,1,a)
assert gcd(U,V)==1
D=U*U+V*V
assert D>1 and D%Q==D0 and gcd(D,Q)==gcd(V,D)==1
B=crt(b0,Q,U*pow(V,-1,D)%D,D)
S=Q*D
assert B%2==0 and (B*B+1)%D==0 and D%5==2

def val(n,p):
    assert n>0
    k=0
    while n%p==0:
        n//=p
        k+=1
    return k,n

def norm(x,y):
    return x*x+y*y

def verify(w):
    z,rem=divmod(w*w+D*D+1,2*D)
    assert rem==0 and (w-B)%S==0 and z%(Q//2)==z0%(Q//2)
    n=2*z*z-1
    t=tpoly(z)
    assert t==5*(n*n-1)
    assert t>31 and t%256==128 and all(t%p**4==0 for p in SMALL)
    y=z-D
    assert norm(z*(2*y-4*w),z*(4*y+2*w))==t
    assert norm(n,2*n)==t+5 and norm(n-2,2*n+1)==t+10
    assert norm(n-1-4*z,2*(n-1)+2*z)==t+20
    assert norm(n-4,2*n+2)==t+25
    assert (2*t+73)%4259**2==4259*4017
    for c,h in FORMS:
        f=c*t+h
        if (c,h) in witness:
            p,t0,_=witness[c,h]
            assert t%(p*p)==t0 and val(f,p)[0]==1
        else:
            assert val(f,2)[1]%4==3 or any(val(f,p)[0]%2 for p in SMALL)
    return t

verify(B)
verify(B+S)

def mul(f,g,p):
    h=[0]*(len(f)+len(g)-1)
    for i,x in enumerate(f):
        for j,y in enumerate(g):
            h[i+j]=(h[i+j]+x*y)%p
    return h

def f5(o,p):
    u=[(D*D+1)%p,0,1]
    u2=mul(u,u,p)
    u4=mul(u2,u2,p)
    f=[(5*x-20*D*D*(u2[i] if i<len(u2) else 0))%p
       for i,x in enumerate(u4)]
    f[0]=(f[0]+4*pow(D,4,p)*o)%p
    return f

for o in range(30):
    if o%5:
        f=f5(o,25)
        assert f[-1]==5 and f[0]%5 and all(x%5==0 for x in f[1:])

TABLE=[
 (7,(2,9,16,23),(2,5),((0,1),(1,6),(6,6))),
 (11,(1,12),(2,5,6,9),((0,1),(0,3))),
 (11,(7,18,29),(1,10),((0,5),(1,8),(10,8))),
 (11,(13,24),(4,7),((0,9),(2,4),(9,4))),
 (19,(4,),(2,7,12,17),((0,7),(0,16))),
 (19,(8,27),(8,11),((0,11),(4,10),(15,10))),
 (19,(26,),(3,5,14,16),((0,6),(0,17))),
 (31,(3,),(14,17),((0,14),(12,12),(19,12))),
 (31,(11,),(4,27),((0,20),(1,18),(30,18))),
 (31,(22,),(13,18),((0,18),(11,16),(20,16))),
 (31,(28,),(3,7,9,15,16,22,24,28),()),
 (47,(21,),(5,42),((0,7),(4,46),(43,46))),
 (71,(19,),(15,31,34,37,40,56),((0,6),)),
 (83,(6,),(28,55),((0,4),(0,9),(0,51))),
 (127,(14,),(3,35,63,64,92,124),((0,41),)),
 (139,(17,),(38,48,91,101),((59,75),(80,75))),
]

def chi(x,p):
    return pow(x%p,(p-1)//2,p)

def candidates(p,ls,qs,crt_row):
    out=[]
    for c in range(p):
        if any(chi(c*c+a*c+b,p)!=1 for a,b in qs):
            continue
        chars={chi(c+a,p) for a in ls if (c+a)%p}
        if crt_row and (B-c)%p:
            chars.add(chi(B-c,p))
        if len(chars)<=1:
            out.append(c)
    return out

covered=set()
survivors={}
for p,offsets,ls,qs in TABLE:
    assert prime(p) and p%4==3 and S%p==0 and (5*D)%p
    assert len(ls)>=2 and len(set(ls))==len(ls) and len(set(qs))==len(qs)
    f=[5]
    for a in ls:
        f=mul(f,[a,1],p)
    for a,b in qs:
        assert chi(a*a-4*b,p)==p-1
        f=mul(f,[b,a,1],p)
    assert len(f)==9
    for o in offsets:
        assert f==f5(o,p)
        covered.add(o)
    assert not candidates(p,ls,qs,True)
    vertices=candidates(p,ls,qs,False)
    if vertices:
        for o in offsets:
            survivors[o]=(p,vertices)
assert covered=={o for o in range(30) if o%5}
assert survivors=={6:(83,[10,73]),17:(139,[56,83]),22:(31,[7,24])}
assert Q%81==0 and z0%81==1 and (tpoly(z0)+15)%81==15

# Control f(g(x)), with g=1+x^2 and f(y)=c+(264/5)y^2.
x0=422
a=264
cnum=5*B-a*(1+x0*x0)**2
Cnum=cnum+a
assert cnum%5==0 and a%5!=0 and Cnum%5!=0
p=139
ip=pow(5,-1,p)
c,A,C=cnum*ip%p,a*ip%p,Cnum*ip%p
assert (c,A,C,B%p,D%p)==(58,25,83,0,99)
assert (c+A*(1+x0*x0)**2)%p==B%p
assert chi((B-C)*pow(A,-1,p),p)==p-1

def rem(a,b,p):
    a=a[:]
    inv=pow(b[-1],-1,p)
    while a and len(a)>=len(b):
        s=a[-1]*inv%p
        j=len(a)-len(b)
        for i,y in enumerate(b):
            a[i+j]=(a[i+j]-s*y)%p
        while a and not a[-1]:
            a.pop()
    return a

def power_mod(a,n,f,p):
    b=[1]
    while n:
        if n&1:
            b=rem(mul(b,a,p),f,p)
        a=rem(mul(a,a,p),f,p)
        n//=2
    return b

def irreducible(f,p):
    m=len(f)-1
    assert m in (2,4)
    x=[0,1]
    h=power_mod(x,p**(m//2),f,p)
    if len(h)<2:
        h+=[0]*(2-len(h))
    h[1]=(h[1]-1)%p
    while h and not h[-1]:
        h.pop()
    a,b=f,h
    while b:
        a,b=b,rem(a,b,p)
    return len(a)==1 and power_mod(x,p**m,f,p)==x

FACTORS=[
 (20,0,1),(121,0,1),(104,22,1),(20,49,1),
 (109,63,1),(109,76,1),(20,90,1),(104,117,1),
 (6,68,96,7,1),(73,137,23,43,1),(73,2,23,96,1),(6,71,96,132,1),
]
assert len(set(FACTORS))==len(FACTORS)
v=[C,0,2*A%p,0,A]
u=mul(v,v,p)
u[0]=(u[0]+D*D+1)%p
u2=mul(u,u,p)
f=mul(u2,u2,p)
for j,z in enumerate(u2):
    f[j]=(f[j]-4*D*D*z)%p
f[0]=(f[0]+4*pow(D,4,p)*17*ip)%p
prod_f=[f[-1]]
for g in FACTORS:
    assert irreducible(list(g),p)
    prod_f=mul(prod_f,g,p)
assert len(f)==33 and f==prod_f

p=211
assert prime(p) and p%4==3 and gcd(10*D*S,p)==1
for k in (17,17+p*p):
    x=x0+5*S*k
    delta,carry=divmod(a*((1+x*x)**2-(1+x0*x0)**2),5)
    assert carry==0 and delta%S==0
    assert (verify(B+delta)+17)%(p*p)==p*140
print("PASS: transfer rows, local factorization at 139, v_211(t+17)=1, exact e=73")
