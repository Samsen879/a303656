from ast import Assign, literal_eval, parse
from fractions import Fraction as F
from hashlib import sha1, sha256
from itertools import product
from json import dumps, loads
from math import gcd, isqrt, lcm, prod
from pathlib import Path
import sys

ROOT=Path(__file__).resolve().parent


def pins():
    for r in loads((ROOT/"source-map.json").read_text())["sources"]:
        b=(ROOT/r["local_path"]).read_bytes()
        assert sha1(f"blob {len(b)}\0".encode()+b).hexdigest()==r["git_blob"]
    if (ROOT/"manifest.json").exists():
        for r in loads((ROOT/"manifest.json").read_text())["files"]:
            b=(ROOT/r["path"]).read_bytes()
            assert (len(b),sha256(b).hexdigest())==(r["bytes"],r["sha256"])


def factors(n):
    d=2
    out={}
    while d*d<=n:
        while n%d==0:
            n//=d
            out[d]=out.get(d,0)+1
        d+=1
    if n>1:
        out[n]=1
    return out


def inert(p):
    return p%4==3 and factors(p)=={p:1}


def exact_order(n,one):
    assert one(n)
    for p in factors(n):
        while n%p==0 and one(n//p):
            n//=p
    return n


def extract(path,name):
    return next(literal_eval(s.value) for s in parse(path.read_text()).body
                if isinstance(s,Assign) and any(getattr(x,"id",None)==name for x in s.targets))


def protected():
    D,d=2396217167350200,2662463519278
    prior=loads((ROOT/"inputs/wave63-arithmetic.json").read_text())["1249"]
    n,T=int(prior["base"]),int(prior["step"])
    N=30*lcm(84,81,67**3,479**3,3559**3,*(p*p for p in (3,7,11,19,23,31)),
              *(row["p"]**2 for row in prior["dynamic"]))
    # Accumulate the continued-fraction matrix modulo N. Cube with the norm-one formula.
    a0=isqrt(d)
    A,m,q=a0,0,1
    M=(1,0,0,1)
    seen=set()
    while True:
        a,b,c,e=M
        M=((a*A+b)%N,a,(c*A+e)%N,c)
        m=q*A-m
        q,r=divmod(d-m*m,q)
        assert not r and q>0 and (m,q) not in seen
        seen.add((m,q))
        if (m,q)==(a0,1):
            break
        A=(a0+m)//q
    x,_,y,_=M
    assert len(seen)==150878 and (x*x-d*y*y)%N==1
    sy=(y*(4*x*x-1))%N
    assert not sy%30
    U,V=(4*x*x*x-3*x)%N,sy//30

    def power(k,q):
        a,b=1,0
        for bit in bin(k)[2:]:
            a,b=(2*a*a-1)%q,(2*a*b)%q
            if bit=="1":
                a,b=(U*a+D*V*b)%q,(V*a+U*b)%q
        return a,b

    def raw(k,c,e,q):
        y,w=power(k,q)
        Z=2*y*w%q
        return (c*(500*Z**4+180*Z*Z)+e)%q

    S,r=divmod(T,67)
    assert r==0
    B,W=n+66*S,67*T
    k,L=21513,479**2*3559**2
    base,step=B+W*k,W*L
    assert power(step,84)==(1,0) and power(base,84)[1]==0
    assert 500*168**4%28224==180*168**2%28224==0
    assert 500*168**4%81==180*168**2%81==0
    dynamic=[]
    for row in prior["dynamic"]:
        c,e,p=(row[i] for i in ("c","e","p"))
        assert power(4*step,p*p)==(1,0)
        vals=[raw(base+j*step,c,e,p*p) for j in range(4)]
        expected=67 if p==67 else row["four_residues"][0]
        assert expected%p==0 and expected
        assert vals==[expected]*4
        dynamic.append({"c":c,"e":e,"p":p,"four_residues":vals})
    static=[]
    for row in prior["static"]:
        c,e,p=(row[i] for i in ("c","e","p"))
        a=0
        while e%p**(a+1)==0:
            a+=1
        if p==2:
            assert e//2**a%4==3 and a+2<=6
            static.append({"c":c,"e":e,"p":p,"v2":a})
            continue
        q=p**(a+1)
        h=1
        while power(h*step,q)!=(1,0):
            h+=1
            assert h<=q*q
        vals=[raw(base+j*step,c,e,q) for j in range(h)]
        assert vals==[e%q]*h and 0<e%q and a%2==1
        static.append({"c":c,"e":e,"p":p,"period":h,"value":e%q})
    assert len(dynamic)==24 and len(static)==23
    values=[]
    for e,p,u in ((4,479,102),(9,3559,939),(9,67,42)):
        assert inert(p)
        q=p**3
        period=exact_order(4,lambda k:power(k*step,q)==(1,0))
        readings=[raw(base+i*step,1,e,q) for i in range(4)]
        assert readings==[p*p*u]*4 and 0<u<p
        values.append({"e":e,"p":p,"v":2,"unit":u,"period":period})
    print("1260 protected rephase: all 47 gates, 96 dynamic values and three exact valuation-two reads")
    return {"base":str(base),"step":str(step),"dynamic":dynamic,"static":static,"v2_rows":values}


def discriminant():
    def N(g):
        return sum(r*r for r in g)
    def mul(x,y):
        a,b=x
        c,d=y
        return a*c-b*d,a*d+b*c
    def bar(x):
        return x[0],-x[1]
    def diff(x,y):
        return tuple(a-b for a,b in zip(x,y))
    def recover(t,E,k):
        f=(1-5*E)//2
        assert E%2 and gcd(f,E)==1 and f*f+k*k==E*(t+4)
        r=(k*pow(f,-1,E))%E
        assert (r*r+1)%E==0
        a,b=(E,0),(r,-1)
        while b!=(0,0):
            q=tuple(round(F(v,N(b))) for v in mul(a,bar(b)))
            c=diff(a,mul(q,b))
            assert N(c)<N(b)
            a,b=b,c
        assert N(a)==E
        d=bar(a)
        q=mul((f,k),d)
        assert not any(v%E for v in q)
        x=tuple(v//E for v in q)
        y=tuple(v+5*w for v,w in zip(x,d))
        assert (N(x),N(y))==(t+4,t+9) and gcd(*d)==1
        return x,y

    checked=set()
    for z in range(11):
        t=500*z**4+180*z*z
        def sums(m):
            for x in range(isqrt(m)+1):
                y=isqrt(m-x*x)
                if x*x+y*y==m:
                    yield x,y
        for x,y in product(sums(t+4),sums(t+9)):
            poss=[]
            for v in ((1,0),(-1,0),(0,1),(0,-1)):
                u=mul(y,v)
                d=diff(u,x)
                if not any(w%5 for w in d):
                    poss.append(tuple(w//5 for w in d))
            assert len(poss)==1
            d=poss[0]
            E=N(d)
            f,k=mul(x,bar(d))
            assert 2*f+5*E==1 and gcd(*d)==1
            recover(t,E,k)
            checked.add((z,E,abs(k)))
    assert (6,98881,60060) in checked and (0,1,0) in checked
    t=500*6**4+180*6**2
    x,y=recover(t,98881,60060)
    mods=(12,67,3559,479)
    res=(1,-pow(5,-1,67),-pow(5,-1,3559),pow(5,-1,479))
    M=prod(mods)
    R=sum(r*(M//p)*pow(M//p,-1,p) for p,r in zip(mods,res))%M
    K=3*prod(mods[1:])
    assert (R,M,K)==(256670809,1370627844,342656961)
    assert factors(R)=={6947:1,36947:1} and inert(6947)
    assert R+M==1627298653
    print("1260 discriminant",len(checked),"direct finite norm controls including E=1,Z=0; minimum class verified")
    return {"z6_recovered":[x,y],"finite_norm_controls":sorted(checked),"class":[R,M],
            "k_divisor":K,"excluded_first":R,"next_lower_bound":R+M}


def bounds():
    D=2396217167350200
    assert D%16==8 and {5*i*i%3 for i in range(3)}=={0,2}
    point=None
    inputs=[(8,6,98881),(D,6,98881),(D,23,1627298653),(D,11,1)]
    for d,Z,E in inputs:
        t=500*Z**4+180*Z*Z
        a,b,c=500*E,180*E,-((E-1)*(25*E-1)//4)
        f=a*Z**4+b*Z**2+c
        assert f==E*(t+4)-((1-5*E)//2)**2
        x=a*Z*Z
        assert a*a*Z*Z*f==x*(x*x+b*x+a*c)
        L=50*Z*Z+9
        C=125*E*E+194*E+5
        assert L*L==5*t+81 and 20*f==4*E*L*L-C
        assert C<=324*E*E and abs(a*c)<3125*E**3
        if E>1:
            assert c<0 and a-b*d+c*d*d<0 and a*c!=0 and b*b-4*a*c>0
        if (d,Z,E)==(8,6,98881):
            assert f==60060**2
            k=60060
            y=a*Z*k
            assert y%(a*Z)==0 and x//a==Z*Z
            assert isqrt(1+d*Z*Z)==17 and 17**2==1+d*Z*Z
            assert (17+1)//2==9 and (17-1)//(2*d)==1
            Q=(577,204)
            assert Q[0]**2-d*Q[1]**2==1 and F(25,2*d)*(2*Q[0]-2)+9==L
            assert (2*E*L)**2-5*E*(2*k)**2==E*C
            point=(x,y,k)
    assert isqrt(1+D*36)**2 != 1+D*36
    r,s,d=3,1,1
    specialization=[16*r**3*s,80*r**4*s,50*d*r**4]
    assert specialization==[432,6480,4050] and 3*specialization[-1]==12150
    print("1262/1265 pullback, degree/height constants",specialization,"and exact norm identity")
    return {"X_Y_k":point,"literature_constants":specialization,"E_exponent":12150,
            "D_v2":3,"total_double_cover_ramification":16,"genus":7}


def support():
    E,U,W=20186395111860173428050,696150,156026934144900
    K=E-U*(127*103*131*151+1)//2
    es=(E//2,(K+U)//2,K//2,U//2,(U+W)//2)
    def vals(m):
        return [pow(b,e,m) for b,e in zip((3,3,3,5,5),es)]
    def bit(a,p):
        assert a%p
        return int(not any(x*x%p==a%p for x in range(1,p)))
    P=(53,101,137)
    local={}
    for p in P:
        p3=p**3
        x,u,v,z,w=vals(p3)
        i=next(x for x in range(p) if (x*x+1)%p==0)
        for j in (p,p*p):
            i=next(i+j*k for k in range(p) if ((i+j*k)**2+1)%(p*j)==0)
        for sig in (1,-1):
            readings=[]
            for r in (i,-i):
                q=((v+sig*r*w)*(u-r*z))%p3
                assert q
                k=0
                while q%p==0:
                    q//=p
                    k+=1
                if k%2:
                    readings.append(bit(q,p))
            assert len(readings)==1
            local[p,sig]=readings[0]
    allowed={}
    for sig in (1,-1):
        found=[]
        for b in product((0,1),repeat=3):
            S=[p for p,B in zip(P,b) if B]
            for j in (0,1):
                if (j+sum(bit(p,5) for p in S))%2!=1 or (j+sum(bit(p,67) for p in S))%2!=0:
                    continue
                if all((local[p,sig]+j*bit(2,p)+sum(bit(r,p) for r in S if r!=p))%2==0 for p in S):
                    found.append([j,S])
        allowed[sig]=found
    assert allowed=={1:[[1,[101]]],-1:[[0,[101,137]]]}
    m,n,q=201631916915,2641583466972,2649267567253
    assert m*m+n*n==q*q and gcd(gcd(m,n),q)==1 and q==101**3*137**3
    def numerator(M):
        x,u,v,z,w=vals(M)
        return (q*(4*x*x-u*u-v*v-z*z-w*w)+2*(m*(u*v-z*w)+n*(u*w+z*v)))%M
    units=[]
    for p in (101,137):
        b=numerator(p*p)
        assert b and b%p==0
        unit=(b//p)*pow(q//p**3,-1,p)%p
        assert not bit(unit,p)
        units.append(unit)
    reads=[numerator(p)*pow(q,-1,p)%p for p in (5,67,243)]
    assert units==[4,19] and reads==[1,64,162]
    print("1266 exact finite supports, mixed control, local failure at 3")
    return {"supports_for_sign":allowed,"units_101_137":units,"reads_5_67_243":reads}


if __name__=="__main__":
    pins()
    r={"protected":protected(),"discriminant":discriminant(),"bounds":bounds(),"1266":support()}
    path=ROOT/"arithmetic.json"
    if "--ledger" in sys.argv:
        path.write_text(dumps(r,indent=2)+"\n")
    elif path.exists():
        assert loads(dumps(r))==loads(path.read_text())
