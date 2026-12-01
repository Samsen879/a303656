"""Exact independent arithmetic for the Wave 266 audit."""
from ast import Assign, Name, Tuple, literal_eval, parse
from fractions import Fraction as F
from itertools import combinations, product
from json import dumps, loads
from math import gcd, isqrt, lcm, prod
from pathlib import Path
from random import Random
from runpy import run_path
from sys import path

HERE=Path(__file__).resolve().parent
SRC=HERE/"sources"


def fields(pr,file,names):
    out={}
    for node in parse((SRC/str(pr)/file).read_text()).body:
        if not isinstance(node,Assign):
            continue
        for t in node.targets:
            if isinstance(t,Name) and t.id in names:
                out[t.id]=literal_eval(node.value)
            elif isinstance(t,Tuple) and any(isinstance(a,Name) and a.id in names for a in t.elts):
                vals=literal_eval(node.value)
                for a,v in zip(t.elts,vals):
                    if isinstance(a,Name) and a.id in names:
                        out[a.id]=v
    assert set(out)==set(names)
    return out


def prime(n):
    return n>=2 and all(n%j for j in range(2,isqrt(n)+1))


def crt(rows):
    """Use the extended CRT, accepting shared moduli only when compatible."""
    x,P=0,1
    for a,q in rows:
        g=gcd(P,q)
        if (a-x)%g:
            return None
        c=q//g
        if c>1:
            x+=P*((a-x)//g*pow(P//g,-1,c)%c)
        P*=c
    return x,P


def root_floor(n,k):
    lo,hi=0,1<<((n.bit_length()+k-1)//k)
    while hi-lo>1:
        mid=(lo+hi)//2
        if mid**k<=n:
            lo=mid
        else:
            hi=mid
    return lo


def check_2228():
    d=fields(2228,"verify.py",("W","a","X","N","u","v"))
    W,a,X,N,u,v=(d[k] for k in ("W","a","X","N","u","v"))
    s,t=3**10+5**8,3**12+5**8
    assert gcd(a-s,W)==gcd(a-t,W)==1
    base,P=crt(((a,W),(s,u),(t,v)))
    assert base==N and X<N<=2*X and P==W*u*v
    cut,grid=root_floor(X**340,1000),root_floor(X**300,1000)
    for m,n,h,hp,j in ((u,v,s,t,12215789),(v,u,t,s,13323561)):
        assert prime(m) and m%4==3 and m**1000>X**500
        j0=(a-h)*pow(m,-1,W)%W
        g=pow(n,-1,W*m)
        for T in (X,N-1,N,N+1,2*X):
            z=F(T-hp,P)+F((hp-h)*g,W*m)-F(j0*g,W)
            assert (z-F(T-N,P)).denominator==1
        for j1,expected in ((j,None),(j-1,(3,1))):
            assert min(j1,m-j1)>cut and min(W*j1%m,(-W*j1)%m)>grid
            hit=[]
            for r in range(2,cut+1):
                h0=r*j1//m
                for b in (h0,h0+1):
                    n0=abs(r*j1-b*m)
                    if 0<b<r and gcd(b,r)==1 and 0<r*n0<=cut:
                        hit.append((r,b))
            assert hit==([] if expected is None else [expected])
    print("2228: exact two-orientation CRT endpoint jumps and surviving-versus-removed primitive frequencies verified.")


def ring_pow(base,n,m):
    """Use multiplication matrices, not the source's ring recurrence."""
    x,z=base
    A=(x,250*z,z,x)
    B=(1,0,0,1)
    def times(P,Q):
        return tuple((P[2*i]*Q[j]+P[2*i+1]*Q[j+2])%m
                     for i,j in product(range(2),repeat=2))
    while n:
        if n&1:
            B=times(B,A)
        A=times(A,A)
        n>>=1
    return B[0],B[2]


def check_h91():
    data=fields(2229,"check.py",("E","S","G"))
    assert data==fields(2234,"check.py",("E","S","G"))
    E,S,G=(data[k] for k in ("E","S","G"))
    def w(z):
        return (100*z*z+36)*z*z+5
    def at(t,q,k=1):
        return ring_pow(G,E+t*S,q**k)
    def order(r):
        c=pow(250,(r-1)//2,r)
        assert c in (1,r-1)
        d=r-(1 if c==1 else -1)
        step=ring_pow(G,S,r)
        assert ring_pow(step,d,r)==(1,0)
        for q in range(2,d+1):
            if d%q==0 and prime(q):
                while d%q==0 and ring_pow(step,d//q,r)==(1,0):
                    d//=q
        return d
    # Recompute actual frozen periods, from the split or nonsplit order bound.
    orders={p:order(p) for p in range(3,3548,4) if prime(p)}
    for target,d,roots,lifts in ((1523,761,(92,341),((57,1489,584),(1417,34,899))),
                               (3547,197,(88,166),((2405,1333,243),(285,2214,716)))):
        assert orders[target]==d
        assert all(gcd(r*o,d*target)==1 for r,o in orders.items() if r<target)
        assert gcd(811*1621,d*target)==1
        assert [a for a in range(d) if w(at(a,target)[1])%target==0]==list(roots)
        for a,(c,s,k) in zip(roots,lifts):
            def w2(t):
                return w(at(t,target,2)[1])%(target**2)
            assert w2(a)==c*target and w2(a+d)==(c+s)%target*target
            assert w2(a+d*k)==0 and w2(a+d*(k+1))==s*target
        # Fix complete older reads at explicit unequal depths, then add a target
        # valuation-one residue by CRT. The period bound works at all depths.
        choices=[(127,7),(1439,6)]
        if target>1523:
            choices.append((1523,8))
        B=lcm(811*1621,*(orders[r]*r**(k-1) for r,k in choices))
        t0=43494
        assert w(at(t0,1621,2)[1])%1621**2==1224*1621
        c0=crt(((t0,B),(roots[0],d*target)))
        assert c0 is not None
        t,_=c0
        assert all(at(t,r,k)==at(t0,r,k) for r,k in choices+[(1621,2)])
        assert w(at(t,target,2)[1])%target**2==lifts[0][0]*target
    assert orders[127]==2 and (S&-S)==64
    assert all(w(at(t,127)[1])%127 for t in (0,1))
    for q in (3,11,23,811):
        assert all(w(at(t,q)[1])%q for t in range(orders[q]))
    # The derivative at a root can vanish only at the listed exceptional primes.
    sample=F(100,250**2)-F(36,250)+5
    assert sample==F(48576,10000) and 48576==2**6*3*11*23
    print("2229/2234: all 3547-panel inert step orders, both root clocks and arbitrary-depth CRT control through depth eight verified.")


def check_2230():
    path.insert(0,str(SRC/"2230"))
    try:
        ns=run_path(str(SRC/"2230"/"shared_wedge.py"))
    finally:
        path.pop(0)
    join=ns["join"]
    orient=ns["oriented"]
    def oracle(M,D,allowed,window,a0,b0):
        f,L,H,lo,hi=window
        hits=[]
        for v in range(L,H+1):
            if v%f or a0%v:
                continue
            for u in range(int(-((-lo*v)//1)),int((hi*v)//1)+1):
                if gcd(u,v)>1 or b0%u:
                    continue
                for a in allowed:
                    if (u-a*v)%M==0:
                        hits.append((a,u,v,a0//v*u,b0//u*v))
        return sorted(hits)
    M,w,a0,b0,d,e=ns["fixture"]()
    allowed=set(range(0,M,5))
    hit,p,st=join(M,5,("lifts",[0],[]),w,a0,b0)
    assert hit==oracle(M,5,allowed,w,a0,b0)
    assert [(c,u,v,a,b,orient(a,b,d,e)) for c,u,v,a,b in hit]==[
        (3785,5,4,60,796,68650),(4205,5,6,40,1194,None)]
    assert (st["lattice setups"],st["affine runs"],st["raw points"])==(1,1,43)
    assert st["denominator divisions"]+st["numerator divisions"]==13
    hit2,p2,_=join(M,5,("lifts",[0],[3785]),w,a0,b0,loads(dumps(p)))
    assert dumps(p)==dumps(p2) and hit2==hit[1:]
    rnd=Random(266)
    for _ in range(200):
        D,k=rnd.randint(1,11),rnd.randint(1,7)
        M=D*k
        f=rnd.randint(1,5)
        lo=F(rnd.randint(1,7),rnd.randint(1,7))
        hi=lo+F(rnd.randint(0,10),rnd.randint(1,7))
        w=f,1,rnd.randint(2,17),lo,hi
        a0,b0=rnd.randint(1,100),rnd.randint(1,100)
        if rnd.randrange(2):
            keep={c for c in range(M) if rnd.randrange(4)==0}
            allowed=keep
            spec="explicit",sorted(keep),[]
        else:
            keep={c for c in range(D) if rnd.randrange(2)}
            allc={c for c in range(M) if c%D in keep}
            veto={c for c in allc if rnd.randrange(4)==0}
            allowed=allc-veto
            spec="lifts",sorted(keep),sorted(veto)
        a,p,_=join(M,D,spec,w,a0,b0,max_raw=20000)
        assert a==oracle(M,D,allowed,w,a0,b0)==join(M,D,spec,w,a0,b0,loads(dumps(p)),max_raw=20000)[0]
    print("2230: reconstructed full address and oriented veto, quotient reuse, and 200 independent projected integer oracles.")


def anchors_2231():
    f=fields(2231,"check.py",("ps","rs","ids"))
    C=(3**540+5**270+7986363-3**113-5**200)//(441*39929)
    T=39929*C
    s=isqrt(T)
    O=[]
    for vec in product((0,1,-1),repeat=6):
        pairs=[(z*e,p) for e,p,z in zip(vec,f["ps"],f["rs"]) if e]
        R,D=crt(pairs)
        j=0
        for i,e in enumerate(vec):
            if e:
                j=3**i+2*j+(e<0)
        O.append((j,D,R))
    O.sort()
    old={}
    for j,i in f["ids"]:
        _,D,R=O[j]
        a,b,pa,pb=D,0,R,1
        z,Q=-R,D
        for n in range(i+1):
            k=(s+z)//Q
            a,pa=k*a+pa,a
            b,pb=k*b+pb,b
            z=k*Q-z
            Q,rem=divmod(T-z*z,Q)
            assert rem==0
        g=gcd(a,b)
        a,b=a//g,b//g
        m=a*a-T*b*b
        assert m*g*g==(-1)**(i+1)*D*Q
        old.setdefault((a,b,m),(j,i))
    return C,T,f["ps"],old


def private_check(ns,subset=None):
    magnitudes=list(map(abs,ns))
    P=prod(magnitudes)
    for i,n in enumerate(magnitudes):
        if subset is not None and i not in subset:
            continue
        a,b=n,gcd(n,P//n)
        while (d:=gcd(a,b))>1:
            a//=d
        assert isqrt(a)**2!=a


def check_2231():
    C,T,ps,old=anchors_2231()
    assert len(old)==14
    dets=[prod(p for p,e in zip(ps,bits) if e) for bits in product((0,1),repeat=6)]
    ms={m for a,b,m in old}
    edge=set()
    raw=0
    for a,b,m in old:
        M=abs(m)
        rho=-a*pow(b,-1,M)%M
        for k in dets:
            k0=k*rho%M
            z=isqrt(T*k*k)
            xs={y for s in (z,-z-1) for y in (s-(s-k0)%M,s-(s-k0)%M+M)}
            raw+=len(xs)
            for x in xs:
                c,u=divmod(a*x+T*b*k,m)
                d,v=divmod(b*x+a*k,m)
                assert u==v==0 and a*d-b*c==k
                g=gcd(k,gcd(c%k,d%k))
                V,rem=divmod(x*x-T*k*k,m*g*g)
                assert rem==0 and V and gcd(C,V)==1
                edge.add((m,V))
    assert raw==2189 and len(edge)==1774
    N=sorted(ms|{v for m,v in edge})
    traces={m*v for m,v in edge}
    assert len(N)==1788 and len(traces)==1774 and not traces.intersection(N)
    assert {-1,1}=={(m*v>0)*2-1 for m,v in edge}
    private_check(N)
    assert any(gcd(m,v)==23*prod(ps) and m*v<0 for m,v in edge)

    # Fix a global first sign and test all pairwise generalized CRT thresholds.
    aa=list(old)
    M=[abs(m) for a,b,m in aa]
    R=[-a*pow(b,-1,abs(m))%abs(m) for a,b,m in aa]
    pairs=[]
    for i,j in combinations(range(14),2):
        g=gcd(M[i],M[j])
        pairs.append((i,j,g//gcd(g,R[i]-R[j]),g//gcd(g,R[i]+R[j])))
    match=[(i,j,t) for i,j,p,q in pairs for t,v in enumerate((p,q)) if v==1]
    assert len(match)==3 and len({i for i,j,t in match}|{j for i,j,t in match})==6
    best=None
    for bits in product((0,1),repeat=13):
        e=(0,*bits)
        k=lcm(*(p if e[i]==e[j] else q for i,j,p,q in pairs))
        assert k%2==0
        if best is None or k<best[0]:
            best=(k,e,1)
        elif k==best[0]:
            best=(k,best[1],best[2]+1)
    assert best is not None and (best[0],best[2])==(11940925841831587860,1)
    packets=[(1,[(i,0),(j,t)]) for i,j,t in match]+[(best[0],list(enumerate(best[1])))]
    samples=[]
    glue=[]
    for k,sides in packets:
        x,L=crt(((-1)**e*k*R[i],M[i]) for i,e in sides)
        value=x*x-T*k*k
        assert gcd(C,value)==1
        samples.append(value)
        if len(sides)==2:
            u,v=(value//aa[i][-1] for i,e in sides)
            glue.append((u*v<0,gcd(u,v).bit_length()))
            assert gcd(u,v)==abs(value)//L
    assert (True,1013) in glue
    private_check(sorted(ms)+samples,set(range(14,18)))
    print("2231: 1788 private endpoint classes, 1774 trace products, three unit pairs, and unique minimum 11940925841831587860 verified.")


if __name__=="__main__":
    check_2228()
    check_h91()
    check_2230()
    check_2231()
