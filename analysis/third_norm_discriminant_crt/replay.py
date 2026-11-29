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

def N(a):
    return sum(x*x for x in a)

def primitive(D):
    for x in range(isqrt(D//2)+1):
        y=isqrt(D-x*x)
        if x*x+y*y==D and gcd(x,y)==1:
            return True
    return False

def hits(s):
    out=set()
    for o in range(30):
        if o in ((4,20) if s==4 else (10,25)):
            continue
        k,c,b,r=(8,o-12,64,2) if s==4 else (45,2*o-35,225,6)
        E=b-c*c
        for f in range(-abs(E),abs(E)+1):
            if not f or E%f:
                continue
            g=E//f
            if (g-f)%2:
                continue
            X,W=(g-f)//2,(g+f)//2
            if W<0 or W%r or (X-c)%k:
                continue
            D=(X-c)//k
            if D<1 or (s==5 and D%2==0) or not primitive(D):
                continue
            out.add((o,D))
    return sorted(out)

assert hits(4)==[(1,5),(2,2),(5,1),(8,1),(10,2),(13,1),(25,5),(29,1)]
assert hits(5)==[(5,1)]

def crt(a,L,b,q):
    return a+L*((b-a)*pow(L,-1,q)%q), L*q

def norm_x(n,p):
    for x in range(p):
        v=(n-x*x)%p
        if v and pow(v,(p-1)//2,p)==1:
            return x
    raise AssertionError("missing unit second coordinate")

def old_dx(s,b,j,mod2,d2,dsmall):
    x,L=d2,mod2
    for p in small:
        x,L=crt(x,L,dsmall,p**4)
    for _,_,p in rows:
        q=p*p
        n=(t0(q)+b)*pow(s,-1,q)%q
        aa,bb=norm_x(n,p),norm_x(n+(4 if s==4 else 3),p)
        x,L=crt(x,L,(bb-aa)*pow(j,-1,q)%q,q)
    return x or L

assert old_dx(4,4,2,64,0,0)**2>5
assert old_dx(5,10,3,256,75,-1)**2>5

p=4259
assert prime(p)
assert all(pow(E%p,(p-1)//2,p)==p-1 for E in (-2080,-14496))
assert (2**2+2**2,2*(2*(-3)+2*5),(-3)**2+5**2)==(8,8,34)

replacement = {
    (1,32):47,(1,34):67,(1,36):43,(2,1):71,(2,5):79,
    (2,13):59,(2,17):103,(2,37):131,(2,53):83,(2,65):107,
    (2,81):127,(2,85):167,(2,89):139,
}

def lift_square(u,p):
    x=pow(u%p,(p+1)//4,p)
    assert x and x*x%p==u%p
    x+=p*(((u-x*x)//p)*pow(2*x,-1,p)%p)
    assert (x*x-u)%(p*p)==0
    return x

n,L=65,128
for p in small:
    n,L=crt(n,L,1,p**4)
actual={}
for c,e,p in rows:
    q=p*p
    t=t0(q)
    assert pell(M,q)==(1,0) and (c*t+e)%p==0 and (c*t+e)%q
    u=(1+t*pow(5,-1,q))%q
    char=pow(u%p,(p-1)//2,p)
    if (c,e) in replacement:
        assert char==p-1
        p=replacement[c,e]
        q=p*p
        t=(p-e)*pow(c,-1,q)%q
        u=(1+t*pow(5,-1,q))%q
        assert (c*t+e)%q==p
    else:
        assert char==1
    assert prime(p) and p%4==3 and gcd(L,p)==1
    n,L=crt(n,L,lift_square(u,p),q)
    actual[c,e]=(p,t)

def v(x,p):
    assert x>0
    k=0
    while x%p==0:
        x//=p
        k+=1
    return k,x

for x in (n,n+L):
    t=5*(x*x-1)
    assert t>31 and t%256==128
    assert all(t%p**4==0 for p in small)
    assert N((x,2*x))==t+5
    assert N((x-2,2*x+1))==t+10
    assert N((x-4,2*x+2))==t+25
    assert (2*t+73)%4259**2==4259*4017
    for c,e in forms:
        f=c*t+e
        if (c,e) in actual:
            p,z=actual[c,e]
            assert t%(p*p)==z and v(f,p)[0]==1
        else:
            assert v(f,2)[1]%4==3 or any(v(f,p)[0]%2 for p in small)
print("PASS: complete third-offset list; 4/20 excluded; (5,10,25), 47 negatives, e=73")
print("CRT digits:",len(str(L)),"seed n:",n)
