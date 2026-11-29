from math import gcd, isqrt

R = 325711910198085528830610062016471656069548792375596036800256126308953374926215221730060151779947206951341890575036256
M = 1094676699539239024746596407024893750462971190055258714090303594983547356450906265233693200632403762672822004586418400
rows = (
    (1,32,2467),(1,34,563),(1,36,443),(1,37,2143),(1,40,463),(1,41,283),
    (2,1,487),(2,5,307),(2,9,163),(2,13,331),(2,17,479),(2,25,151),
    (2,29,643),(2,37,227),(2,41,467),(2,45,787),(2,49,1051),(2,53,751),
    (2,61,431),(2,65,359),(2,73,4259),(2,81,347),(2,85,211),(2,89,587),
)
small = (3,7,11,19,23,31)
forms = [(1,d) for d in (24,27,28,30,31,32,34,36,37,38,39,40,41,42,43,44)]
forms += [(2,e) for e in range(-31,90,4)]
assert len(forms)==47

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

def norm(a):
    return sum(x*x for x in a)

def dot(a,b):
    return sum(x*y for x,y in zip(a,b))

def norm_lift(n,p):
    assert n%p
    for x in range(p):
        s=(n-x*x)%p
        y=pow(s,(p+1)//4,p)
        if y and y*y%p==s:
            y+=p*(((n-x*x-y*y)//p)*pow(2*y,-1,p)%p)
            assert (x*x+y*y-n)%(p*p)==0
            return x,y
    raise AssertionError("missing smooth norm point")

def check_negatives(t):
    def v(n,p):
        e=0
        while n%p==0:
            e+=1
            n//=p
        return e,n
    assert t>31
    for c,e in forms:
        n=c*t+e
        _,odd=v(n,2)
        assert (odd%4==3 or any(v(n,p)[0]%2 for p in small)
                or any((c,e)==(a,b) and v(n,p)[0]==1 for a,b,p in rows))

def family(scale,offset,jump,mod2,a2,d2,a_small,d_small):
    diff=4 if jump==2 else 3
    data=[(2,mod2,a2,d2)]+[(p,p**4,a_small,d_small) for p in small]
    for c,e,p in rows:
        q=p*p
        assert p%4==3 and all(p%d for d in range(2,isqrt(p)+1))
        t=t0(q)
        assert pell(M,q)==(1,0)
        assert (c*t+e)%p==0 and (c*t+e)%q!=0
        aa=(t+offset)*pow(scale,-1,q)%q
        a,b=norm_lift(aa,p),norm_lift((aa+diff)%q,p)
        d=tuple((y-x)*pow(jump,-1,q)%q for x,y in zip(a,b))
        data.append((p,q,a,d))

    L,aa,dd=1,[0,0],[0,0]
    def rhs(d):
        if jump==2:
            return 1-norm(d)
        assert norm(d)%2
        return (1-3*norm(d))//2

    for p,q,a,d in data:
        assert gcd(L,q)==1 and any(x%p for x in d)
        if p==2 or jump==2:
            assert (dot(a,d)-rhs(d))%q==0
        else:
            assert (2*dot(a,d)+3*norm(d)-1)%q==0
        li=pow(L,-1,q)
        aa=[x+L*((y-x)*li%q) for x,y in zip(aa,a)]
        dd=[x+L*((y-x)*li%q) for x,y in zip(dd,d)]
        L*=q

    x=dd[0] or L
    n=x
    while gcd(n,L)>1:
        n//=gcd(n,L)
    y=dd[1]+L*((1-dd[1])*pow(L,-1,n)%n)
    if not y:
        y+=L*n
    d=(x,y)
    assert gcd(x,y)==1
    k,remainder=divmod(rhs(d)-dot(aa,d),L)
    assert remainder==0
    xi=pow(x,-1,y)
    eta=(1-xi*x)//y
    a=(aa[0]+L*k*xi,aa[1]+L*k*eta)
    slope=(-L*y,L*x)
    assert dot(a,d)==rhs(d) and dot(slope,d)==0
    for n in (0,1):
        v=tuple(u+n*w for u,w in zip(a,slope))
        b=tuple(u+jump*w for u,w in zip(v,d))
        t=scale*norm(v)-offset
        assert scale*norm(b)==t+offset+scale*diff
        assert t%256==128
        for c,e,p in rows:
            assert t%(p*p)==t0(p*p)
        assert (2*t+73)%4259**2==4259*4017
        check_negatives(t)
    return L,a,d

first=family(4,4,2,64,(17,0),(0,1),(1,0),(0,1))
second=family(5,10,3,256,(65,1),(75,0),(1,1),(-1,0))
assert second[0]==4*first[0]

p=4259
for c in (-4,5,39):
    v=-(2*c+73)*pow(2,-1,p)%p
    assert pow(v,(p-1)//2,p)==p-1
q=p*p
v=(p*4017-55)*pow(2,-1,q)%q
x=pow(v%p,(p+1)//4,p)
assert x*x%p==v%p
x+=p*(((v-x*x)//p)*pow(2*x,-1,p)%p)
t=x*x-9
assert (2*t+73)%q==p*4017
assert all(t+d==x*x+j*j for d,j in ((9,0),(10,1),(13,2),(18,3),(25,4)))
assert t+34==x*x+25
print("PASS: (4,20) and (10,25) separately with 47 negatives, e=73")
print("modulus digits:",len(str(first[0])),len(str(second[0])),"shared-line x:",x)
