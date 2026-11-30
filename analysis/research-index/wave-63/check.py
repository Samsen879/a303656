from ast import Assign, Expression, literal_eval, parse
from fractions import Fraction as F
from hashlib import sha1, sha256
from functools import cache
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
    p49=ROOT/"sources/1249/verify.py"
    assert p49.read_bytes()==(ROOT/"sources/1252/verify_negative.py").read_bytes()
    prior=loads((ROOT/"inputs/wave62-arithmetic.json").read_text())["pell"]["joint"][-1]
    n0,T0=int(prior["base"]),int(prior["step"])
    K,H,J,L=(extract(p49,v) for v in ("K","H","J","L"))
    assert (n0,T0)==(K+H*(J+516905*L),H*L*2308351)
    inherited={(r["c"],r["e"]):(r["p"],r["residues"][0]//r["p"]) for r in prior["mod_p_sq"]}
    fixed={(c,e):(p,r) for c,e,p,r in extract(p49,"rows")}
    assert len(fixed)==17 and fixed==inherited
    new=extract(p49,"new")
    rules=dict(inherited)
    for e,p,h,a,r,z in new:
        assert inert(p) and (1000*z**4+360*z*z+e)%p==0 and (2,e) not in rules
        rules[2,e]=p,r
    assert len(rules)==len({p for p,r in rules.values()})==24
    N=30*lcm(84,81,5519,187303,*(p*p for p in (3,7,11,19,23,31)),*(p*p for p,r in rules.values()))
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

    crt_rows=[(p*h,a) for _,p,h,a,_,_ in new]
    M=prod(m for m,a in crt_rows)
    A=sum(a*(M//m)*pow(M//m,-1,m) for m,a in crt_rows)%M
    assert (A,M)==(extract(p49,"A"),extract(p49,"M"))
    n,T=n0+T0*A,T0*M

    def roots(e,p,h):
        # Enumerate the orbit through its trace recursion, distinct from the source's pair multiplication.
        assert exact_order(h,lambda k:power(4*T0*k,p)==(1,0))==h
        s=power(4*T0,p)[0]
        a,b=power(4*n0,p)[0],power(4*(n0+T0),p)[0]
        start=a,b
        inv=pow(2*D,-1,p)
        R=[]
        for k in range(h):
            z=(a-1)*inv%p
            if (1000*z*z+360*z+e)%p==0:
                R.append(k)
            a,b=b,(2*s*b-a)%p
        assert (a,b)==start
        return R

    conflicts={}
    for e,p,h,r in ((61,151,19,[14,18]),(61,5519,2759,[88,445]),
                    (65,187303,31217,[361,18462]),(89,311,31,[14])):
        assert inert(p)
        conflicts[p]=roots(e,p,h)
        assert conflicts[p]==r
    for p,m in ((151,19),(5519,31),(311,31)):
        assert not ({k%m for k in conflicts[p]} & {k%m for k in conflicts[187303]})

    additions=[]
    for e,p,h,a,r,_ in new:
        q=p*p
        R=roots(e,p,h)
        assert a in R
        assert exact_order(h*p,lambda k:power(4*T0*k,q)==(1,0))==h*p
        residues=[raw(n0+T0*(a+h*i),2,e,q) for i in (0,1,2,p-1)]
        assert all(v%p==0 for v in residues) and residues[0]==p*r
        b=(residues[1]//p-r)%p
        assert b and residues==[p*((r+b*i)%p) for i in (0,1,2,p-1)]
        additions.append({"e":e,"p":p,"shallow_roots":R,"shallow_unit_period":h,
                          "deep_unit_period":h*p,"onset":a,"slope":b,"bad_lift":(-r*pow(b,-1,p))%p})

    assert power(T,84)==(1,0) and power(n,84)[1]==0
    assert 500*168**4%28224==180*168**2%28224==0
    assert 500*8**4%64==180*8**2%64==0
    dyn=[]
    for (c,e),(p,r) in sorted(rules.items()):
        assert inert(p) and 0<r<p
        q=p*p
        period=exact_order(4,lambda i:power(T*i,q)==(1,0))
        values=[raw(n+i*T,c,e,q) for i in range(4)]
        assert values==[p*r]*4
        dyn.append({"c":c,"e":e,"p":p,"exact_unit_period":period,"four_residues":values})
    assert rules[2,73]==(4259,4017)
    stat=[]
    small=prior["static"]
    for r in small:
        c,e,p=(r[z] for z in ("c","e","p"))
        a=0
        while e%p**(a+1)==0:
            a+=1
        if p==2:
            assert a+2<=6 and e//2**a%4==3
            stat.append({"c":c,"e":e,"p":2,"v2":a,"odd_part_mod4":3})
            continue
        q=p**(a+1)
        h=1
        while power(h*T,q)!=(1,0):
            h+=1
            assert h<=q*q
        values=[raw(n+i*T,c,e,q) for i in range(h)]
        assert inert(p) and a%2==1 and e%q!=0 and values==[e%q]*h
        stat.append({"c":c,"e":e,"p":p,"cycle_length":h,"residue":values[0],"valuation":a})

    forms={(1,e) for e in (24,27,28,30,31,32,34,36,37,38,39,40,41,42,43,44)}
    forms|={(2,e) for e in range(-31,90,4)}
    keys={(r["c"],r["e"]) for r in stat+dyn}
    assert keys==forms and len(dyn)==24 and len(stat)==23 and len(keys)==47
    print("1249 all 47 jointly: 96/96 mod-p^2 values, 23 static gates, original e73 residue 17108403")
    return {"base":str(n),"step":str(T),"k_base":str(A),"k_step":str(M),
            "dynamic":dyn,"static":stat,"seven_new":additions,"conflict_roots":conflicts}


def positives():
    D=2396217167350200
    p52=ROOT/"sources/1252/verify.py"
    coords=extract(p52,"C")
    original=parse((ROOT/"inputs/verify_nine.py").read_text())
    have={0,5,17,18,26,29}
    assert set(coords)==have
    # Recover the six formulas from the pinned original expression and check over
    # enough integer Z to determine every degree-four coefficient.
    node=next(s for s in original.body if getattr(s,"name",None)=="coordinates")
    ret=next(s for s in node.body if s.__class__.__name__=="Return")
    source_coords={literal_eval(k):compile(Expression(v),"<original Z>","eval")
                   for k,v in zip(ret.value.keys,ret.value.values) if literal_eval(k) in have}
    for z in (-3,-1,0,2,5):
        for a,(f,g) in coords.items():
            def ev(u):
                return sum(c*z**i for i,c in enumerate(u))
            assert (ev(f),ev(g))==eval(source_coords[a],{"__builtins__":{}},{"z":z})
            assert ev(f)**2+ev(g)**2==500*z**4+180*z*z+a
    f,g=extract(p52,"f"),extract(p52,"g")
    for u in (-3,-1,0,2,5):
        X=4*u*(1+D*u)
        ev=lambda c:sum(a*u**i for i,a in enumerate(c))
        assert ev(f)**2+ev(g)**2==500*X*X+180*X+2
    cuts=extract(p52,"cuts")
    have.add(2)
    assert sorted(have)==[0,2,5,17,18,26,29]
    assert {a for a,p,s in cuts}==extract(p52,"A")-have and len(cuts)==9
    out=[]
    for a,p,s in cuts:
        assert inert(p)
        den=1-D*s*s
        assert den%p
        y,w=F(1+D*s*s,den),F(2*s,den)
        assert y*y-D*w*w==1 and w/(y+1)==s
        Z=2*y*w
        f=500*Z**4+180*Z**2+a
        assert gcd(f.denominator,p)==1 and f.numerator%p==0 and f.numerator%(p*p)!=0
        residue=(f.numerator*pow(f.denominator,-1,p*p))%(p*p)
        out.append({"offset":a,"p":p,"parameter":s,"residue_mod_p2":residue,
                    "valuation":1,"parametrization_denominator_mod_p":den%p})
    print("1252 seven integer formulas and nine whole-curve valuation-one specializations")
    return {"positive_offsets":sorted(have),"specialization_obstructions":out}


def haar():
    count=34651
    sieve=bytearray(b"\1")*(count+1)
    sieve[:2]=b"\0\0"
    for p in range(2,isqrt(count)+1):
        if sieve[p]:
            sieve[p*p::p]=b"\0"*((count-p*p)//p+1)
    seeds=(7,19,31,11,71)
    fixed=dict(zip((43,127,211,379,631,883),(30,55,124,26,134,243)))
    x,y=(0,100),(945,100)
    p=count
    @cache
    def rs(p):
        return tuple(exact_order(p-1,lambda i:pow(g,i,p)==1) for g in (9,pow(5,18,p)))
    def activation(p):
        v=[p]
        for d in rs(p):
            v += [q**(e+1) for q,e in factors(d).items()]
        return max(v)
    def read(w,q):
        u,v=w
        return (pow(9,u,q)+pow(5,5+18*v,q))%q

    assert 566731091%216==11 and all(566731091%q==3 for q in seeds)
    assert all(read(w,q)!=3 for w in (x,y) for q in seeds)
    assert rs(p)==(693,35) and activation(p)==p and sieve[p]
    assert all(activation(q)<p and 10395%rs(q)[0]==105%rs(q)[1]==0 for q in fixed)
    vv=[10+15*j for j in range(7) if all(read((0,10+15*j),q)!=r for q,r in fixed.items())]
    assert vv==[100] and 10395%693==105%35==0
    assert (read(x,p),read(y,p))==(4022,6657)
    assert y[0]%10395!=0 and y[1]%15==10
    complete=[q for q in range(7,p+1,4) if sieve[q] and q not in seeds]
    old=[q for q in complete if activation(q)<p]
    new=[q for q in complete if activation(q)==p]
    assert new==[p] and len(old)==788 and set(fixed)<=set(old)
    targets={}
    # Also complete the unretained rows, which may be assigned freely in the same way.
    for q in complete:
        a,b=read(x,q),read(y,q)
        t=4022 if q==p else fixed.get(q,next(r for r in range(3) if r not in (a,b)))
        assert b!=t and (q==p or a!=t)
        targets[q]=t
    # A concrete common CRT record for all finite targets, represented by its digest.
    R,M=11,216
    for q,t in [(q,3) for q in seeds]+list(targets.items()):
        R+=M*((t-R)*pow(M,-1,q)%q)
        M*=q
    assert R%216==11 and all(R%q==3 for q in seeds) and all(R%q==t for q,t in targets.items())
    def periods(rows):
        a,b=zip(*(rs(q) for q in (*seeds,*rows)))
        return lcm(*a),lcm(*b)
    def enc(w):
        return w.to_bytes((w.bit_length()+7)//8,"big").hex()
    ret_uv=periods(old+new)
    full_uv=periods(complete)
    lower=F(30,p*(p-1)*(p-2)*prod(fixed))
    assert lower==F(30,10122636018096802972123609950)
    print("1250 788→789 retained rows; fixed fiber dies; full-prefix witness passes every row",len(complete))
    return {"retained_before":len(old),"retained_after":len(old)+len(new),
            "all_additional_after":len(complete),"all_additional_before":len(complete)-1,
            "lifts_surviving_fixed_six":vv,"fiber_killer":4022,"outside_surviving_read":6657,
            "targets":targets,"CRT_target_hex_sha256":sha256(bytes.fromhex(enc(R))).hexdigest(),
            "retained_cylinder_periods_hex":[enc(a) for a in ret_uv],
            "full_prefix_cylinder_periods_hex":[enc(a) for a in full_uv],"probability_lower":str(lower)}


if __name__=="__main__":
    pins()
    out={"1249":pell(),"1252":positives(),"1250":haar()}
    path=ROOT/"arithmetic.json"
    if "--ledger" in sys.argv:
        path.write_text(dumps(out,indent=2)+"\n")
    elif path.exists():
        assert loads(dumps(out))==loads(path.read_text())
