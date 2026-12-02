"""Independent exact Wave 343 controls, including a second fold of saved j12 data."""
from argparse import ArgumentParser
from collections import Counter,defaultdict
from fractions import Fraction as Q
from hashlib import sha256
from itertools import product
from math import floor,gcd,isqrt,prod
from pathlib import Path
import json
import lzma

ROOT=Path(__file__).resolve().parent
J12=ROOT/"sources/2757"


def read(p):
    return json.loads(Path(p).read_bytes())


def digest(b):
    return sha256(b).hexdigest()


def record(row):
    return (json.dumps(row,sort_keys=True,separators=(",",":"))+"\n").encode()


def fixtures():
    f=read(ROOT/"sources/wave-339/fixtures-qp3.json")
    return {k:int(f[k],0) for k in ("N","q","R1","EL","EU","g","H","sigma","A","lo","hi")}


def native_binding():
    f=fixtures()
    plan=read(J12/"inputs/j12_plan_receipt.json")
    compact=read(J12/"expected_j12.json")
    assert plan["phase"]==12 and len(plan["whole_rows"])==74
    p3,p2=55432752090077377,18989666581892763852612577
    F=f["q"]*p3
    assert F==plan["F"]
    assert F*296728550909**3>f["EU"] and F*1588372<f["EL"]
    keys={tuple(row["key"]):row for row in plan["whole_rows"]}
    chosen={s for s,p in keys}
    assert len(chosen)==37 and all(1<=s<=1588372 for s in chosen)
    assert set(keys)==set(product(chosen,(1,17)))
    targets=compact["windows"]
    detailed_bytes=lzma.decompress((ROOT/"receipts/2757-root-full-receipt.json.xz").read_bytes())
    assert digest(detailed_bytes)==compact["detailed_receipt_sha256"]
    detailed=json.loads(detailed_bytes)
    assert detailed_bytes==record(detailed)
    assert all(v==compact[k] for k,v in detailed.items() if k!="windows")
    target_rows={tuple(item["key"]):item for item in detailed["windows"]}
    assert len(target_rows)==len(detailed["windows"])==len(targets)
    for small in targets:
        big=target_rows[tuple(small["key"])]
        assert digest(record(big))==small["record_sha256"]
        assert all(big[k]==v for k,v in small.items() if k!="record_sha256")
        u=prod(int(r[2],16) for r in big["atoms"])%f["R1"]
        assert int(big["product"],16)==u and gcd(u,f["R1"])==1 and not big["actual"]
    assert [r["key"] for r in targets]==[x["key"] for x in sorted(keys.values(),
        key=lambda r:(r["metadata_totals"][0],r["key"]))]
    for row in targets:
        k=tuple(row["key"])
        s,phase=k
        p=keys[k]
        a,d,n=p["native"]
        low,high=p["physical"]
        E=F*s
        assert d==32*3**25 and E*a%96==phase
        assert (low,high)==(-(-f["EL"]//E),f["EU"]//E)
        assert E*(a-d)<f["EL"]<=E*a<=E*(a+d*(n-1))<=f["EU"]<E*(a+d*n)
        assert row["visited"]==p["metadata_totals"][0] and row["wheel_visits"]==p["metadata_totals"][2]
        assert row["terminal"]<=row["wheel_visits"]<=row["visited"] and row["gcd"]=="1" and row["closed"]
    assert sum(not r["visited"] for r in targets)==5
    assert sum(r["clips"] for r in targets)==555
    assert sum(r["terminal"] for r in targets)==87012084
    assert sum(r["visited"] for r in targets)==1949283157326
    assert sum(r["wheel_visits"] for r in targets)==4901575099
    assert [next(r["terminal"] for r in targets if r["key"]==[1,ph]) for ph in (1,17)]==[34545054,34541812]
    e,_,p=compact["true_original_control"]
    assert p==p3 and f["N"]%e==e%f["q"]==0
    k=f["N"]//e
    assert f["EL"]<=e<=f["EU"] and f["lo"]<=k<=f["hi"]
    assert gcd(e//f["q"],f["R1"]*p2*p3)==p3
    T=f["g"]*k-13*f["H"]*e
    rad=f["sigma"]-T*T
    assert T>0 and rad>0 and all(isqrt(x)**2!=x for x in (rad,rad+52*f["A"]))
    print("2757: all 74 signed compact rows, both height endpoints, terminal totals and actual nonunit control")


def native_fold(path):
    f=fixtures()
    compact=read(J12/"expected_j12.json")
    expected={tuple(r["key"]):r for r in compact["windows"]}
    receipt=read(path/"full_receipt.json")
    for n,k in (("full_receipt.json","detailed_receipt_sha256"),
                ("dual_blocks.jsonl","block_ledger_sha256"),
                ("complete_windows.jsonl","window_ledger_sha256")):
        assert digest((path/n).read_bytes())==compact[k]
    out={}
    with (path/"complete_windows.jsonl").open("rb") as w:
        head=next(w)
        for line in w:
            row=json.loads(line)
            assert line==record(row)
            k=tuple(row["key"])
            assert k not in out and digest(line)==expected[k]["record_sha256"]
            out[k]=row
    assert list(out.values())==receipt["windows"]
    state=defaultdict(lambda:{"next":0,"count":Counter(),"atoms":{},"products":[],
                              "visits":0,"wheel":0,"terminal":0,"clips":0})
    words=blocks=0
    with (path/"dual_blocks.jsonl").open("rb") as rows:
        assert next(rows)==head
        R=int(json.loads(head)["R1"],16)
        assert R==f["R1"]
        for line in rows:
            block=json.loads(line)
            if block["kind"]=="window":
                assert block==out[tuple(block["key"])]
                continue
            assert block["kind"]=="block"
            k=tuple(block["key"])
            assert k in out
            result,acc=out[k],state[k]
            a,d,n=result["native"]
            lo,hi=block["index"]
            assert lo==acc["next"] and lo<=hi<n
            assert block["u"]==[a+d*lo,a+d*hi]
            assert block["e"]==[f["q"]*55432752090077377*k[0]*u for u in block["u"]]
            acc["next"]=hi+1
            assert block["block"]==acc["clips"]+1
            acc["clips"]+=1
            assert digest(record(block["atoms"]))==block["wheel_atoms_sha256"]
            assert sum(x[1] for x in block["atoms"])==block["terminal"]
            tags=[x[0] for x in block["atoms"]]
            assert tags==sorted(set(tags)) and all(1<=tag<64 for tag in tags)
            v=prod(int(x[2],16) for x in block["atoms"])%R
            assert int(block["product"],16)==v and gcd(v,R)==int(block["gcd"],16)==1
            assert not block["actual"]
            for tag,num,res in block["atoms"]:
                acc["count"][tag]+=num
                acc["atoms"][tag]=acc["atoms"].get(tag,1)*int(res,16)%R
            acc["products"].append(v)
            acc["visits"]+=block["visited"]
            acc["wheel"]+=block["wheel_visits"]
            acc["terminal"]+=block["terminal"]
            words+=block["packed_words"]
            blocks+=1
    assert set(state)==set(expected)
    for k,acc in state.items():
        r=out[k]
        assert acc["next"]==r["native"][2]
        assert [[t,acc["count"][t],format(acc["atoms"][t],"x")] for t in sorted(acc["atoms"])]==r["atoms"]
        assert prod(acc["products"])%R==int(r["product"],16) and gcd(int(r["product"],16),R)==1
        assert [acc[p] for p in ("visits","wheel","terminal","clips")]==[r[p] for p in ("visited","wheel_visits","terminal","clips")]
    assert (blocks,words)==(555,7615299744)
    print("2757 saved ledger: 74 window folds, 555 block products, 87012084 terminals, all stock gcds 1")


def norms_simple(n,signed=False):
    if n<0:
        return 0
    k=isqrt(n)
    if signed:
        return sum(a*a+b*b==n for a,b in product(range(-k,k+1),repeat=2))
    return sum(a*a+b*b==n for b in range(k+1) for a in range(b+1))


def twist_control():
    for h in (1,2,3):
        classes=Counter()
        for a,b,c,d in product(range(3),repeat=4):
            if (a*d-b*c-h)%3:
                continue
            n=(a*a+b*b+c*c+d*d)*2+h
            classes[n%3]+=1
        # Taking s=0, t=2H makes the third residue H mod 3.
        if h%3:
            assert classes=={j:16 if j==h%3 else 4 for j in range(3)}
        else:
            assert classes=={0:1,1:16,2:16}
    tested=set()
    bad_coarse=False
    for p,H in ((3,1),(3,5),(3,7),(5,1),(5,3)):
        local=[(a,b,c,d) for a,b,c,d in product(range(p),repeat=4) if (a*d-b*c-H)%p==0]
        for a in range(H+1,25):
            exact=set()
            lifted=set()
            for b,c in product(range(1-a,a),repeat=2):
                d,rem=divmod(H+b*c,a)
                if not rem and (a%2,b%2,c%2,d%2) in ((1,0,0,1),(0,1,1,0)):
                    exact.add((b,c,d))
            for g in range(1,a+1,2):
                if a%g or H%g:
                    continue
                A,h=a//g,H//g
                even=A%2==0
                q=2*A if even else A
                if not even and q==1:
                    continue
                limr,limw=(q-1)//2,(g*q-1)//2
                bstep,cstep=(g,1) if even else (2*g,2)
                for a0,b0,c0,d0 in local:
                    if a0!=a%p:
                        continue
                    r0=b0*pow(bstep,-1,p)%p
                    w0=c0*pow(cstep,-1,p)%p
                    if A%p:
                        Q0=q
                        v=-h if even else -h*pow(4,-1,q)
                    else:
                        Q0=p*q
                        delta=d0 if d0%2==0 else d0+p
                        v=A*delta-h if even else (A*d0-h)*pow(4,-1,Q0)
                    for r in range(-limr,limr+1):
                        if r%p!=r0 or gcd(r,Q0)!=1:
                            continue
                        wmin=-limw
                        target=v*pow(r,-1,Q0)%Q0
                        for w in range(wmin+(target-wmin)%Q0,limw+1,Q0):
                            if w%p!=w0:
                                continue
                            b,c=bstep*r,cstep*w
                            d,rem=divmod(H+b*c,a)
                            assert not rem and d%p==d0
                            assert gcd(a,b)==g
                            lifted.add((b,c,d))
                            tested.add((p,A%p==0,even))
                    if not A%p and any(b%p==b0 and c%p==c0 and d%p!=d0 for b,c,d in exact):
                        bad_coarse=True
            assert exact==lifted
    assert tested==set(product((3,5),(False,True),(False,True))) and bad_coarse
    X=Q(123,4)
    y=[sum(2*norms_simple(n-26)*norms_simple(n-28) for n in range(floor(X)+1,floor(2*X)+1) if n%3==j) for j in range(3)]
    assert y==[4,2,2]
    assert Q(15,16)+Q(1,8)*Q(1,4)==Q(31,32)
    assert Q(1,3*(3**2-1))==Q(1,24)
    print("2763: nonsingular/singular local counts, four lifted pivot branches, and actual two-label dyadic control")


def lean_controls():
    for b in range(90):
        for a in range(b+1):
            k=a*a+b*b
            x,y=b-a,b+a
            assert x*x+y*y==2*k and ((y-x)//2,(y+x)//2)==(a,b)
            if not k%2:
                assert not (b-a)%2 and not (b+a)%2
                u,v=(b-a)//2,(b+a)//2
                assert (v-u,v+u)==(a,b) and u*u+v*v==k//2
    for d,P,m in product(range(1,12),range(50),range(60)):
        X=Q(P,d)
        assert (X<2*m<=2*X)==(P//(2*d)<m<=P//d)
        assert (2*m<=X)==(m<=P//(2*d))
    X=Q(107,4)
    labels=[(c,d,3**c+5**d) for c,d in product(range(10),repeat=2) if 3**c+5**d<=floor(2*X)]
    assert len(labels)==12 and [(c,d) for c,d,s in labels if s==28]==[(1,2),(3,0)]
    ns=[n for n in range(floor(X)+1,floor(2*X)+1) if n%2==0]
    assert ns==list(range(28,53,2))
    physical=[sum(norms_simple(n-s) for c,d,s in labels) for n in ns]
    half=[sum(norms_simple(n//2-s//2) for c,d,s in labels) for n in ns]
    assert physical==half==[6,6,5,6,8,6,5,7,7,6,5,4,6]
    assert sum(k*k for k in half)==469
    print("2762: independent exact inverse, rational endpoints, both labels of 28 and even moment 469")


if __name__=="__main__":
    p=ArgumentParser()
    p.add_argument("--j12-fold",type=Path)
    a=p.parse_args()
    if a.j12_fold:
        native_fold(a.j12_fold)
    else:
        native_binding()
        twist_control()
        lean_controls()
