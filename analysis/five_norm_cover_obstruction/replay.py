from math import gcd, isqrt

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
assert B%2==0 and (B*B+1)%D==0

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
    assert norm(n,2*n)==t+5
    assert norm(n-2,2*n+1)==t+10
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
assert (D%5,B%5,S%5)==(2,4,2)

def poly_mul(a,b,m):
    c=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            c[i+j]=(c[i+j]+x*y)%m
    return c

u=[(D*D+1)%25,0,1]
u2=poly_mul(u,u,25)
u4=poly_mul(u2,u2,25)
for o in range(1,30):
    if o%5:
        f=[(5*u4[j]-20*D*D*(u2[j] if j<len(u2) else 0))%25
           for j in range(9)]
        f[0]=(f[0]+4*pow(D,4,25)*o)%25
        rf=f[::-1]
        assert rf[0]==5 and all(x%5==0 for x in rf[:-1]) and rf[-1]%5

# Fractional-center control, with -center/leading a square at 5.
assert (1-20*B)%5==1
p=211
q=p*p
assert prime(p) and p%4==3 and gcd(2*D,q)==1
for x in (15,15+q):
    t=verify(B+S*x+5*S*S*x*x)
    assert (t+15)%81==15
    assert (t+13)%q==211*135
print("PASS: five norms, 47 negatives, e=73; reciprocal Eisenstein and escape control")
