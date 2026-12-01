"""Independent exact Wave 177 controls."""
import ast
from decimal import Decimal, localcontext
from fractions import Fraction as F
from itertools import product
from math import gcd, isqrt, prod
from pathlib import Path

ROOT=Path(__file__).resolve().parent

def constants(pr,names):
    tree=ast.parse((ROOT/f"sources/{pr}/check.py").read_text())
    return {n.targets[0].id:ast.literal_eval(n.value) for n in tree.body
            if isinstance(n,ast.Assign) and len(n.targets)==1
            and isinstance(n.targets[0],ast.Name) and n.targets[0].id in names}

def sift_and_switch():
    lo,hi,M,a=6000000000,6002000000,1512,287
    s,t=3**8+5**8,3**16+5**8
    k,p,z,D=443,443,20000,10000
    b=(a-s)*pow(k,-1,M)%M
    B=isqrt(hi)
    sieve=bytearray(b"\1")*(B+1)
    sieve[:2]=b"\0\0"
    for q in range(2,isqrt(B)+1):
        if sieve[q]:
            sieve[q*q::q]=b"\0"*((B-q*q)//q+1)
    primes=[q for q in range(2,B+1) if sieve[q]]
    def factor(n):
        out=[]
        for q in primes:
            if q*q>n:
                break
            while n%q==0:
                out.append(q)
                n//=q
        if n>1:
            out.append(n)
        return out
    survivors=[]
    for n in range(lo+1+(a-lo-1)%M,hi+1,M):
        P,rem=divmod(n-s,k)
        if rem or factor(P)!=[P]:
            continue
        qs=[p for p in factor(n-t) if p%4==3]
        if any(p<=z for p in qs):
            continue
        assert (n-s)==p*P and P%D!=0 and P>D
        if qs:
            q1,q2=qs
            m=(n-t)//(q1*q2)
            A=m*q1
            assert gcd(A,k*M)==1
            # Independently solve the two progressions before pairing the forms.
            v=-(t-s)*pow(A,-1,k)%k
            w=(a-t)*pow(A,-1,M)%M
            q0=v+k*((w-v)*pow(k,-1,M)%M)
            j=(q2-q0)//(k*M)
            assert q0+k*M*j==q2
            assert lo<t+A*q0+A*k*M*j<=hi
            assert (A*q0+t-s)//k+A*M*j==P
        survivors.append((n,P,qs))
    assert survivors==[(6000204455,13543583,[24979,238471]),(6001544087,13546607,[])]
    assert factor(47**2)==[47,47] and 47**2==47**2+0**2
    # Build coefficients by multiplying squarefree local factors.
    cf={1:F(1)}
    for q in primes:
        if q>D:
            break
        if q<7 or q%4!=3 or M%q==0:
            continue
        g=F(2-int((t-s)%q==0),q)
        cf.update({q*j:x*g/(1-g) for j,x in list(cf.items()) if q*j<=D})
    G=sum(cf.values())
    removed=sum(x for j,x in cf.items() if j<=D//p and j%p!=0)
    assert (10**6*(1-removed/(G*(1-F(2,p))))**2)//1==283637
    # Exact artificial-mark product identity on an explicit finite weighted set.
    artificial=(7,11,19)
    g={q:F(1,q-1) for q in artificial}
    total=F(0)
    marked={q:F(0) for q in artificial}
    for bits in product((0,1),repeat=3):
        weight=prod(g[q] if b else 1-g[q] for q,b in zip(artificial,bits))
        total+=weight
        for q,b in zip(artificial,bits):
            if b:
                marked[q]+=weight
    assert total==1 and marked==g
    print("independent native reverse scan, switch, weight",survivors,283637)
    print("repeated inert factors are kappa exclusions; artificial mark mass verified")

def moving_offset():
    c=2
    # Write D=(51*T^4+B*T^2+C+B*T^-2+51*T^-4)/10^6.
    B=-204+1000*(36-14*c)
    C=306-2000*(36-14*c)+10**6*(5-c*c)
    A=F(51,10**6)
    a=F(B,102)
    b=(F(C,51)-a*a)/2
    assert (F(B,10**6)-2*A*a*b,A*(1-b*b))==(F(-136430,2601),F(-306341035,132651))
    with localcontext() as ctx:
        ctx.prec=60
        d=Decimal
        gamma=d(39480499)+d(2496966)*d(250).sqrt()
        units=[d(50)+d(7)*d(51).sqrt(),d(271)+d(12)*d(510).sqrt()]
        assert d(2)**26<gamma<d(2)**27 and all(3<u<600 for u in units)
        K=d("1.4")*30**6*d(3)**d("4.5")*4**2*(1+d(4).ln())*100*100*200
        assert K<d(10)**20
        assert 2*(d(2601).ln()+d(3000).ln()+d(50000).ln())<100
        e=d(10)**25
        assert d(10)**20*(1+130*d(10).ln())*(1+(60*e).ln())<e
    # Independent linear orbit and negative-root Cornacchia orientation.
    u,z=1,0
    for _ in range(8):
        u,z=39480499*u+250*2496966*z,2496966*u+39480499*z
    W=100*z**4+36*z*z+5
    x,y=W,(-pow(2,(W-1)//4,W))%W
    while y*y>W:
        x,y=y,x%y
    v=isqrt(W-y*y)
    assert y*y+v*v==W
    c=y-7*z*z
    assert len(str(abs(c)))==124 and W-(7*z*z+c)**2==v*v
    print("independent logarithmic margins and Laurent coefficients; old hit 8, offset digits 124")

def clock_rows():
    a=constants(1835,{"F","I","L","K"})
    fs,ins,ls,known=(a[name] for name in ("F","I","L","K"))
    t=3**34884
    C1=(185*(t*t+1)+306*t)//(26**2*17*known[-1])
    C2=(185*(t*t+1)-306*t)//(8**2*17*prod(known[:-1]))
    R=3**45216*prod(known)*C1*C2
    H=185**2
    def value(D,m):
        return (H*D+(R%m)*pow(D,-1,m))*pow(2,-1,m)%m
    def row(D,i,m):
        D%=m
        if i==0:
            return D%4==1 and (H*D+R%m*pow(D,-1,m))%m==54
        if i==1:
            return value(D,3)==2
        v=value(D,m)**2
        if i>=9:
            return all((v-pow(3,e,m))%m for e in ls)
        p=fs[i-2]
        want={j for j in range(1,8) if (j&(i-1)).bit_count()%2}
        exact={(j,2 if (v-pow(3,e,m))%m==0 else 1)
               for j,e in enumerate(ls,1) if (v-pow(3,e,p))%p==0}
        return {j for j,d in exact}==want and (m==p or all(d==1 for j,d in exact))
    steps=(128,3,*(p*p for p in fs),*ins)
    misses=[]
    carries=[]
    for flags in product((0,1),repeat=4):
        u=prod(q for q,on in zip(known,flags) if on)
        values=(u,u*C1,u*C2,u*C1*C2)
        misses.append({i for i,m in enumerate(steps) if not any(row(D,i,m) for D in values)})
        for i,p in enumerate(fs,2):
            base=[D for D in values if row(D,i,p)]
            if base and not any(row(D,i,p*p) for D in values):
                assert base==[u*C2]
                d=base[0]%(p*p)
                carries.append((u,p,[j for j in range(p) if not row(d*(1+p*j),i,p*p)]))
    both=set.intersection(*misses)
    assert sorted(fs[i-2] for i in both)==[1181,5501,956353,5301533]
    assert min(map(len,misses))==5
    assert sorted(carries)==[(385829,73,[0,2,5,47]),(1372393753,53,[0,10,11,12])]
    print("independent bilateral clock table",5,sorted(carries))

sift_and_switch()
moving_offset()
clock_rows()
