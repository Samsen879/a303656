from contextlib import redirect_stdout
from fractions import Fraction as F
from io import StringIO
from itertools import product
from json import loads
from math import gcd, isqrt, lcm, prod
from pathlib import Path
from runpy import run_path

ROOT = Path(__file__).resolve().parent


def valuation(n, p):
    assert n
    v=0
    while n%p==0:
        n//=p
        v+=1
    return v


def factors(n):
    d=2
    out={}
    while d*d<=n:
        while n%d==0:
            out[d]=out.get(d,0)+1
            n//=d
        d+=1
    if n>1:
        out[n]=1
    return out


def order(a,p):
    r=1
    for k in range(1,p):
        r=r*a%p
        if r==1:
            return k
    raise AssertionError(p)


def hybrid():
    def compile_panel(panel, pin_moduli):
        periods={(q,a):order(a,q) for q,_ in panel for a in (9,25)}
        rows={}
        digits=lambda a,o: {(a,p,i) for p,e in factors(o).items() for i in range(e)}
        protected=set().union(*(digits(a,m) for a,m in zip((9,25),pin_moduli)))
        for q,avoid in panel:
            reads=set()
            axes=[]
            ws={}
            for a,m in zip((9,25),pin_moduli):
                o=periods[q,a]
                w=1
                while pow(a,o,q**(w+1))==1:
                    w+=1
                e=max(factors(t).get(q,0) for t in [m]+[periods[r,a] for r,_ in panel if r!=q])
                ws[a]=(w,e,o)
                if w==1 and not avoid:
                    axes.append({(a,q,0),(a,q,1)})
            D=1 if avoid else min(w+e for w,e,_ in ws.values())
            size=0
            if avoid or D>1:
                orders=[(a,o*q**max(D-w,0)) for a,(w,e,o) in ws.items()]
                size=prod(o for a,o in orders)
                reads=set().union(*(digits(a,o) for a,o in orders))
            rows[q]=reads,axes,size
        return rows,protected

    def all_legal(rows,protected):
        legal=[]
        for qbits in product((0,1),repeat=len(rows)):
            keep={q for q,bit in zip(rows,qbits) if bit}
            block=protected.union(*(rows[q][0] for q in keep))
            if all(any(not block.intersection(axis) for axis in rows[q][1]) for q in rows if q not in keep):
                legal.append(keep)
        min_keep=min(legal,key=len)
        assert all(min_keep<=k for k in legal)
        return min_keep

    panel=[(7,False),(11,False),(43,False),(947,False),(1583,True)]
    rows,pins=compile_panel(panel,[1,1])
    kept=all_legal(rows,pins)
    assert kept=={1583}
    sizes={q:row[2] for q,row in rows.items()}
    assert sizes=={7:441,11:275,43:815409,947:0,1583:89383}
    cut=F(sum(sizes.values())-sizes[1583],sum(sizes.values()))
    assert F(90125,100000)<cut<F(90135,100000)
    rows,pins=compile_panel([(7,False),(43,False)],[129,903])
    assert all_legal(rows,pins)=={7,43}
    reads,axes,_=rows[43]
    assert all(pins&axis for axis in axes)
    assert all((pins|reads)&axis for axis in rows[7][1])

    n=1508477111
    i=152380727277240
    checks=[]
    for q,a in ((7,9),(11,25),(43,9),(947,9)):
        r=(n-pow(9,i,q**3)-1)%q**3
        checks.append((q,a,valuation(r,q),(i if a==9 else 0)%q**2))
    assert checks==[(7,9,0,0),(11,25,0,0),(43,9,2,32),(947,9,0,0)]
    assert (n-pow(9,i,1583)-1)%1583

    captured={}
    for line in (ROOT/"receipts/pr-1715.stdout").read_text().splitlines():
        if line.startswith('["') and not line.startswith('["211'):
            record=loads(line)
            captured[record[0]]=record[1:5]
    assert captured=={
        "base":["live",905508,815409,3],"hybrid":["live",89383,89383,1],
        "budget base":["resource_limit",716,441,0],"budget hybrid":["live",89383,89383,1],
        "boundary":["live",815949,815409,6],"forced overwrite":["extinct",815963,815409,7]}
    print("1715: exhaustive keep subsets, table sizes",sizes,"relative saving",cut,"original valuations",checks)


