"""Independent literal witness reconstruction and rigorous Pell-series controls."""
from ast import literal_eval
from collections import Counter
from fractions import Fraction as Q
from hashlib import sha256
from math import gcd,isqrt,prod
from pathlib import Path
import sys

source=Path("sources/1995/replay.py").read_text()
scope={}
sys.argv=["fixture","48"]
exec(source.split("for p in (*F,*I):")[0],scope)
B,A,S,E,F,I,G=(scope[k] for k in ("B","A","S","E","F","I","G"))

def digits(menu,code):
    place=1
    for p,e in menu:
        yield p,code//place%(e+1)
        place*=e+1
    assert 0<=code<place

def seed(stock,address):
    menu,fixed=stock
    return fixed*3**(address%22611)*prod(q**i for q,i in digits(menu,address//22611))

def physical(U,p,j):
    mod=p*p
    bits=[(U*U-pow(3,e,mod))%mod for e in E]
    return all(bits) and {i for i,r in enumerate(bits,1) if r%p==0}=={
        i for i in range(1,8) if (i&j).bit_count()%2}

seen=set()
tags=set()
profiles=Counter()
for p,ac,dc,witness_count in ((5301533,333444417,32770686208,7),
                              (956353,326389785,35424943221,100)):
    d=seed(scope["right"],dc)
    t,rem=divmod(S,d)
    assert not rem and d%2==t%2==1
    K=seed(scope["left"],ac)
    K//=gcd(K,G)
    assert gcd(G,32*p)==1
    n=0
    for line in Path(f"sources/1995/{p}.receipt").read_text().splitlines():
        if not line.startswith(("witness","lift failure")):
            continue
        start=line.index("[")
        end=line.index("]",start)+1
        codes=literal_eval(line[start:end])
        suffix=line[end:].strip()
        tag,profile_text=suffix.split(" ",1)
        a=K*prod(q**i for menu,code in zip(scope["half"],codes) for q,i in digits(menu,code))
        s,rem=divmod(A,a)
        assert not rem and a%2==s%2==0
        x,y=(s-a)//2,(t-d)//2
        U=(a*a+s*s+d*d+t*t)//2
        assert U==B+2*(x*x+y*y)
        assert B<U and U*U<=2*B*B+25 and (U%64,U%3,U%2**32)==(27,2,int(tag))
        for (m,n0),(j,k),e in (((x,y),(x+a,y+d),E[3]),((x+a,y),(x,y+d),E[1])):
            vr,vi=2*(m*j-n0*k),2*(m*k+n0*j)
            assert vr*vr+vi*vi==4*(m*m+n0*n0)*(j*j+k*k)==U*U-3**e
        actual=tuple(q for j,q in enumerate(F,1) if physical(U,q,j))
        assert all(pow(U,2,q)!=pow(3,e,q) for q in I for e in E)
        if line.startswith("witness"):
            assert actual==literal_eval(profile_text)
            assert len(actual)==4 and U not in seen and int(tag) not in tags
            n+=1
            seen.add(U)
            tags.add(int(tag))
            profiles[actual]+=1
        else:
            lvl=tuple(q for q in F if U%q in (1,q-1))
            assert profile_text==repr(lvl)+" "+repr(actual)
            if p==5301533 and codes==[6000998,12846925]:
                assert int(tag)==1774105371 and lvl==(73,29,53,5301533) and actual==(29,53,5301533)
                assert U%73**2==1678 and (1678**2-pow(3,15708,73**2))%73**2==0
                print("73 failed at level two: tag",tag,"residue",1678,"exponent",15708)
    assert n==witness_count
assert len(seen)==107 and sorted(profiles.values())==[1,6,9,10,81]
fingerprint=sha256("".join(f"{u:x}\n" for u in sorted(seen)).encode()).hexdigest()
print("107 literal witnesses",sorted(profiles.items()),fingerprint)

# The series f simplifies to 1 - 4/(Q+sqrt(Q^2+17600 u^2))^2.
# Use independent binomial series for both the pure terms and h=u^2.
N=8
def series(*cs):
    return tuple(Q(cs[i]) if i<len(cs) else Q(0) for i in range(N))

def add(a,b):
    return tuple(x+y for x,y in zip(a,b))

def scale(a,k):
    return tuple(k*x for x in a)

def mult(a,b):
    return tuple(sum(a[i]*b[j-i] for i in range(j+1)) for j in range(N))

def power(a,k):
    c=series(1)
    z=add(scale(a,1/a[0]),series(-1))
    b=series(1)
    coeff=Q(1)
    for i in range(1,N):
        coeff=coeff*(k-i+1)/i
        b=mult(b,z)
        c=add(c,scale(b,coeff))
    assert a[0]==1
    return c

u=series(0,1)
u2=mult(u,u)
Qu=series(1,178,1)
root=power(add(mult(Qu,Qu),scale(u2,17600)),Q(1,2))
f=add(series(1),scale(power(scale(add(Qu,root),Q(1,2)),-2),-1))
g=scale(mult(u,add(series(1),scale(f,-1))),-356)
assert f==(0,356,-86250,16292340,-2327642275,182843997304,23345453158636,-13893037770166600)
assert g[:5]==(0,-356,126736,-30705000,5800073040)

def Qpoly(z):
    return add(add(series(1),scale(z,178)),mult(z,z))

def al(z):
    q=mult(z,power(Qpoly(z),-1))
    return scale(mult(q,q),17600)

h=u2
uh=mult(u,h)
r=mult(Qpoly(uh),power(Qu,-1))
b=scale(add(power(add(series(1),al(u)),Q(1,2)),
            power(add(series(1),al(uh)),Q(1,2))),Q(1,2))
s2=power(b,-2)
ww=add(add(series(1),scale(mult(mult(r,r),s2),-1)),
       scale(mult(mult(h,h),add(s2,series(-1))),2))
assert ww[:6]==(0,356,-86250,16291984,-2327515539,182813292304)

# Verify all analytic constants with exact rational inequalities.
rho=Q(1,1000)
for z in (rho,rho*rho):
    assert 178*z+z*z<1
z=178*rho+rho*rho
zh=178*rho*rho+rho**4
assert (1+zh)/(1-z)<Q("1.22") and (1+z)/(1-zh)<Q("1.18")
assert 17600*rho*rho/(1-z)**2<Q(".027") and 17600*rho**4/(1-zh)**2<Q(".000001")
assert Q(".986")**2<Q(".973") and Q(".999999")**2<Q(".999999")
ss=4/(Q(".986")+Q(".999999"))**2
assert ss<Q("1.03")
assert 1+Q("1.22")**2*ss+2*rho*rho*(ss+1)+rho**4*(1+ss*Q("1.18")**2)<4
assert 356*rho*(1+4)<2
assert 4/(1-Q(1,10**12))<5
assert 4*10**12/(1-Q(1,10**12))**2+357*Q(1,10**15)**3<6*10**12

sig=550**2
C,A,D,M=(sig*i for i in (356,86250,16292340,126736))
p0=6234839205156001
assert 2*(2*39480499**2-1)-1==p0
assert 100*(sig*5*10**12+2*C+A)<M*10**15 and D>2*M and D+2*M<10**15
assert (Q(88,10)<Q(sig*f[5],p0+1)<Q(sig*f[5],p0)<Q(89,10))
other=Q(sig*max(g[2],abs(g[3])),p0)
assert Q(1,100)*Q(sig*f[5],p0)+Q(101,100)*other<Q(1,10)
assert Q(101,100)*(Q(sig*f[5],p0**2)+other)<1
assert 100*5*10**18<f[5]*10**15 and 100*7*10**12<g[2]*10**15
assert 100*(5*10**18+11*10**12)<abs(g[3])*10**15
assert 100*4*10**9<f[5]*10**15
assert (D+C+550**2*5*10**18+A) < 2*10**24

# Exact determinant intervals using an independently formed Pell table.
pell=[(1,0)]
for _ in range(112):
    X,Z=pell[-1]
    pell.append((39480499*X+250*2496966*Z,2496966*X+39480499*Z))
assert 2*pell[2][0]-1==p0
def tau(j):
    return 2*pell[2*j][0] if j else 1

def determinant(n,l):
    a,b=pell[n][0]**2+44,pell[n+l][0]**2+44
    U,V=a*a+1100,b*b+1100
    assert U==625*(100*pell[n][1]**4+36*pell[n][1]**2+5)
    return 1100**2*250*pell[2*l][1]**2-b*b*U-a*a*V,2*a*b,U*V

def I3(n,l):
    if l==2*n:
        return C*tau(3*n)-A*tau(2*n)+(D-C)*tau(n)-sig*2327515539
    return C*tau(2*l-n)-C*tau(l-n)-A*tau(2*l-2*n)+D*tau(2*l-3*n)

def I4(n,l):
    return sig*(sum(f[j]*tau(2*l-j*n) for j in range(1,8) if 2*l-j*n>=0)
                +sum(g[j]*tau(l-j*n) for j in range(1,5) if l-j*n>=0))

panel=Counter()
scale0=10**1500
for n in range(1,10):
    for l in range(3*n//2+1,3*n+1):
        part,c,R=determinant(n,l)
        if n==1 and l in (2,3):
            assert isqrt(R)**2!=R
            continue
        if l<=2*n:
            low=0 if l==2*n or 3*l>5*n else -1
            integer=I3(n,l)
        else:
            low=8 if 2*l<5*n and 5*n-2*l==1 else -1
            if 2*l<5*n and 5*n-2*l<=l-2*n and 5*n-2*l!=1:
                low=0
            if 5*n<2*l<6*n and 2*l-5*n==1:
                low=-9
            integer=I4(n,l)
        root=isqrt(R*scale0**2)
        lower=(part-integer)*scale0+c*root
        assert low*scale0<lower<lower+c<(low+1)*scale0,(n,l,low)
        panel[low]+=1
assert panel[8] and panel[-9]
print("exact determinant intervals",sorted(panel.items()))
