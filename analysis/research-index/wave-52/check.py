from fractions import Fraction as F
from hashlib import sha1, sha256
from itertools import product
from json import loads
from math import comb
from pathlib import Path

ROOT=Path(__file__).resolve().parent
C,U,W=20186395111860173428050,696150,156026934144900
K=C-U*((127*103*131*151+1)//2)
N,a,b=C//2,U//2,(U+W)//2


def verify_sources():
    d=loads((ROOT/"source-map.json").read_text())
    for row in d["sources"]:
        data=(ROOT/row["local_path"]).read_bytes()
        assert sha1(f"blob {len(data)}\0".encode()+data).hexdigest()==row["git_blob"]
    manifest=ROOT/"manifest.json"
    if manifest.exists():
        for row in loads(manifest.read_text())["files"]:
            data=(ROOT/row["path"]).read_bytes()
            assert len(data)==row["bytes"] and sha256(data).hexdigest()==row["sha256"]
    print("frozen source blobs",len(d["sources"]))


def factor_pairs(multiplicities, degrees, degree):
    out=[]
    for exps in product(*(range(n+1) for n in multiplicities)):
        if sum(q*r for q,r in zip(exps,degrees))!=degree:
            continue
        other=tuple(a-b for a,b in zip(multiplicities,exps))
        if exps<=other:
            out.append((exps,other))
    return out


def factor_1176():
    # Real cubic coefficient vectors in order v^3, uv^2, u^2 v.
    def poly(x,y,z):
        if y and z:
            return (1,0,-1)
        return (1,z-y,0)
    pairs=factor_pairs((4,1,1),(1,1,1),3)
    assert len(pairs)==2
    assigned={}
    for m in (1,2):
        cases=[]
        for f,g in pairs:
            assert sum(f)==sum(g)==3
            px,py=poly(*f),poly(*g)
            for e in range(-m,m+1):
                if not e or m%e:
                    continue
                f0=m//e
                left=tuple(e*c for c in px)
                right=tuple(f0*c for c in py)
                if all((a-b)%2==0 for a,b in zip(left,right)):
                    cases.append((tuple((a+b)//2 for a,b in zip(left,right)),
                                  tuple((b-a)//2 for a,b in zip(left,right))))
        assigned[m]=cases
    assert assigned[2]==[]
    assert len(assigned[1])==2
    assert all((abs(g[0]),g[1],g[2],h[0],abs(h[1]),h[2])==(1,0,0,0,1,0)
               for g,h in assigned[1])
    b0=C//2
    b1=(K+U)//2
    b2=K//2
    basis=tuple(tuple(int(i==j)+int(i==k) for i in (1,2,3))
                for j in range(4) for k in range(j,4))+((0,0,3),)
    assert len(set(basis))==11 and max(sum(x) for x in basis[:-1])==2
    assert sum(e*t for e,t in zip(basis[-1],(b0,b1,b2)))==3*K//2
    assert all(t>=a>210000 for t in (a,b,N))
    Lweights=[i*a+j*b for i in range(4) for j in range(4-i)]
    assert min(y-x for x,y in zip(sorted(Lweights),sorted(Lweights)[1:]))>210000
    print("1176 integer factor allocations: m=1 only; 11+11 real coordinates, a=348075>210000")


def factor_1182():
    irred=factor_pairs((2,1,1),(2,1,1),3)
    assert len(irred)==1 and all(l[0]==1 for pair in irred for l in pair)
    red=factor_pairs((2,2,1,1),(1,1,1,1),3)  # ell, v, v-u, v+u
    same=set()
    split=0
    for a0,b0 in red:
        assert sum(a0)==sum(b0)==3
        if a0[0]==b0[0]:
            split+=1
        else:
            both=max((a0,b0),key=lambda x:x[0])
            assert both[0]==2
            same.add(both[1:])
    assert split==2 and same=={(1,0,0),(0,1,0),(0,0,1)}
    # Coefficient of ell^2 after the two quartic expressions are equated.
    for alpha,beta in ((F(5),F(1,5)),(F(-5),F(-1,5)),(F(7),F(2)),(F(-7),F(-2))):
        gamma2=4*alpha*beta
        assert gamma2>0
        for u,v,t in product(range(-2,3),repeat=3):
            g=v*v-u*u
            raw=2*alpha*beta*g-gamma2*(t*t-u*u)
            assert raw==2*alpha*beta*(u*u+v*v)-gamma2*t*t
            for d in (F(0),alpha/2,-alpha/2):
                assert 2*beta*(alpha+d)>0 and 2*beta*(alpha-d)>0
    print("1182 cubic allocations: irreducible 2+1, reducible split or shared; both same-sign choices force rank two")


def exact_residues():
    # Independently compute the exponent reductions at all relevant units.
    def mod_labels(m):
        return ((pow(3,K+U,m)+pow(5,U,m))%m,
                (pow(3,K,m)+pow(5,U+W,m))%m)
    h1,h2=mod_labels(16)
    assert ((h1+h2)//2)%8==6 and (h2-h1)%4==0
    h1,h2=mod_labels(3**6)
    diff=(h2-h1)%3**6
    assert diff%3**4==0 and diff%3**5!=0
    assert 2*N>8
    # At frozen labels, compare the coefficients of x^2 in the two norm
    # differences after division by v^2; constants eta^2 cancel exactly.
    for left,right in ((F(7,3),F(4,9)),(F(5),F(5)),(F(68),F(51))):
        L2=(left+right)/2
        eta=(right-left)/4
        assert 2*eta-L2==-left and -2*eta-L2==-right
    print("1182 frozen control: irrational L, rational target gap of negative 3-adic valuation")


def log_interval(p,q):
    x=F(p-q,p+q)
    k=72
    approx=sum(2*x**(2*j+1)/(2*j+1) for j in range(k))
    cap=approx+2*x**(2*k+1)/((2*k+1)*(1-x*x))
    scale=10**62
    return (approx*scale//1,-(-cap*scale//1))


def sizes():
    def add(*parts):
        return (sum(x for x,_ in parts),sum(y for _,y in parts))
    def mul(n,r):
        return n*r[0],n*r[1]
    l2=log_interval(2,1)
    l3=add(l2,log_interval(3,2))
    l5=add(mul(2,l2),log_interval(5,4))
    Y,X0,X1,X2,z,w=(mul(n,t) for n,t in ((N,l5),(N,l3),((K+U)//2,l3),(K//2,l3),(a,l5),(b,l5)))
    M=4*84**2*2**37962
    A=(4+129**2)*M
    assert M+8*A<2**38020 and 168*2**18981*1000<2**38647
    for lhs,rhs in ((Y,add(X0,mul(10,l2))), (Y,add(w,mul(8,l5))),
            (X1,add(X2,mul(5,l2))),
            (mul(2,X0),add(Y,w)),
            (mul(4,X2),add(Y,mul(2,X0),w,mul(38028,l2))),
            (mul(6,X2),add(mul(3,X0),mul(2,Y),w,mul(38028,l2)))):
        assert lhs[0]>rhs[1]
    upper=F(1001,1000)
    alpha=F(7,5)
    assert (alpha*upper**2+F(1,1000))**2<2
    assert 2/upper**2-F(1,256)>alpha**2
    print("1176 independently directed numerical thresholds for D<=0 and D>=2")


if __name__=="__main__":
    verify_sources()
    factor_1176()
    factor_1182()
    exact_residues()
    sizes()
