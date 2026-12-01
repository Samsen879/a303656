from contextlib import redirect_stdout
from fractions import Fraction
from io import StringIO
from itertools import product
from math import gcd, isqrt, prod
from pathlib import Path
from runpy import run_path

ROOT = Path(__file__).resolve().parent


def repair():
    n = 1508477111

    def label(i, j, mod):
        return (pow(9,i,mod)+pow(25,j,mod))%mod

    def exact_val(res, p, depth):
        if res == 0:
            return depth
        v = 0
        while res%p == 0:
            v += 1
            res //= p
        return v

    vals=[]
    for t in range(49):
        i=129*t
        assert exact_val((n-label(i,0,343))%343,7,3)==0
        vals.append(exact_val((n-label(i,0,43**2))%43**2,43,2))
    assert vals[0]==1 and vals[1]==0 and sum(v!=1 for v in vals)==42
    assert [(a,p) for a,p in [(9,113),(25,791)] if pow(a,p,1583)==1]==[(9,113),(25,791)]
    assert pow(25,113,1583)!=1 and pow(25,7,1583)!=1

    def address(a,u):
        return 113*((a*pow(113,-1,3))%3+3*((u-113*((a*pow(113,-1,3))%3))*pow(339,-1,49)%49))

    safe=0
    for a,b,v in product(range(3),range(3),range(7)):
        j=address(b,v)
        options=[address(a,u) for u in range(49)]
        downstream={label(i,j,1583) for i in options}
        pass_old=sum(exact_val((n-label(i,j,343))%343,7,3) in (0,2) for i in options)
        assert len(downstream)==1 and pass_old in (6,49)
        safe+=int(next(iter(downstream))!=n%1583)
    print("1712: exact 43 truncation classes", [vals.count(k) for k in range(3)], "63 safe phases, downstream avoid",safe)


