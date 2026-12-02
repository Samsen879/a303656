"""Independent D13 congruence and native controls, plus the fixed H91 panel."""
from ast import Assign,Name,literal_eval,parse
from collections import Counter
from fractions import Fraction as F
from functools import cache
from itertools import product
from math import gcd,isqrt,prod,lcm
from pathlib import Path

BASE=Path(__file__).resolve().parent/"sources"


def heads(a,b,d,e):
    return 3*b+2*e-13*(3*a+2*d),-2*b+3*e-13*(-2*a+3*d)


def d13_lean_controls():
    for a,b,d,e in product(range(26),repeat=4):
        x,y=heads(a,b,d,e)
        assert (x%26==y%26==0)==((a-b)%2==(d-e)%2==(b-8*e)%13==0)
    marks=[]
    for a,b in ((130,55188),(3510,2044)):
        d,e,B,C=6481,1107,3**15,3**3
        assert 2*a*b==B-C and 2*d*e==B+C
        x,y=(F(v,26) for v in heads(a,b,d,e))
        assert x.denominator==y.denominator==1
        norms=[2*((x+h)**2+(y+k)**2) for h,k in
               ((0,0),(3*a,-2*a),(2*d,3*d),(3*a+2*d,-2*a+3*d))]
        U=norms[0]+B
        assert norms==[U-B,U-C,U+C,U+B] and 26*U==169*a*a+b*b+169*d*d+e*e
        marks.append((U,a//13))
    assert marks==[(390321727,10),(353310319,270)]
    for k in range(12):
        assert ((marks[1][0]-marks[0][0])%13**k==0)==((270-10)%13**(k+1)==0)
    print("D13 symbolic controls: 26^4 exact coordinate residue cases and the sharp 13 digit")


def d13_physical_controls():
    raw=(BASE/"2264/stock13.py").read_text()
    assert raw==(BASE/"2269/stock13.py").read_text()
    data={}
    prefix=raw.split("\nmods = (32,13,73,53)\n")[0]
    exec(compile(prefix,"pinned stock fixture","exec"),data)
    A,B,C,L,H,d,e,G=(data[k] for k in ("A","B","C","L","H","d","e","G"))
    marks,hs,ins=(data[k] for k in ("F","E","I"))
    P,Q=marks[-2:]
    f,g=919,123343105382171675857
    stock=[t for t in data["packets"] if t!=(f*g,1)]
    assert len(stock)+1==len(data["packets"])
    def left(rank):
        # Source expansion makes the earliest packet the least significant digit.
        out=1
        for prime,depth in stock[:16]:
            rank,j=divmod(rank,depth+1)
            out*=prime**j
        assert rank==0
        return out
    right=sorted(prod(p**j for (p,_),j in zip(stock[16:],ds)) for ds in
                 product(*(range(e+1) for _,e in stock[16:])))
    def mod(x,m):
        return x.numerator*pow(x.denominator,-1,m)%m
    def evaluate(a):
        a=F(a)
        b=A/a
        x,y=(v/26 for v in heads(a,b,d,e))
        U=F(169*a*a+b*b+169*d*d+e*e,26)
        ns=[2*((x+h)**2+(y+k)**2) for h,k in
            ((0,0),(3*a,-2*a),(2*d,3*d),(3*a+2*d,-2*a+3*d))]
        assert ns==[U-B,U-C,U+C,U+B]
        rows=[]
        for i,p in enumerate(marks,1):
            u=mod(U,p*p)
            rs=[(u*u-pow(3,k,p*p))%(p*p) for k in hs]
            if all(rs) and [int(r%p==0) for r in rs]==[(i&j).bit_count()%2 for j in range(1,8)]:
                rows.append(p)
        bad=tuple(p for p in ins if any((pow(mod(U,p),2,p)-pow(3,k,p))%p==0 for k in hs))
        return b,x,y,U,tuple(rows),bad
    inputs=((0,1,1,f,89048,48673),(1,0,1,f,2729,56484),(1,1,1,g,82596,233795))
    controls=[]
    for i,j,k,internal,ix,iy in inputs:
        a=G//Q**(1-j)*P**i*73**k*internal*left(ix)*right[iy]
        b,x,y,U,rows,bad=evaluate(a)
        assert rows==(P,Q) and b.denominator==1 and (x.denominator,y.denominator,U.denominator)==(13,13,13)
        assert (a<L or a>H) and U>data["V"] and mod(b,13)!=8*e%13 and bad
        controls.append((a,b,U,bad))
    assert [r[-1] for r in controls]==[(7,31),(7,),(23,)]
    a,b,oldU,_=controls[1]
    words={13:5,3:1,32:1,P**2:1,Q**2:1,73**2:20,1181**2:102,29**2:3,
           5501**2:716,53**2:10,7:2,11:1,19:1,23:1,31:1,101399:1}
    z,M=0,1
    for p,r in words.items():
        z+=M*((r-z)*pow(M,-1,p)%p)
        M*=p
    den=101*M+1
    lam=F(z+M*round(F((L+H)*den-2*a*z,2*a*M)),den)
    a2=a*lam
    b2,x,y,U,rows,bad=evaluate(a2)
    assert L<=a2<=H and B<U<=data["V"] and mod(b2,13)==8*e%13
    assert gcd(lam.numerator,lam.denominator)==1
    assert (b%lam.numerator!=0 or a%lam.denominator!=0) and a2.denominator>1 and b2.denominator>1
    assert (mod(U,64),mod(U,3))==(27,2) and rows==marks and not bad
    assert tuple(mod(U,p*p) for p in (P,Q))==tuple(mod(oldU,p*p) for p in (P,Q))
    print("Independent fixed-stock reads: three dual-large points fail literal gates; rational correction has seven rows but nonintegral divisors")


def h91():
    env={}
    for stmt in parse((BASE/"2268/check.py").read_bytes()).body:
        if isinstance(stmt,Assign) and len(stmt.targets)==1:
            node=stmt.targets[0]
            if isinstance(node,Name) and node.id in ("E","S"):
                env[node.id]=literal_eval(stmt.value)
    E,S=env["E"],env["S"]
    b,B=399680053537090,2136761495307287
    p=20278919
    D=457*2017
    x,z=39480499,2496966

    def index(j):
        return E+S*(b+B*j)
    def pell(k,m):
        def mul(X,Y):
            return tuple(sum(X[2*i+j]*Y[2*j+t] for j in range(2))%m
                         for i in range(2) for t in range(2))
        one=(1,0,0,1)
        g=(x,250*z,z,x)
        out=one
        while k:
            if k&1:
                out=mul(out,g)
            g=mul(g,g)
            k//=2
        return out[0],out[2]
    def read(j,m):
        z=pell(index(j),m)[1]
        return ((100*z*z+36)*z*z+5)%m
    assert pell(2*S*B*D,p)==(1,0)
    assert all(pell(2*S*B*(D//l),p)!=(1,0) for l in (457,2017))
    lift=pell(S*D,p*p)
    assert lift[0]==1 and 0<lift[1]<p*p and lift[1]%p==0
    assert [(read(j,p*p)%p,read(j,p*p)//p) for j in (53566,341072)]==[(0,7686968),(0,9093280)]
    assert read(53567,p)!=0
    xx,yy=(pell(2*(index(341072)+sign*index(53566)),p)[0] for sign in (-1,1))
    assert (xx+yy)%p==24642 and xx*yy%p==7041
    # Full finite prefix in the fixed two-label class, generated via pairs of prime powers.
    R=10**7
    sieve=bytearray([1])*(R+1)
    sieve[:2]=b"\0\0"
    for l in range(2,isqrt(R)+1):
        if sieve[l]:
            sieve[l*l::l]=bytes((R-l*l)//l+1)
    lim=(R-1)//22
    labels=[l for l in range(5,lim//5+1,4) if sieve[l] and B%l]
    candidates=set()
    for i,l in enumerate(labels):
        if l*l>lim:
            break
        for j in range(i+1,len(labels)):
            q=labels[j]
            if l*q>lim:
                break
            a=l
            while a*q<=lim:
                c=q
                while a*c<=lim:
                    n=22*a*c+1
                    if n%5 in (1,4) and sieve[n]:
                        candidates.add(n)
                    c*=q
                a*=l
    assert all(all(q%j for j in range(2,isqrt(q)+1)) for q in (p,457,2017))
    assert len(candidates)==1160
    m=prod(candidates)
    for j in (53566,341072,534570,822076,53567):
        assert gcd(read(j,m),m)==1
    print("H91 separate matrix replay: 1160 eligible prefix units, ordinary step and two in-window valuation-one hits")


if __name__=="__main__":
    d13_lean_controls()
    d13_physical_controls()
    h91()
