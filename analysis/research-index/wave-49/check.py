from fractions import Fraction as F
from hashlib import sha1, sha256
from json import loads
from math import comb
from pathlib import Path

HERE = Path(__file__).resolve().parent
B = 18981
C = 20186395111860173428050
U = 696150
W = 156026934144900
K = C - U*((127*103*131*151+1)//2)
N, a, b = C//2, U//2, (U+W)//2
M = 4*84**2*2**(2*B)
A = (4+129**2)*M
SCALE = 10**70


def verify_source_map():
    rows=loads((HERE/"source-map.json").read_text())["sources"]
    for row in rows:
        raw=(HERE/row["local_path"]).read_bytes()
        assert sha1(f"blob {len(raw)}\0".encode()+raw).hexdigest()==row["git_blob"], row
    m=HERE/"manifest.json"
    if m.exists():
        for row in loads(m.read_text())["files"]:
            raw=(HERE/row["path"]).read_bytes()
            assert len(raw)==row["bytes"] and sha256(raw).hexdigest()==row["sha256"],row
    print("frozen Git blobs",len(rows))


def exact_log(p,q):
    # Use three short range-reduced logs: ln 2, ln(3/2), ln(5/4).
    z=F(p-q,p+q)
    take=80
    value=sum((2*z**j/j for j in range(1,2*take,2)),F(0))
    rest=2*z**(2*take+1)/((2*take+1)*(1-z*z))
    low=value*SCALE
    high=(value+rest)*SCALE
    return (low.numerator//low.denominator,
            -((-high.numerator)//high.denominator))


def add(*args):
    return (sum(x for x,_ in args),sum(y for _,y in args))


def mul(n,x):
    return (n*x[0],n*x[1]) if n>=0 else (n*x[1],n*x[0])


LOG2=exact_log(2,1)
LOG3=add(LOG2,exact_log(3,2))
LOG5=add(mul(2,LOG2),exact_log(5,4))
Y,X0,X1,X2,z,w=(mul(n,lg) for n,lg in ((N,LOG5),(N,LOG3),((K+U)//2,LOG3),
                                        (K//2,LOG3),(a,LOG5),(b,LOG5)))


def gt(label,left,right):
    assert left[0]>right[1], label
    return left[0]-right[1]


def weak_compositions(degree,arity):
    if arity==1:
        yield (degree,)
    else:
        for n in range(degree+1):
            for rest in weak_compositions(degree-n,arity-1):
                yield (n,*rest)


def native():
    variables=(Y,X0,X1,X2,z,w)
    intervals=sorted(add(*(mul(e,x) for e,x in zip(es,variables)))
                     for degree in range(9) for es in weak_compositions(degree,6))
    assert len(intervals)==comb(14,6)==3003
    assert 8*M<2**38647 and A<2**38647
    gap=min(y[0]-x[1] for x,y in zip(intervals,intervals[1:]))
    assert gap>38647*LOG2[1]
    high=sorted(add(mul(j,Y),mul(k,X0)) for j in range(5) for k in range(5-j))
    spread=add(mul(2*(C-K),LOG3),mul(4,w),mul(38130,LOG2))
    assert min(y[0]-x[1] for x,y in zip(high,high[1:]))>spread[1]
    assert len(high)==15
    print("native separation",len(intervals),"literal monomials;",len(high),"high groups")

    for label,lhs,rhs in (
        ("Y>X0",Y,X0), ("X0>X1",X0,X1), ("X1>X2",X1,X2),
        ("X2>w",X2,w), ("w>z",w,z), ("z>1",z,(0,0)),
        ("Y>256w",Y,add(w,mul(8,LOG2))),
        ("w>64z",w,add(z,mul(6,LOG2))),
        ("Y>w^3*2^38025",Y,add(mul(3,w),mul(38025,LOG2))),
        ("X2^2>16Y",mul(2,X2),add(Y,mul(4,LOG2))),
        ("X0^3<YX2^2/64",add(Y,mul(2,X2)),add(mul(3,X0),mul(6,LOG2))),
        ("bootstrap w^2",mul(3,X0),add(mul(2,Y),w)),
        ("bootstrap X0*w^2/Y",mul(2,X0),add(Y,w)),
        ("bootstrap c^2",mul(6,X2),add(mul(38028,LOG2),mul(3,X0),mul(2,Y),w)),
        ("integral equality",Y,add(mul((8*A).bit_length(),LOG2),X0,mul(2,w))),
        ("prior X2^3>64Y^2*w",mul(3,X2),add(mul(2,Y),w,mul(6,LOG2))),
        ("prior X2^2>64Y*w",mul(2,X2),add(Y,w,mul(6,LOG2)))):
        gt(label,lhs,rhs)
        print("PASS",label)

    d=170000
    assert min(C-K-U,C-U-W)>0 and all(x%2==0 for x in (C,K,U,W))
    assert (84*2**B)*2<2**38647 and 12*A<2**38020
    assert 13*M*(1+129**2*(1+256+3*128**2))<2**38020
    assert a//2>d and b>3*a+d and N>3*b+d
    assert b//2+a>3*a+d and b//2>2*a+d and a>d
    assert 4*(M*M+36*M)<5**a and 512*M<5**100000
    assert b-a>100000
    print("PASS coefficient and literal split-depth comparisons")


if __name__=="__main__":
    verify_source_map()
    native()
