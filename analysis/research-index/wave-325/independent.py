from ast import parse, literal_eval
from functools import cache
from fractions import Fraction as F
from hashlib import sha256
from itertools import product
from math import gcd,isqrt,prod
from pathlib import Path
import json

ROOT=Path(__file__).resolve().parent


@cache
def log(y):
    y=F(y)
    assert y>=1
    e=y.numerator.bit_length()-y.denominator.bit_length()
    if y<F(2)**e:
        e-=1
    def atanh(x):
        z=(x-1)/(x+1)
        s=sum(2*z**(2*j+1)/(2*j+1) for j in range(68))
        return s,s+2*z**137/(137*(1-z*z))
    a,b=atanh(y/F(2)**e)
    l,u=atanh(F(2))
    return a+e*l,b+e*u


def refund():
    Z=2**26
    eps=F(27,10000)
    c=F(99,100)*F(693147,10**6)*2**30
    axes=F(91,100)*c,F(621,1000)*c
    factors=(2,4,8)
    stops=tuple(tuple((4*A*s)//Z for s in factors) for A in axes)
    assert stops==((79,159,319),(54,109,218))
    J=max(stops[0])
    assert J*Z<2**35 and min(axes)>35
    z=log(Z)[0]
    grid=10**18
    lm=[None]+[F(log(j)[0]*grid//1,grid) for j in range(1,J+1)]
    lu=[None]+[F(-((-log(j)[1]*grid)//1),grid) for j in range(1,J+1)]
    def w(n,j):
        return (n%2,4*int(n%8==4),4*int(n%8==0))[j]
    # Direct computation for each endpoint, no running logsum in the source verifier.
    L=[]
    for j in range(3):
        weights=[None]+[F(w(k,j),k) for k in range(1,J+1)]
        vals=[F(0),F(0)]
        for K in range(2,J+1):
            prime=sum(weights[k]*(2*eps+(1+eps)*(lu[K]-lm[k])) for k in range(1,K))/z
            higher=F(isqrt(K*Z),Z)*sum(weights[1:K+1])
            if j==2:
                higher+=F(2,Z)*sum(F(1,k) for k in range(1,K//2+1))
            bound=lm[K]/2-F((1,4,4)[j],Z)-prime-higher
            vals.append(max(vals[-1],F(bound*10**12//1,10**12)))
        L.append(vals)
    cut=sum(row[8] for row in L)
    assert cut==F(2938520225261,10**12)
    rows=[]
    for i,limits in enumerate(stops):
        M=sum(L[j][K] for j,K in enumerate(limits))
        # Integer-grid summation by parts for the upper-end price.
        T=sum(F(Z,s)*(K*L[j][K]-sum(L[j][1:K]))
              for j,(s,K) in enumerate(zip(factors,limits)))
        rows.append((M,T))
    assert tuple(rows)==(
        (F(6586154913239,10**12),F(765454714600015872,244140625)),
        (F(6170533966361,10**12),F(539666048681377792,244140625)))
    h=sum(F(1,k) for k in range(1,9))
    W=sum(F(w(k,j),k) for k in range(1,9) for j in range(3))
    assert 3*log(8)[0]/2-F(5,Z)-W*(2*eps+(1+eps)*log(8)[1])/z-4*h*isqrt(8*Z)/Z>F(27,10)
    assert 8*Z<4*min(axes)
    for X in (F(403,4),F(401,4),F(403,3),F(403,2)):
        N=(2*X)//1-X//1
        assert abs(N-X)<=F(1,2)
        for s in (3+25,27+1,9+25):
            assert (2*X-s)//1-(X-s)//1==N
    print("2519 independent retained mass, cutoffs and right-end Abel",cut,stops,tuple(rows))


@cache
def phi(j):
    d={k for k in range(1,isqrt(j)+1) if j%k==0}
    d|={j//k for k in d}
    a,r=divmod(3**j-1,prod(phi(k) for k in sorted(d-{j})))
    assert not r
    return a


def sha_num(n):
    return sha256(format(n,"x").encode()).hexdigest()


def lattice():
    dpath=ROOT/"sources/2521"
    axes=json.loads((dpath/"axes.json").read_bytes())
    case=json.loads((dpath/"bridge_case.json").read_bytes())
    p,rs=json.loads((dpath/"cubic.json").read_bytes())
    assert p==13 and len(rs)==1
    poly=tuple(int(x,16) for x in rs[0])
    assert len(poly)==4 and poly[-1]
    B,C=3**92378,3**22610
    A,S=(B-C)//2,(B+C)//2
    H=3**34884
    N0=(H*H+1)//2
    assert S==C*N0
    roots=[]
    for f in axes:
        a=int(f["a_hex"],16)
        d=f["q"]*3**f["ell"]*prod(phi(j) for j in f["J"])
        b,t=A//a,S//d
        assert a*b==A and d*t==S
        sigma=(b-13*a)**2+(t-13*d)**2
        u=B+sigma//26
        assert sigma%26==0 and sha_num(u)==f["expected_U_hex_sha256"]
        assert (u%64,u%3)==(27,2) and B<u and u*u<=2*B*B+25
        roots.append((u%2**32,t,d,sigma))
    assert tuple(r[0] for r in roots)==(1694572635,337744603)
    tag,t,d,sigma=roots[0]
    original=int(case["k_hex"],16)
    assert sha_num(C*original)==case["source_t_sha"]
    assert sha_num(S%(C*original))==case["source_remainder_sha"]
    K=original+985*(81*11*23*29*31)
    assert K&1 and (C*K-t)%(256*13)==0 and N0%K!=0
    assert (S-d*C*K)%(256*13)==0 and gcd(C*K,256*13)==1
    r0=2**5500
    assert sum(c*pow(-K,j,N0) for j,c in enumerate(poly))%N0==0
    assert sum(abs(c)*r0**j for j,c in enumerate(poly))<K-r0
    content=gcd(*poly)
    assert tuple((c//content)%13 for c in poly)==(12,0,7,9)
    tab=tuple(sum((c//content)*x**j for j,c in enumerate(poly))%13 for x in range(13))
    assert all(tab)
    outer=2**7627
    def count(Y):
        return prod(1+(K-Y-1)//(5*Y**i) for i in range(5))
    assert count(outer)//N0==717 and count(2*outer)<=N0
    bridge=tuple(int(v,16) for v in case["bridge"])
    quot,rem=divmod(H,K)
    q=quot+int(2*rem>K)
    widths=[]
    for Y in (r0,outer):
        vals=[]
        for k in (K,K+Y):
            r=F(C*k)-F(13*N0,k)
            rad=sigma-r*r
            assert r>0 and rad>0
            i=isqrt(rad.numerator//rad.denominator)
            assert i*i<=rad<(i+1)**2
            vv=(-i-int(i*i<rad),-i)
            vals.append(vv)
        lo,hi=vals[0][1],vals[1][0]
        assert bridge[0]<lo<hi<bridge[1]
        assert all(2*q-1<F(2*H,k)<2*q+1 for k in (K,K+Y))
        j0=abs(H-q*K)-q*Y
        assert j0>0 and ((j0*j0+1)//(K+Y)).bit_length()==37371
        widths.append((hi-lo).bit_length())
    assert widths==[41338,43465]
    print("2521 independent cubic closed divisors",tab,"count ratio",717,"physical widths",widths)


def moments2520():
    pfile=ROOT/"sources/2520/verify.py"
    data={stmt.targets[0].id:literal_eval(stmt.value)
          for stmt in parse(pfile.read_text()).body
          if stmt.__class__.__name__=="Assign" and stmt.targets[0].__class__.__name__=="Name"
          and stmt.targets[0].id in ("E","S")}
    E,S=data["E"],data["S"]
    g=gcd(E,S)
    d,R=divmod(S,657*275*g)
    assert not R and d.bit_length()==755 and d%221==0 and gcd(d,330)==1
    left=d
    ps=[]
    for j in range(2,17924):
        if left%j==0:
            ps.append(j)
            left//=j
            assert left%j
    assert left==1 and len(ps)==89
    R=F(9*d,6*prod(p-1 for p in ps))
    assert R<3 and 104*R<320 and F(52*3*8**3,160000)<F(1,2)
    def ring(m):
        def red(a,b):return (a%m,b%m) if m else (a,b)
        def add(x,y):return red(x[0]+y[0],x[1]+y[1])
        def mul(x,y):
            a,b=x;c,d=y
            return red(a*c-49284*b*d,a*d+b*c-356*b*d)
        def mat(A,B):
            return [add(mul(A[2*i],B[j]),mul(A[2*i+1],B[2+j])) for i in (0,1) for j in (0,1)]
        def tr(n,t):
            A=[t,(-1,0),(1,0),(0,0)]
            q=[(1,0),(0,0),(0,0),(1,0)]
            while n:
                if n&1:
                    q=mat(q,A)
                A=mat(A,A)
                n//=2
            return add(q[0],q[3])
        return tr
    for a,bits in ((1,37897),(2,86129)):
        tr=ring(0)
        x,y=tr(221*5**a,(0,1))
        u,v=tr(221*11,(-356,-1))
        x,y=x-u,y-v
        norm=x*x-356*x*y+49284*y*y
        assert norm.bit_length()==bits and gcd(norm,ring(norm)(15*g*d,(38,0))[0]-1)==1

    p=8566145281
    m=p**3
    def lift(x,f,df):
        # Newton at the full modulus instead of successively lifting digits.
        for _ in range(2):
            x=(x-f(x)*pow(df(x),-1,m))%m
        assert not f(x)%m
        return x
    t=lift(2397345324-3,lambda t:t*t-10,lambda t:2*t)
    f=lambda x:x**4+356*x**3+49286*x*x+356*x+1
    df=lambda x:4*x**3+1068*x*x+98572*x+356
    u,v=(lift(x,f,df) for x in (4706502153,1680348962))
    a=(3+t)**2%m
    def fr(axes,exp):
        x,y,z=(pow(q,e,m) for q,e in zip(axes,exp))
        return pow(x,-2,m)*prod((x*pow(y,s,m)*pow(z,t,m)-1)%m
                                for s,t in product((-1,1),repeat=2))%m
    for ex,dep,q0 in (((60,1,-119),1,1086831063),((-76306,219347,-79179),2,7282686733)):
        e=tuple(x*y for x,y in zip(ex,(70,7,110)))
        real,other=fr((a,u,v),e),fr((a,v,u),e)
        assert other%p and gcd(real,m)==p**dep
        assert real*other//p**dep%p==q0
    print("2520 independent order-221 companion matrix gcds; native Fricke depths 1/2; virtual probability gate")


if __name__=="__main__":
    refund()
    lattice()
    moments2520()

