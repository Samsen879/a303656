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


def pell():
    D,d=2396217167350200,2662463519278
    assert D==900*d
    p44=ROOT/"sources/1244/verify.py"
    assert p44.read_bytes()==(ROOT/"sources/1247/verify_parent.py").read_bytes()
    prior=loads((ROOT/"inputs/wave61-pell.json").read_text())["1238"]
    K,H=int(prior["n"]),int(prior["T"])
    assert (K,H)==(extract(p44,"K"),extract(p44,"H"))
    inherited={(r["c"],r["e"]):(r["p"],r["four_residues"][0]//r["p"]) for r in prior["large_joint_gates"]}
    assert inherited==extract(p44,"old")
    pool=extract(p44,"pool")
    new=extract(p44,"new")
    small=prior["small_joint_gates"]
    N=30*lcm(84,81,*(p*p for p in (3,7,11,19,23,31,67,263)),
              *(r[2]**2 for r in pool),*(p*p for p,_ in inherited.values()))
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

    def crt(rows):
        modulus=prod(m for m,_ in rows)
        return sum(r*(modulus//m)*pow(modulus//m,-1,m) for m,r in rows)%modulus,modulus

    # Recompute all seven first-order root sets, not just the two discarded ones.
    transfers={}
    for c,e,p,h,values in pool:
        assert inert(p)
        assert exact_order(h,lambda k:power(4*H*k,p)==(1,0))==h
        q=p*p
        assert exact_order(h*p,lambda k:power(4*H*k,q)==(1,0))==h*p
        roots=[a for a in range(h) if raw(K+H*a,c,e,p)==0]
        assert roots==[a for a,_,_ in values]
        for a,r,b in values:
            residues=[raw(K+H*(a+h*u),c,e,q) for u in (0,1,2,p-1)]
            assert residues==[p*((r+b*u)%p) for u in (0,1,2,p-1)] and b%p
        transfers[c,e]=roots
    assert transfers[1,36]==[1] and {a%11 for a in transfers[1,40]}=={2,9}
    assert transfers[2,49]==[576,925] and transfers[2,85]==[82,1419]
    J,L=crt([(p*h,a) for _,_,p,h,a,_ in new])
    assert (J,L)==(extract(p44,"J"),extract(p44,"L"))
    n,T=K+H*J,H*L
    A,M=crt([(131*263,110),(67,0)])
    assert (A,M)==(516905,2308351)
    n2,T2=n+T*A,T*M
    initial=dict(inherited)
    initial.update({(c,e):(p,r) for c,e,p,_,_,r in new})
    final=dict(initial)
    final.update({(1,40):(263,247),(2,85):(67,4)})

    # Candidate provenance distinguishes the original #213 assigned primes from this search.
    table=extract(ROOT/"inputs/verify_nine.py","ROWS")
    assignments={(c,e):p for c,e,p,*_ in table}
    assert (assignments[1,40],assignments[2,85])==(463,211)
    blocks=[]
    for c,e,p,L0 in ((1,40,5039,229),(2,85,11383,1)):
        assert inert(p)
        assert exact_order(L0,lambda k:power(4*T*k,p)==(1,0))==L0
        rr=[raw(n+T*k,c,e,p) for k in range(L0)]
        assert all(rr)
        if p==11383:
            assert rr==[36]
        blocks.append({"c":c,"e":e,"p":p,"period":L0,"min_residue":min(rr)})
    lifts=[]
    for c,e,p,h,a,r,b in ((1,40,263,131,110,247,59),(2,85,67,1,0,4,43)):
        assert inert(p)
        q=p*p
        assert exact_order(h,lambda k:power(4*T*k,p)==(1,0))==h
        assert exact_order(h*p,lambda k:power(4*T*k,q)==(1,0))==h*p
        roots=[k for k in range(h) if raw(n+T*k,c,e,p)==0]
        assert roots==([110,116] if p==263 else [0])
        rr=[raw(n+T*(a+h*j),c,e,q) for j in range(p)]
        assert rr==[p*((r+b*j)%p) for j in range(p)]
        zero=rr.index(0)
        assert zero==(134 if p==263 else 56) and rr.count(0)==1
        lifts.append({"p":p,"shallow_period":h,"deep_period":h*p,"shallow_roots":roots,
                      "base_class":a,"zero_lift":zero,"slope":b})

    groups=[]
    for base,step,rules in ((n,T,initial),(n2,T2,final)):
        assert power(base,84)[1]==0 and power(step,84)==(1,0)
        assert (500*168**4)%28224==(180*168**2)%28224==0
        squares=[]
        for (c,e),(p,r) in sorted(rules.items()):
            assert inert(p) and 0<r<p
            q=p*p
            period=exact_order(4,lambda k:power(step*k,q)==(1,0))
            rr=[raw(base+step*i,c,e,q) for i in range(4)]
            assert rr==[p*r]*4
            squares.append({"c":c,"e":e,"p":p,"unit_period":period,"residues":rr})
        static=[]
        for row in small:
            c,e,p,a=(row[k] for k in ("c","e","p","valuation"))
            if p==2:
                assert a+2<=6 and e//2**a%4==3
                static.append({"c":c,"e":e,"p":2,"odd_part_mod4":3})
                continue
            q=p**(a+1)
            h=1
            while power(h*step,q)!=(1,0):
                h+=1
                assert h<=q*q
            rr=[raw(base+i*step,c,e,q) for i in range(h)]
            assert rr==[e%q]*h and rr[0]%p**a==0 and rr[0]!=0 and a%2==1 and inert(p)
            static.append({"c":c,"e":e,"p":p,"period":h,"residue":rr[0]})
        groups.append({"base":str(base),"step":str(step),"joint_count":len(squares)+len(static),
                       "mod_p_sq":squares,"static":static})
    assert [g["joint_count"] for g in groups]==[38,40]
    print("Pell 38/40 certified, 60 + 68 four-class values, exact lift zeros 134/56")
    return {"joint":groups,"blocked":blocks,"new_lifts":lifts,
            "pool_shallow_roots":{f"{c},{e}":r for (c,e),r in transfers.items()}}


def bridges():
    rows=[]
    for n,p,want in ((1,2647,(1323,147)),(2,2278207,(1139103,126567)),(3,5834431,(2917215,324135))):
        k,j=n+2,n+1
        assert inert(p)
        assert (factors(p-1)[3],factors(p-1)[7])==(k,j)
        t=(pow(9,(p-1)//3,p),pow(5,(p-1)//7,p))
        assert 1 not in t
        pp=tuple(exact_order(p-1,lambda i:pow(a,i,p)==1) for a in (9,pow(5,18,p)))
        assert pp==want
        rows.append({"n":n,"p":p,"orders":pp,"nontrivial_frobenius_reads":t})
    P=(7,19,31,11,71)
    q=2647
    t=278084640683
    assert t%216==11 and t%q==479 and all(t%p==3 for p in P)
    read=lambda u,v,p:(pow(9,u,p)+pow(5,5+18*v,p))%p
    hits=[]
    for i,j in product(range(3),range(49)):
        u,v=2205*i,15*j
        assert all(read(u,v,p)!=3 for p in P)
        if read(u,v,q)==479:
            hits.append((i,j))
    assert hits==[(0,0)]
    m=[[int((i,j) not in hits) for j in (0,1)] for i in (0,1)]
    assert m==[[0,1],[1,1]]
    assert F(1,2)+F(1,6)+F(1,7)+F(1,42)==F(5,6)
    print("Haar three primes, all 147 addresses, one hit, determinant -1, survival 1/6")
    return {"rows":rows,"grid":[3,49],"hits":hits,"survival_minor":m,"union_budget":"5/6"}


def local_rotation():
    E,U,W=20186395111860173428050,696150,156026934144900
    K=E-U*(127*103*131*151+1)//2
    def calc(q):
        x,u,v,z,w=[pow(a,b,q) for a,b in ((3,E//2),(3,(K+U)//2),(3,K//2),(5,U//2),(5,(U+W)//2))]
        return (4*x*x-(v-u)**2-(w-z)**2)%q
    assert calc(512)==64 and calc(13)==8
    assert pow(8,6,13)==12
    return {"xi_1_mod512":64,"xi_1_mod13":8}


if __name__=="__main__":
    pins()
    ledger={"pell":pell(),"1246":bridges(),"1248":local_rotation()}
    p=ROOT/"arithmetic.json"
    if "--ledger" in sys.argv:
        p.write_text(dumps(ledger,indent=2)+"\n")
    elif p.exists():
        assert loads(dumps(ledger))==loads(p.read_text())
