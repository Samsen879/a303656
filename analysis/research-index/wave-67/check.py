from ast import literal_eval
from collections import defaultdict
from hashlib import sha1, sha256
from itertools import product
from json import dumps, loads
from pathlib import Path
import sys

ROOT=Path(__file__).resolve().parent
P=11
D0=(64,2,74,6,33)
D1=(7,0,4,9,0)
TAIL=(14,15,28,29,30,31)
A0=(1,47,9,0)


def pins():
    for row in loads((ROOT/"source-map.json").read_text())["sources"]:
        b=(ROOT/row["local_path"]).read_bytes()
        assert sha1(f"blob {len(b)}\0".encode()+b).hexdigest()==row["git_blob"]
    m=ROOT/"manifest.json"
    if m.exists():
        for row in loads(m.read_text())["files"]:
            b=(ROOT/row["path"]).read_bytes()
            assert (len(b),sha256(b).hexdigest())==(row["bytes"],row["sha256"])


def sha(rows):
    return sha256(repr(sorted(rows)).encode()).hexdigest()


def run():
    src=ROOT/"sources/1278/frozen-1257/source17.py"
    s=src.read_text().split("\ndef val(",1)[0].replace("motion_text=sys.stdin.read()","motion_text=''")
    ns={"__file__":str(src)}
    argv=sys.argv[:]
    try:
        exec(compile(s,str(src),"exec"),ns)
    finally:
        sys.argv=argv
    centers=ns["A"]
    raw=ns["raw"]
    original=ns["original"]
    reference=ns["F"]
    frozen=(src.parent.parent/"REPLAY.txt").read_text()
    local=ROOT/"receipts/1278-ordinary.stdout"
    packs=lambda text:[literal_eval(z[5:]) for z in text.splitlines() if z.startswith("PACK ")]
    entries=packs(frozen)
    assert len(entries)==21
    if local.exists() and len(packs(local.read_text()))==21:
        assert packs(local.read_text())==entries

    def rows(v,ell):
        f,x=raw(A0,v,ell)
        original_rows=tuple(original(x,P**ell))
        assert original_rows==reference(x,P**ell)
        assert f==tuple(original_rows[i] for i in TAIL)
        return x,original_rows

    def move(v,I,J,z=(0,0,0,0,0)):
        return tuple(t+P**2*a*I+P**3*b*J+P**4*c for t,a,b,c in zip(v,D0,D1,z))

    def key(v):
        return tuple(a%P**4 for a in v)

    def solve(v,I,J,inner,ell,depth=None):
        z=[0,*inner,0]
        M=P**ell
        def pos():
            return move(v,I,J,z)
        for j in range(ell-9 if depth is None else depth):
            f,_=raw(A0,pos(),ell)
            r,t=f[0],(f[1]-6*P*f[0])%M
            assert r%P**(9+j)==0 and t%P**min(ell,11+j)==0
            r=-(r//P**(9+j))
            if j<ell-11:
                t=-(t//P**(11+j))
                l,w=6*(8*r-10*t)%P,6*(5*t-6*r)%P
            else:
                l,w=(9*r)%P,0
            z[0]+=P**j*l
            z[4]+=P**j*w
        _,ff=rows(pos(),ell)
        if depth is None:
            assert not any(ff[i] for i in range(33) if i not in (28,29,30,31))
        return ff

    samples=((0,0),(17,3),(120,10))
    physical=defaultdict(list)
    digest_groups={}
    ordinary_tests=0
    center0=None
    for q,ab,v,digest in entries:
        i,j,k=q
        a,b=(8*i+7*j+6*k)%P,(5*j+k)%P
        assert ab==(a,b)
        x,y=(a-7)%P,(5*(a-7)+3*(b-4))%P
        assert x*y==0
        keys={key(move(v,I,J)) for I,J in product(range(P**2),range(P))}
        assert len(keys)==1331
        xx,orig=rows(v,16)
        assert not any(orig) and ns["N"]["r"].digest(xx)==digest
        if (x,y)==(0,0):
            assert q==(19,15,6)
            center0,zero=v,keys
            continue
        mn=min(keys)
        physical[mn].append((x,y))
        if mn in digest_groups:
            assert digest_groups[mn]==keys
        digest_groups[mn]=keys
        for I,J in samples:
            gs=[g for g in range(P) if (4*g*g+(8*x+6*y)*g)%P==0]
            assert len(gs)==2
            for g in gs:
                a=g-7*I-5*J
                f0,f1=(solve(v,I,J,(a+P*k,0,0),17) for k in (0,1))
                assert not f0[28]%P**15 and not f1[28]%P**15
                v0,v1=f0[28]//P**15%P,f1[28]//P**15%P
                slope=(v1-v0)%P
                assert slope
                c=-v0*pow(slope,-1,P)%P
                f=solve(v,I,J,(a+P*c,0,0),17)
                assert not any(r%P**16 for r in f)
                Q=(f[29]-7*P*f[28])%P**17
                assert Q==((6*g*g+(9*x+3*y)*g+2*x*x+10*y*y)%P)*P**16 and Q
                ordinary_tests+=1
    assert center0 is not None and len(digest_groups)==10
    for pair in physical.values():
        (x,z),(w,y)=sorted(pair,reverse=True)
        assert x and w==z==0 and y==6*x%P
    ordinary=set()
    for keys in digest_groups.values():
        assert ordinary.isdisjoint(keys)
        ordinary|=keys
    assert len(ordinary)==13310 and sha(ordinary)=="53aa39f104be7e8003cd089f2717aa8fbdaf4b3a98cf444da3bc00716600896b"
    assert ordinary.isdisjoint(zero) and ordinary.isdisjoint(map(key,centers))
    assert [i for i,v in enumerate(centers) if key(v) in zero]==[1]

    first=set()
    for q,ab,v,digest in packs((src.parent/"REPLAY.txt").read_text()):
        first.update(key(move(v,I,J)) for I,J in product(range(P**2),range(P)))
    assert len(first)==14641 and first.isdisjoint(ordinary|zero)

    def inner(I,J,Y,a,b,k):
        h=6*(Y-a-8*b-8*J)+P*k
        return (a,-a-2*b-7*I-5*J+P*h,b)

    def p18(I,J,Y,a,b,k,level=18,depth=None):
        return solve(center0,I,J,inner(I,J,Y,a,b,k),level,depth)

    by_W={}
    for W in range(P):
        Yroots=[]
        for Y in range(P):
            f=p18(W+4,0,Y,0,0,0,17)
            g=(Y*Y+2*W*(W+2))%P
            assert f[28:32]==(g*P**16,0,0,0)
            if not g:
                Yroots.append(Y)
        by_W[W]=tuple(Yroots)
    ledger=[(key(move(center0,I,J)),(I+9*J-4)%P,by_W[(I+9*J-4)%P])
            for I,J in product(range(P**2),range(P))]
    assert {t[0] for t in ledger}==zero
    assert sha(ledger)=="238807cb22c44ad4c2eddb68911aea76cad69b05c2da32b8d041bd79311d424b"
    assert sum(bool(r) for _,_,r in ledger)==726
    assert sum(len(r) for _,_,r in ledger)==1210
    control=[]
    for W,ys in by_W.items():
        for Y in ys:
            for J,d,b in ((0,0,0),(3,7,2),(10,9,4)):
                I=W+4-9*J+P*d
                a,k=0,0
                f0=p18(I,J,Y,a,b,k)
                f1=p18(I,J,Y,int(Y==0),b,int(Y!=0))
                vals=[]
                for f in (f0,f1):
                    assert not any(r%P**17 for r in f)
                    assert not any(f[29:32])
                    vals.append(f[28]//P**17)
                den=(vals[1]-vals[0])%P
                assert den
                solve_digit=(-vals[0]*pow(den,-1,P))%P
                if Y:
                    k=solve_digit
                else:
                    a=solve_digit
                f=p18(I,J,Y,a,b,k,19)
                q=(5+3*W*(W+2)+5*(W+1)*Y)%P
                assert q and not any(r%P**18 for r in f) and f[29:32]==(q*P**18,0,0)
                depth=3 if Y else 2
                fshort=p18(I,J,Y,a,b,k,19,depth)
                assert fshort[29]==f[29]
                fbad=p18(I,J,Y,a,b,k,19,depth-1)
                control.append({"W":W,"Y":Y,"I":I,"J":J,"normal_precision":depth,
                                "less_precision_failed_sample":fbad[29]!=f[29],"veto":q})

    assert not {s*s%P for s in range(P)} & {7,8}
    # Certify the two unused ambient tails vanish modulo p^16 on all cosets.
    # This completes the p16 cardinality comparison to the inherited chart ledger.
    coeff_env={"__file__":str(src)}
    coeff_code=src.read_text().split("entries=[literal_eval",1)[0].replace("motion_text=sys.stdin.read()","motion_text=''")
    saved=sys.argv[:]
    try:
        exec(compile(coeff_code,str(src),"exec"),coeff_env)
    finally:
        sys.argv=saved
    E=[tuple(int(i==j) for i in range(7)) for j in range(7)]
    for _,_,v,_ in entries:
        origin=coeff_env["X"]
        subs=[{(0,)*7:(t-o)//P,E[0]:P*a,E[1]:P**2*b,E[j+2]:P**3}
              for j,(t,o,a,b) in enumerate(zip(v,origin,D0,D1))]
        for j in (4,5):
            polynomial={e:c[j] for e,c in coeff_env["C"].items() if c[j]%P**16}
            assert not coeff_env["comp"](polynomial,subs,P**16)
    count=next(x.split()[2] for x in frozen.splitlines() if x.startswith("COVER16 "))
    assert int(count)==31*P**39
    ordinary16=13310*2*P**36
    zero16=1331*P**37
    assert ordinary16+zero16==31*P**39
    print("Coverage 13,310 + 1,331 disjoint physical keys; p16 count 31*11^39")
    print("Original equations",ordinary_tests,"ordinary lifts, 121 zero p17 values,",
          len(control),"zero p18/p19 lifts; all matched")
    return {"first_chart_keys_intersecting":0,"ordinary_keys":len(ordinary),"zero_keys":len(zero),"ordinary_sample_count":ordinary_tests,"p16_unused_ambient_tail_checks":42,
            "zero_samples":control,"zero_Y_roots":by_W,"first_empty_17_keys":13310+605,
            "first_empty_19_keys":726,
            "original_coordinate_root_counts":{"16":str(31*P**39),"17":str(10*P**41),
                                               "18":str(10*P**43),"19":"0"}}


if __name__=="__main__":
    pins()
    d=run()
    path=ROOT/"arithmetic.json"
    if "--ledger" in sys.argv:
        path.write_text(dumps(d,indent=2)+"\n")
    elif path.exists():
        assert loads(dumps(d))==loads(path.read_text())