def pchar(a,p):
    r=pow(a%p,(p-1)//2,p)
    return -1 if r==p-1 else r


def fixture(name,pr):
    with redirect_stdout(StringIO()):
        return run_path(str(ROOT/"sources"/str(pr)/name))


def tangent():
    raw=fixture("verify_frozen.py",1713)
    E=2*(raw["R"]+raw["M"]*raw["K"])
    S=2*raw["M"]*raw["T"]

    def mul(a,b,m):
        x,y=a
        z,w=b
        return (x*z+250*y*w)%m,(x*w+y*z)%m

    def powring(a,n,m):
        r=(1,0)
        for bit in bin(n)[2:]:
            r=mul(r,r,m)
            if bit=="1":
                r=mul(r,a,m)
        return r

    base=(39480499,2496966)
    p=1439
    q=p**3
    z=powring(base,E+S*1010400,p**4)[1]
    c,w=100*z*z+18,100*z**4+36*z*z+5
    assert w%p**2==0 and w%p**3 and pchar(11,p)==-1
    w0=25*(w//p**2)
    assert w0%p==218
    a,b,k=395,1407,326
    pts=[]
    for u in range(p):
        v=(-k-a*u)*pow(b,-1,p)%p
        if (u*u-11*v*v-w0)%p==0:
            pts.append((u,v))
    assert pts==[(1219,982)]
    uu,vv=pts[0]

    def quadratic_lift(root,A,D,depth):
        mod=p
        for _ in range(depth-1):
            f=A*root*root-D
            assert f%mod==0
            root+=(-f//mod*pow(2*A*root,-1,p)%p)*mod
            mod*=p
        return root

    ystar=quadratic_lift(413,22,-c,3)
    h_values=[]
    for j in (808389013,2479460860):
        xi=2+Fraction(j,p**4+1)
        h=2*xi/(11+xi*xi)
        h_values.append(h.numerator*pow(h.denominator,-1,q)%q)
    assert [h%p**2 for h in h_values]==[280462]*2
    h0=h_values[0]
    A=(pow(100,-1,p)-z*pow(110*h0*ystar,-1,p))%p
    B=-pow(50*h0,-1,p)%p
    delta=(A*A-B*B*pow(11,-1,p))%p
    k0=(9*pow(100,-1,p*p)-z*z*pow(2,-1,p*p)-ystar*z*pow(5*h0,-1,p*p))%(p*p)
    assert (A,B,delta,k0)==(a,b,1174,k*p)
    assert (11*a*vv+b*uu)%p==0
    other=(9*pow(100,-1,p)-z*z*pow(2,-1,p)+ystar*z*pow(5*h0,-1,p))%p
    assert other==313 and pchar(other,p)==-1

    read=[set(),set()]
    for t in range(p):
        u=uu+p*t
        v=quadratic_lift(vv,11,u*u-w0,2)
        y=quadratic_lift(413,22,2*p*u-c,3)
        for j,h in enumerate(h_values):
            K=(9*pow(50,-1,q)+11*y*y*pow(100,-1,q)-(p*v+10*y*z)*pow(50*h,-1,q))%q
            assert K%p**2==0
            read[j].add(K//p**2)
    assert read==[{1},{7}] and pchar(7,p)==-1
    assert powring(base,S*719*p**3,p**4)==(1,0)
    print("1713: full tangent mod-p^2 conic disk",p,"carries",sorted(read[0]),sorted(read[1]))

    # Eliminate the old packet's zero equation against W(Z)=0, then check
    # each allowed prime against the scale, squares and actual progression.
    norms=[(58,217,{2:10,5:3,11:1,67:1,3853:1,280603:1}),
           (6441,24254,{2:10,5:5,11:1,31:1,191:1,864029:1,87920023:1}),
           (133,502,{2:10,5:4,11:1,128857:1,3196847:1}),
           (71,266,{2:10,5:3,11:1,62473:1,2614987:1})]
    slopes=[(2017,10228,5576),(2017,11252,3016),(2017,11528,1676),
            (2017,11596,1112),(2297,12768,1710),(2297,12882,0),
            (2297,11704,5054),(3061,16472,6106)]
    h_set=set()
    for den,x,y in slopes:
        N=x*x+y*y
        L=isqrt(N*(11*N+100*den*den))
        assert L*L==N*(11*N+100*den*den)
        h_set.add(Fraction(N,L))
    assert h_set=={Fraction(x,y) for x,y,_ in norms}
    hard=[]
    for x,y,f in norms:
        a,b=3600*y*y+19800*x*x,1000*y*y+484*x*x
        result=100*b*b-36*a*b+5*a*a
        assert prod(p**e for p,e in f.items())==result
        for p in f:
            assert all(p%d for d in range(2,isqrt(p)+1))
            if p in (2,5,11) or x*y%p==0 or pchar(11,p)!=-1:
                continue
            assert a%p
            s=-b*pow(a,-1,p)%p
            if pchar(s,p)<0 or pchar(-(50*s+9)*pow(11,-1,p),p)!=1:
                continue
            step,start=powring(base,S,p),powring(base,E,p)
            if step==(1,0):
                assert start[1]**2%p!=s
                hard.append((p,1))
                continue
            assert p==87920023 and s==63259803
            assert powring(step,827,p)==(1,0) and step!=(1,0)
            z0,x0=20096782,36570261
            assert z0*z0%p==s and x0*x0%p==(1+250*s)%p
            for X,Z in product((x0,-x0),(z0,-z0)):
                target=mul((X,Z),(start[0],-start[1]),p)
                assert powring(target,827,p)!=(1,0)
            hard.append((p,827))
    assert sorted(hard)==[(67,1),(280603,1),(2614987,1),(87920023,827)]
    print("1713: old eight packet slopes all-orbit exclusion, remaining local candidates",sorted(hard))


def exponent_family():
    b=3**540-3**113+7986363
    divisor=441*39929
    def G(x,m):
        return (pow(x,27,m)-pow(x,20,m)+b)%m

    C,r=divmod(5**270-5**200+b,divisor)
    assert not r and C%384==65 and C%7==1
    step=718704
    for block in (128,27,49,39929):
        assert pow(25,step,block)==1
    assert prod((128,27,49,39929))==384*divisor
    widths=[]
    for modulus in (343,2401):
        values=[G(pow(25,5+step*j,modulus),modulus) for j in range(49)]
        expected=[j for j in range(49) if (j%7==3 if modulus==343 else j==17)]
        assert pow(25,step*49,modulus)==1
        assert [j for j,v in enumerate(values) if not v]==expected
        widths.append(len(expected))
    for j in range(49):
        A=13*17*39929*(27*pow(25,7*(5+step*j),7)-20)
        assert A%7==3
        assert all((x*x+1)*(x*x-A)%7 for x in range(7))
    assert G(5,17)==0 and (27*5**26-20*5**19)%17
    lifts=[5+17*i for i in range(17) if G(5+17*i,17**2)==0]
    assert len(lifts)==1
    A=13*17*39929*(27*pow(lifts[0],7,289)-20)
    assert A%17==0 and A%289
    assert gcd(2370,C)==1
    print("1714: full 49-phase modulus cross-check",widths,"17-adic simple root mod 289",lifts[0],"literal C mod 7",C%7)


if __name__=="__main__":
    repair()
    tangent()
    exponent_family()

