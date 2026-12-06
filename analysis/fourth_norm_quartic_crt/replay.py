from math import gcd, isqrt

R=325711910198085528830610062016471656069548792375596036800256126308953374926215221730060151779947206951341890575036256
M=1094676699539239024746596407024893750462971190055258714090303594983547356450906265233693200632403762672822004586418400
rows=(
 (1,32,2467),(1,34,563),(1,36,443),(1,37,2143),(1,40,463),(1,41,283),
 (2,1,487),(2,5,307),(2,9,163),(2,13,331),(2,17,479),(2,25,151),
 (2,29,643),(2,37,227),(2,41,467),(2,45,787),(2,49,1051),(2,53,751),
 (2,61,431),(2,65,359),(2,73,4259),(2,81,347),(2,85,211),(2,89,587),
)
replacement={
 (1,32):47,(1,34):67,(1,36):43,(2,1):71,(2,5):79,
 (2,13):59,(2,17):103,(2,37):131,(2,53):83,(2,65):107,
 (2,81):127,(2,85):167,(2,89):139,
}
small=(3,7,11,19,23,31)
forms=[(1,d) for d in (24,27,28,30,31,32,34,36,37,38,39,40,41,42,43,44)]
forms += [(2,e) for e in range(-31,90,4)]
assert len(forms)==47 and len(replacement)==13

def prime(p):
    return p>1 and all(p%d for d in range(2,isqrt(p)+1))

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

def t0(m):
    y,w=pell(R,m)
    z=2*y*w%m
    return (500*z**4+180*z*z)%m

def crt(a,L,b,q):
    return a+L*((b-a)*pow(L,-1,q)%q)

def lift_square(x,n,p):
    assert x%p and (x*x-n)%p==0
    return x+p*(((n-x*x)//p)*pow(2*x,-1,p)%p)

n0,L=65,128
for p in small:
    n0=crt(n0,L,1,p**4)
    L*=p**4

witness={}
for c,e,p in rows:
    q=p*p
    z=t0(q)
    assert pell(M,q)==(1,0) and (c*z+e)%p==0 and (c*z+e)%q
    if (c,e) in replacement:
        p=replacement[c,e]
        q=p*p
        z=(p-e)*pow(c,-1,q)%q
    assert prime(p) and p%4==3 and gcd(L,q)==1
    nsq=(1+z*pow(5,-1,q))%q
    x=pow(nsq%p,(p+1)//4,p)
    n0=crt(n0,L,lift_square(x,nsq,p),q)
    L*=q
    witness[c,e]=(p,z)
assert n0==27794157239693744218824676502556895967349510490145815538105018446890796285075067712403091667623874603556312394322092360877021995636538962497

def norm_point(n,h,p,excluded=None):
    for y in range(p):
        v=(n-h*y*y)%p
        x=pow(v,(p+1)//4,p)
        if not x or x*x%p!=v:
            continue
        for r in (x,-x%p):
            if r!=excluded:
                return lift_square(r,n-h*y*y,p),y
    raise AssertionError("missing local norm point")

# Local residues (a,d,u,v) modulo each factor of Q.
data=[(256,(34,1,1,0))]+[(p**4,(2,1,1,0)) for p in small]
for p,_ in witness.values():
    q=p*p
    n=n0%q
    assert (n*n+3)%p
    x,a=norm_point(n*n+3,1,p,n%p)
    d=(n-x)%q
    u,v=norm_point(d,-3,p)
    data.append((q,(a,d,u,v)))

Q=1
state=(0,0,0,0)
for q,res in data:
    a,d,u,v=res
    assert gcd(d,q)==1
    assert (a*a+d*d-3-2*d*n0)%q==0
    assert (u*u-3*v*v-d)%q==0 and gcd(gcd(u,v),q)==1
    state=tuple(crt(x,Q,y,q) for x,y in zip(state,res))
    Q*=q
assert Q==2*L
a0,d0,u0,v0=state

v=v0 or Q
b=v
while gcd(b,Q)>1:
    b//=gcd(b,Q)
u=u0+Q*((1-u0)*pow(Q,-1,b)%b)
step=Q*b
if u<=2*v:
    u+=step*((2*v-u)//step+1)
d=u*u-3*v*v
assert d>1 and gcd(u,v)==gcd(d,Q)==gcd(v,d)==1 and d%Q==d0

a=crt(a0,Q,u*pow(v,-1,d)%d,d)
step=Q*d
assert (a*a-3)%d==0 and a%2==0

def val(n,p):
    assert n>0
    j=0
    while n%p==0:
        n//=p
        j+=1
    return j,n

def norm(x,y):
    return x*x+y*y

for z in (a,a+step):
    n,rem=divmod(z*z+d*d-3,2*d)
    assert rem==0 and n%L==n0
    t=5*(n*n-1)
    assert t>31 and t%256==128 and all(t%p**4==0 for p in small)
    assert norm(n,2*n)==t+5
    assert norm(n-2,2*n+1)==t+10
    assert norm(n-d-2*z,2*(n-d)+z)==t+20
    assert norm(n-4,2*n+2)==t+25
    assert (2*t+73)%4259**2==4259*4017
    for c,e in forms:
        f=c*t+e
        if (c,e) in witness:
            p,z0=witness[c,e]
            assert t%(p*p)==z0 and val(f,p)[0]==1
        else:
            assert val(f,2)[1]%4==3 or any(val(f,p)[0]%2 for p in small)

assert 8**2 < 5*15 < 9**2
assert len(witness)==24

def rational_square(num,den):
    return num>=0 and isqrt(num*den)**2==num*den

assert d>=11
s=d*d-3
offsets=[]
for o in range(30):
    c=4*d*d*(o-5)
    m=5*d*d+2*o-25
    e=225-(2*o-25)**2
    assert abs(e)<2*m-1
    k=25*s*s+5*c
    assert k==m*m+e
    r=isqrt(k)
    if rational_square(c,5) or (r*r==k and any(
            rational_square(2*(5*s-u),5) for u in (r,-r))):
        offsets.append(o)
assert offsets==[5,10,20,25]
print("PASS:", offsets, "same 47 negative witnesses, exact e=73")
print("digits of d and parameter step:",len(str(d)),len(str(step)))