def bridge():
    with redirect_stdout(StringIO()):
        raw=run_path(str(ROOT/"sources/1717/verify_frozen.py"))
    E=2*(raw["R"]+raw["M"]*(raw["K"]+1010400*raw["T"]))

    def root_coord(e,mod):
        def mul(U,V):
            x,y=U
            z,w=V
            return (x*z+250*y*w)%mod,(x*w+y*z)%mod
        P=(1,0)
        for bit in bin(e)[2:]:
            P=mul(P,P)
            if bit=="1":
                P=mul(P,(39480499,2496966))
        return P[1]

    p=1439
    pp=p*p
    xi=2+F(808389013,p**4+1)
    m=20*xi/(11-xi**2)
    a,b=15*m/17,8*m/17
    B=lcm(a.denominator,b.denominator)
    A,C=int(B*a),int(B*b)
    n0=A*A+C*C
    L=isqrt(n0*(11*n0+100*B*B))
    assert L*L==n0*(11*n0+100*B*B)
    h=F(n0,L)
    assert gcd(A,C,B)==1 and valuation(B,83)==1 and n0%83
    assert all((100*z**4+36*z*z+5)%83 for z in range(83))
    assert pow(11,41,83)==1 and pow(-1,41,83)==82

    J0=55775640
    mod=20*B*pp*lcm(J0,8*L**3)
    z=root_coord(E,mod)
    def read(x,q):
        x=F(x)
        return x.numerator*pow(x.denominator,-1,q)%q
    tz=read(F(45379278,10)/h,pp)
    residues=[(read(a*(z+tz)-b*k,pp),read(b*(z+tz)+a*k,pp)) for k in (p,-p)]
    assert set(residues)=={(371998,759513),(85637,1555280)}

    # Enumerate neighboring integers on each independent coordinate lattice.
    candidates=[]
    for r,s in residues:
        for u in range(0,20,5):
            for v in range(20):
                if (u*u+v*v)%20!=1:
                    continue
                x=r+pp*((u-r)*pow(pp,-1,20)%20)
                w=s+pp*((v-s)*pow(pp,-1,20)%20)
                P=20*pp
                c0=(a*z-x)//P
                c1=(b*z-w)//P
                for dx,dw in product((0,1),repeat=2):
                    X=x+P*(c0+dx)
                    W=w+P*(c1+dw)
                    candidates.append((max(abs(X-a*z),abs(W-b*z)),X,W))
    hits=sorted(set(candidates))
    H,X,W=hits[0]
    assert H==F(69998471521735249978462383094305,25737573249119865464295359)
    assert 2719699<H<2719700<hits[1][0]
    assert gcd(X,W)==1 and abs(15*W-8*X)==J0
    assert X%5==0 and (X*X+W*W)%20==1
    mu,J=15*X+8*W,15*W-8*X
    assert (15*mu-8*J,8*mu+15*J)==(289*X,289*W)
    y=F(10*(B*(A*X+C*W)-n0*z),L)
    N=X*X+W*W
    n1=2*(A*X+C*W)
    g1=F(n0*(200*B*z+11*n1)+n1*(100*B*B+11*n0),2*L)
    G=F(n0*(100*z*z+18+11*N)+n1*(200*B*z+11*n1)+N*(100*B*B+11*n0)-g1*g1,2*L)
    Y=G-(N-y*y)/h
    assert N*(100*z*z+18+11*N)-4-G*G==11*y**4+(100*z*z+18)*y*y-4-Y*Y
    assert read(G,5*pp)==7842550 and valuation(G.numerator,3)-valuation(G.denominator,3)==-6
    print("1717: independent minimum radius",H,"primitive det",J0,"center mod 5p^2",7842550,"v3", -6)


def blocks():
    ds=[j for j in range(1,8722) if 8721%j==0]
    W,K={},{}
    for d in ds:
        support=factors(d)
        K[d]=8*d*prod(p-1 for p in support)//prod(support)
        phi=F(1)
        for bits in product((0,1),repeat=len(support)):
            k=d//prod(p for bit,p in zip(bits,support) if bit)
            t=3**(8*k)+1
            phi=phi/t if sum(bits)%2 else phi*t
        assert phi.denominator==1
        W[d]=phi.numerator >> valuation(phi.numerator,2)
    edges=[(d,e,gcd(W[d],W[e])) for d in ds for e in ds if d<e and gcd(W[d],W[e])>1]
    assert edges==[(1,17,17)]
    def V(d,m):
        return W[d]*pow(3,-K[d],m)%m
    assert F(8,3**8-1)<F(1,100)
    ps=(7,13,73,6481)
    for p in (*ps,41):
        expected=[] if p==41 else [1,3,17,51]
        assert [d for d in ds if V(d,p)!=1]==expected
    assert all(W[d]**2%25==pow(3,K[d],25) for d in ds)
    table=[]
    for a,j in product((-1,0,1),repeat=2):
        rs=[9*V(1,p)*pow(V(3,p),a,p)*pow(V(51,p),j,p)%p for p in ps]
        gcdval=40*prod(p for p,r in zip(ps,rs) if r*r%p==1)
        t=(rs[2]-pow(rs[2],-1,73))*pow(2,-1,73)%73
        table.append((gcdval,(1-81*(1+t*t))%73 if t else None))
    assert table==[(520,65),(40,47),(280,25),(40,25),(40,47),(280,65),(40,72),(40,72),(265720,None)]
    p=73
    q=p*p
    asqr={x*x%p for x in range(p)}
    assert sum((66-16*pow(u,-2,p))%p in asqr for u in range(1,p))==36
    b,c=3**46189,3**11305
    A,B=(b*b-c*c)//2,(b*b+c*c)//2
    for d,e,want in ((57,10,18),(513,2314,36)):
        X=3**e*W[1]*W[3]*W[51]
        Y=W[d]
        r,s=(X*X-Y*Y)//2,X*Y
        rho=X*pow(Y,-1,q)%q
        assert (rho+1)%p==0 and (rho+1)//p==want and gcd(A,r)==265720
        H=(r*r+s*s)%q
        R=((A//p)*pow(r//p,-1,q))**2+(B*pow(s,-1,q))**2
        Gs=[G for G in range(1,q) if G%p and (H*G*G-2*G+R)%q==0]
        if d==57:
            assert not Gs
        else:
            assert 1055 in Gs and r.bit_length()==8220 and A%r and B%s==0
    print("1718: Möbius blocks",len(ds),"sole collision",edges,"nine exact terminals",table,"singular accepted",36)


if __name__=="__main__":
    hybrid()
    bridge()
    blocks()

