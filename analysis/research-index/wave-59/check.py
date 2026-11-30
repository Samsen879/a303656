from ast import literal_eval, parse
from collections import Counter, defaultdict
from fractions import Fraction as Q
from hashlib import sha1, sha256
from itertools import combinations, product
from json import loads
from math import gcd, isqrt, lcm
from pathlib import Path
import os
import sys

ROOT = Path(__file__).resolve().parent


def pins():
    for row in loads((ROOT/"source-map.json").read_text())["sources"]:
        b = (ROOT/row["local_path"]).read_bytes()
        assert sha1(f"blob {len(b)}\0".encode()+b).hexdigest() == row["git_blob"]
    if (ROOT/"manifest.json").exists():
        for row in loads((ROOT/"manifest.json").read_text())["files"]:
            b = (ROOT/row["path"]).read_bytes()
            assert (len(b), sha256(b).hexdigest()) == (row["bytes"], row["sha256"])


def prime(n):
    return n >= 2 and not any(n%d == 0 for d in range(2,isqrt(n)+1))


def factor(n):
    out = {}
    d = 2
    while d*d <= n:
        while n%d == 0:
            n //= d
            out[d] = out.get(d,0)+1
        d += 1
    if n > 1:
        out[n] = 1
    return out


def order(g,p):
    n = p-1
    for d in factor(n):
        while n%d == 0 and pow(g,n//d,p) == 1:
            n //= d
    return n


def haar():
    def band(P):
        return [(p,order(9,p)) for p in range(P+1,2*P+1) if p%4==3 and prime(p)]
    A,B = band(1000),band(2000)
    out = [int(sum(Q(10**12,p*q*lcm(r,t)) for p,r in U for q,t in V))
           for U,V in ((A,A),(A,B),(B,B))]
    assert (len(A),len(B),out)==(68,125,[173012,45922,80952])

    # Exact ANOVA control on a deliberately non-product active posterior.
    ps = (7,11,19)
    addresses = [(0,0),(0,4),(1,2),(2,0),(3,4),(3,7),(9,1)]
    reads = [tuple((pow(9,u,p)+pow(5,5+18*v,p))%p for p in ps) for u,v in addresses]
    groups = ((0,1),(2,))
    def R(t,J):
        return (Q(sum(all(w[j]!=t[j] for j in J) for w in reads),len(reads))
                * prod_fraction(Q(ps[j],ps[j]-1) for j in J))
    errors = 0
    for t in product(*(range(p) for p in ps)):
        errors += (R(t,(0,1,2))-R(t,groups[0])-R(t,groups[1])+1)**2
    errors /= 7*11*19
    E = 0
    for u,v in product(reads,repeat=2):
        K = [Q(p*(u[j]==v[j])-1,(p-1)**2) for j,p in enumerate(ps)]
        E += K[2]*(K[0]+K[1]+K[0]*K[1])
    E /= len(reads)**2
    assert errors == E > 0
    print("1228 exact pair energy and direct target-space grouped remainder",out,E)


def prod_fraction(xs):
    a = Q(1)
    for x in xs:
        a *= x
    return a


def prune():
    Y=96
    seed=(7,19,31,11,71)
    r={p:(order(9,p),order(pow(5,18,p),p))
       for p in range(7,Y+1,4) if prime(p)}
    high=lambda n: {q for q,e in factor(n).items() if q**(e+1)>Y}
    blocks=defaultdict(list)
    for p,(a,b) in r.items():
        if p in seed:
            assert not (high(a)|high(b))
            continue
        H=high(a)|high(b)
        assert len(H)<=1
        blocks[next(iter(H),0)].append(p)
    assert dict(blocks)=={11:[23,67],0:[43],23:[47],29:[59],13:[79],41:[83]}

    def survivors(U,V,S):
        den=len(U)*len(V)
        reject=[]
        for u in U:
            for v in V:
                mask=tuple(p for p in S if (pow(9,u,p)+pow(5,5+18*v,p))%p==3)
                reject.append(mask)
        bad=sum(bool(t) for t in reject)
        if len(S)==2:
            count=Counter(p for t in reject for p in t)
            assert bad==sum(count.values())-reject.count(tuple(S))
        return Q(den-bad,den)

    seed_period=[lcm(*(r[p][i] for p in (*seed,43))) for i in range(2)]
    assert seed_period==[315,35]
    masses=[]
    for c in range(3):
        U=list(range(c,315,3))
        C=survivors(U,range(35),(*seed,43))
        # Conditional on u mod 3, integrate each remaining block on its own CRT fibre.
        masses.append([C]+[survivors(range(c,3*q,3),range(q),S)
                            for q,S in blocks.items() if q])
    core=sum(line[0] for line in masses)/3
    full=sum(prod_fraction(line) for line in masses)/3
    assert (core,full,full/core)==(Q(21,25),Q(176630524372,237362962837),
                                 Q(4415763109300,4984622219577))
    # Both rows in the nontrivial block must be removed together if either reads this digit.
    assert r[23][0]%11==r[67][0]%11==0
    maxloss=0
    for u0 in range(3):
        for v in range(11):
            data=[tuple((pow(9,u0+3*x,p)+pow(5,5+18*v,p))%p for x in range(11))
                  for p in (23,67)]
            assert all(len(set(row))==11 for row in data)
            for t in product(range(23),range(67)):
                lost=sum(any(row[x]==target for row,target in zip(data,t)) for x in range(11))
                maxloss=max(maxloss,lost)
    assert maxloss==2
    print("1232 CRT masses and sharp two-row worst top-digit loss",core,full,full/core,"2/11")


def pell():
    d,D=2662463519278,2396217167350200
    def mul(A,B,d,n):
        x,y=A
        z,w=B
        return (x*z+d*y*w)%n,(x*w+y*z)%n
    def exp(A,k,d,n):
        x=(1,0)
        for bit in bin(k)[2:]:
            x=mul(x,x,d,n)
            if bit=="1":
                x=mul(x,A,d,n)
        return x

    b,v=3,1
    for _ in range(4):
        b,v=19*b+60*v,6*b+19*v
    assert (b,v)==(6406803,2026009) and b*b-10*v*v==-1
    assert D==100*v*(9*v-b)==900*d
    # Record complete quotient states before multiplying modular convergent matrices.
    a0=isqrt(d)
    assert a0*a0<d
    L=[a0]
    seen=set()
    a,m,q=a0,0,1
    while True:
        m=q*a-m
        q=(d-m*m)//q
        a=(a0+m)//q
        if (m,q) in seen:
            break
        seen.add((m,q))
        L.append(a)
    assert len(seen)==150878 and L[-1]==2*a0
    def gamma(n):
        mod=30*n
        A=(1,0,0,1)
        for a in L[:-1]:
            i,j,k,z=A
            A=((i*a+j)%mod,i,(k*a+z)%mod,k)
        x,y=exp((A[0],A[2]),3,d,mod)
        assert y%30==0 and (x*x-D*(y//30)**2)%n==1
        return x%n,y//30
    K,H=23598564032,80834627480
    assert H==lcm(8,355*4259,41*163)
    g=gamma(84)
    assert exp(g,K,D,84)[1]==0 and exp(g,H,D,84)==(1,0)

    def t(g,k,d,n):
        a,b=exp(g,k,d,n)
        z=2*a*b%n
        return (500*z**4+180*z*z)%n

    tree=parse((ROOT/"inputs/verify_nine.py").read_text())
    rows=next(literal_eval(s.value) for s in tree.body if
              any(getattr(x,"id",None)=="ROWS" for x in getattr(s,"targets",[])))
    vals=[]
    for p,e,Lp,k0,kr in ((4259,73,355,92,126472),(163,9,41,20,2193)):
        assert prime(p) and p%4==3
        n=p*p
        g=gamma(n)
        c,_,_,k,_=next(row for row in rows if row[:3]==(2,e,p))
        old=(c*t((39480499,2496966),k,250,n)+e)%n
        assert old%p==0 and old
        assert exp(g,H,D,n)==(1,0)
        r=lambda j:(2*t(g,k0+j*Lp,D,n)+e)%n
        assert r(0)%p==0 and r(1)%p==0
        slope=((r(1)-r(0))//p)%p
        assert slope
        # Exhaust the whole second exponent digit and compare with the affine lift law.
        for j in range(p):
            assert r(j)==(r(0)+p*j*slope)%n
        j=((old-r(0))//p*pow(slope,-1,p))%p
        assert k0+j*Lp==kr and K%(p*Lp)==kr
        vals.append((p,old,old//p,slope))
    assert [v[2] for v in vals]==[4017,133]
    assert (1,34,563) in [r[:3] for r in rows]
    g=gamma(563)
    orbit={exp(g,k,D,563) for k in range(47)}
    assert len(orbit)==47 and exp(g,47,D,563)==(1,0)
    assert all((t(g,k,D,563)+34)%563 for k in range(47))
    # Independent coefficient comparison after using y^2=1+D U.
    A=(1,748022920,151550056689912000)
    B=(1,-748022560,151550103999024000)
    coeff=lambda V,k:sum(x*y for i,x in enumerate(V) for j,y in enumerate(V) if i+j==k)
    assert tuple(coeff(A,k)+coeff(B,k) for k in range(5))==(2,720,8000+720*D,16000*D,8000*D*D)
    print("1231 two original gate lifts (p,residue,unit,slope), rejected orbit length",vals,len(orbit))


def ball():
    os.chdir(ROOT/"inputs")
    ns={}
    argv=sys.argv[:]
    try:
        s=Path("p16.py").read_text().split("\ndef out(",1)[0]
        exec(compile(s,"<raw only>","exec"),ns)
    finally:
        sys.argv=argv
        os.chdir(ROOT)
    p=11
    m=p**17
    v=(993464750318,333888775,62350240,12210410,1130643233)
    assert tuple(x%p**4 for x in v)==(2779,770,8862,14457,6649)
    assert all(any((x-y)%p**4 for x,y in zip(v,w)) for w in ns["A"])
    def raw(z):
        f,x=ns["raw"]((1,47,9,0),tuple(a+p**4*b for a,b in zip(v,z)),17)
        ff=tuple(ns["original"](x,m))
        assert ff==ns["F"](x,m)
        assert tuple(ff[j] for j in (14,15,28,29,30,31))==f
        return ff
    def pair(z):
        f=raw(z)
        assert f[28]%p**14==0 and (f[29]-7*p*f[28])%p**16==0
        return f[28]//p**14%p,(f[29]-7*p*f[28])//p**16%p
    for a,b,c in [(j,0,0) for j in range(11)]+[(i,i*i+3,2*i+1) for i in range(11)]:
        g=(a+b+2*c)%p
        P,Q=pair((-a+6*b+3*c,a,b,c,0))
        assert (P,Q)==(4*g*(g+2)%p,(2+9*g+6*g*g)%p)
        assert (P-6*(g+10)*(Q-7*P))%p==1
    for V,r in (((2014385238081,333888775,62350240,21068215,8828075778),2),
                ((4047480295129,333888775,62350240,17188350,19110215822),8)):
        f=raw(tuple((a-b)//p**4 for a,b in zip(V,v)))
        assert [(i,x) for i,x in enumerate(f) if x]==[(29,r*p**16)]
    print("1227 separate physical prefix, 22 independent projected evaluations and two raw controls")


if __name__=="__main__":
    pins()
    haar()
    prune()
    pell()
    ball()
