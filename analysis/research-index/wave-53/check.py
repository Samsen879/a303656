import ast
import base64
from collections import Counter
from fractions import Fraction as F
from hashlib import sha1, sha256
from itertools import product
from json import loads, dumps
from math import gcd,prod
from pathlib import Path
import re
import zlib

ROOT=Path(__file__).resolve().parent
p=11
FIX={
    9:"76fd2dafd0c8ec84639ffe9a733b6a67e0ebbe4f6404501cd2775dfc7e1b4fce",
    10:"e6d1edc7b604beb3cd637ee436795f3318f656084a4aa0979ad2e64138c32b34",
}
OLD={
    7:"221292ce869701a55d2b5cfeff155d2345529e609f9af24997097ef3edd41d9b",
    9:"f34a0a9d10a47a313826726e54b2b206d5cea754dd94c8de841b4cf2ede481f6",
    10:"7f23384ff5b7f9bf893fa71cc07d9696df91e70c2842f8741f739b0b9fe18596",
}
KNOWN7="2f9780f7c818d35ec2dcd3328c319f8b78c7cf88e5cd41e27c85396cb79b1b2f"


def read(name):
    return (ROOT/name).read_text()


def digest(x):
    return sha256((dumps(x,separators=(",",":"))+"\n").encode()).hexdigest()


def pins():
    src=loads(read("source-map.json"))["sources"]
    for x in src:
        raw=(ROOT/x["local_path"]).read_bytes()
        assert sha1(f"blob {len(raw)}\0".encode()+raw).hexdigest()==x["git_blob"],x
    man=ROOT/"manifest.json"
    if man.exists():
        for x in loads(man.read_text())["files"]:
            data=(ROOT/x["path"]).read_bytes()
            assert len(data)==x["bytes"] and sha256(data).hexdigest()==x["sha256"],x
    print("frozen Git blobs",len(src))


def physical_keys():
    old=read("inputs/remaining20_5.out")
    assert sha256(old.encode()).hexdigest()=="761c234b9746aca870cb961e91d015ab375a5ecc36ea4a2609744500e79574ea"
    totals={}
    for s in old.splitlines():
        if s.startswith("TOTAL "):
            key,center,n,live,_,_,_ = re.fullmatch(r"TOTAL (\([^)]*\)) (\([^)]*\)) (\d+) (\d+) (\d+) (\d+) (\w+)",s).groups()
            assert (int(n),int(live))==(1221,211)
            totals[ast.literal_eval(key)]=ast.literal_eval(center)
    keys=loads(read("inputs/k5-physical-keys.json"))
    assert len(keys)==11
    residues=set()
    for i,row in enumerate(keys):
        center=tuple(row["center"])
        key=tuple(int(x)%p for x in center)
        assert row["index"]==i and tuple(row["key"])==key
        assert key==tuple(x%p for x in (i,7-i,35-4*i,13-3*i,5)) and key not in residues
        assert row["p13_live"]==211
        if i!=8:
            assert totals[key]==center
        residues.add(key)
    assert len(totals)==10 and len(residues)==11
    print("11 disjoint physical keys; 2321 original old charts; 633 final-key charts")


def publication():
    text=read("sources/1189/README.md")
    scans=re.findall(r"^(7|9|10)\s+([a-f0-9]{64})$",text,re.M)
    assert len(scans)==9 and [int(n) for n,_ in scans]==[7,9,10]*3
    assert len({h for _,h in scans})==9
    assert "independently replayed all 633 charts" in text
    assert "Independent full replay receipts" in read("sources/1175/README.md")
    pri={0:1148,1:1148,2:1163,3:1163,4:1175,5:1134,6:1175,7:1189,8:1118,9:1189,10:1189}
    r=21*p**38
    assert sum((p**13*p**23)*231 for _ in range(11))==r
    assert 11*r==231*p**38
    assert 11*int("78549121234024379167245989812631018990301")==11*r
    for n in pri.values():
        t=read(f"sources/{n}/README.md")
        assert str(r) in t or "11^{38}" in t or "11^38" in t
    print("publisher digests (9) pinned; count",11*r)


def ancestors():
    for i,expected in OLD.items():
        text=read(f"receipts/old{i}.stdout").splitlines()
        [x]=[line.split()[1] for line in text if line.startswith("LEDGER64 ")]
        old=loads(zlib.decompress(base64.b64decode(x)))
        assert len(old)==211 and digest(old)==expected
        fixes=[ast.literal_eval(line[8:]) for line in text if line.startswith("HASHFIX ")]
        typos=[x for x in old if isinstance(x[2],int)]
        assert len(typos)==len(fixes)==int(i in FIX)
        if typos:
            a,u,h,fp=fixes[0]
            assert h==1 and fp==FIX[i] and digest((a,u,h))==digest(typos[0][:3])
            assert all(fp!=v[2] for v in old if v is not typos[0])
        corrected={(digest((a,u,FIX[i] if isinstance(h,int) else h))) for a,u,h,*_ in old}
        assert len(corrected)==211
        result=loads(read(f"receipts/old{i}.json"))
        assert result["exit_code"]==0
        assert result["stdout"]["sha256"]==sha256((ROOT/f"receipts/old{i}.stdout").read_bytes()).hexdigest()
    print("all 633 old rows independently regenerated; both old integer fingerprint fields repaired")


def rank(rows):
    K=[]
    piv=[]
    for row in rows:
        row=[v%p for v in row]
        for k,v in zip(piv,K):
            c=row[k]
            row=[(a-c*b)%p for a,b in zip(row,v)]
        j=next((k for k,x in enumerate(row) if x),None)
        if j is not None:
            inv=pow(row[j],-1,p)
            K.append([(x*inv)%p for x in row])
            piv.append(j)
    return len(K)


def p16():
    text=read("receipts/1187-full.stdout").splitlines()
    digits=[]
    abset=set()
    for line in text:
        match=re.fullmatch(r"GATE16 (\([^)]*\)) (\([^)]*\)) (\([^)]*\)) (\d+) (\([^)]*\))",line)
        if match:
            q,ab,fac,c,L=(ast.literal_eval(x) for x in match.groups())
            a,b=ab
            x,y=(a-5)%p,(5*(a-5)+3*(b-7))%p
            assert (x,y)==fac and x*y==0 and ab not in abset
            abset.add(ab)
            A=(10,7,3,1,6,6,1,4)
            C=(8,4,3,9,8,8,5,8)
            assert L==tuple((y*x0+x*x1)%p for x0,x1 in zip(A,C))+(0,)*10
            if not any(L):
                assert ab==(5,7) and q==(33,26,9)+(0,)*8 and c==0
            digits.append((ab,c,L))
    assert len(digits)==len(abset)==21 and len([row for row in digits if not any(row[2])])==1
    [line]=[x for x in text if x.startswith("QUINTIC ")]
    bits=ast.literal_eval(line[line.index("({"):])
    carry=tuple(v.get(0,0) for v in bits)
    assert carry==(1,9,1,0,3,8)
    assert (next(c for ab,c,L in digits if ab==(5,7))-carry[2])%p==10
    cap=sum(p**(39 if any(L) else 40) for _,_,L in digits)
    assert cap==31*p**39
    assert f"COVER16 21 {cap} ed55b7681ea9d77b7bb52c6ef759e9590089718852b42a144599caefaa13a37a 868caf08e82ae93bcb4f362ec542ba2fcccc41bfc8cb2bc2e40725a16fed6b10" in text

    env={}
    exec(read("inputs/raw_k51.py").split("from hashlib import sha256",1)[0],env)
    original=env["original"]
    fixtures=[]
    M=p**16
    for line in text:
        if not line.startswith("RAW16 "):
            continue
        x=ast.literal_eval(line[line.rindex("("):])
        vals=original(x,M)
        assert len(vals)==33 and all(v%p**15==0 for v in vals)
        bad=tuple((j,v//p**15) for j,v in enumerate(vals) if v)
        J=list(zip(*[[(a-b)%M//p**15 for a,b in zip(original(x[:j]+(x[j]+p**15,)+x[j+1:],M),vals)] for j in range(32)]))
        assert not any(J[28])
        assert (rank(J),rank([tuple(row)+(v//p**15,) for row,v in zip(J,vals)]))==(27,28 if bad else 27)
        fixtures.append(bad)
    assert len(fixtures)==3 and sorted(fixtures)==[(),(),((14,6),(15,8),(28,4))]
    print("1187 21 exact gates, 3 raw/rank controls; intersection row28 0 -> 10 without quintic")


def selected_p15():
    W=((8,7,6,6,6,1,0,0,0,0,0),(0,5,1,0,0,0,1,0,0,0,0))
    for i in (7,9,10):
        base=f"receipts/1189-selected-{i}"
        r=loads(read(base+".json"))
        assert r["exit_code"]==0
        stdout=read(base+".stdout")
        assert r["stdout"]["sha256"]==sha256(stdout.encode()).hexdigest()
        lines=stdout.splitlines()
        [out]=[x for x in lines if x.startswith("RESULT ")]
        before,rest=out.split("{",1)
        assert before==f"RESULT {i} 1 {int(i==7)} "
        counter,after=rest.split("}",1)
        assert ast.literal_eval("{"+counter+"}")=={7:{0:121},9:{10:11},10:{6:11}}[i]
        tokens=after.split()
        assert int(tokens[0])==(21*p**37 if i==7 else 0)
        assert len(tokens)==4 and all(re.fullmatch("[a-f0-9]{64}",x) for x in tokens[1:])
        if i==7:
            [fit]=[ast.literal_eval(x[4:]) for x in lines if x.startswith("FIT ")]
            assert fit[0]==KNOWN7 and fit[1][1]==(9,)+(0,)*8 and fit[2]==W and fit[4]==(5,7)
            f=fit[3]
            assert sum((f[0]+f[1]*a+f[2]*b+f[3]*a*a+f[4]*a*b+f[5]*b*b)%p==0
                       for a,b in product(range(p),repeat=2))==21
        else:
            assert f"NATIVE {FIX[i]} " in stdout
    shapes=((22,11,1),(33,11,0),(33,0,1),(44,0,0),(33,11,0))
    assert tuple(sum(a[j] for a in shapes) for j in range(3))==(165,33,2)
    assert all(n8*11+n9*11+n4*121==484 for n8,n9,n4 in shapes)
    for f in (((1,0),(5,3)),((1,1),(5,8)),((1,1),(5,2))):
        table={(sum(u*v for u,v in zip(f[0],w))%p,sum(u*v for u,v in zip(f[1],w))%p)
               for w in product(range(p),repeat=2)}
        assert len(table)==121 and sum(a*b==0 for a,b in table)==21
    print("1189 three p15 samples: positive K5(7) and repaired ordinary K5(9), K5(10)")


def buckets():
    P=(7,19,31,11,71)
    Q=(43,127,211,631,883)
    N=prod(P)
    seed=566731091
    assert seed%216==11
    c,d=0,5
    live=[(u,v) for u,v in product(range(315),range(5))
          if gcd(pow(3,c+2*u,N)+pow(5,d+18*v,N)-seed,N)==1]
    assert len(live)==1341
    def label(u,v,l):
        return (pow(3,c+2*u,l)+pow(5,d+18*v,l))%l
    H=Counter((label(u,v+5*j,43),label(u,v+5*j,127)) for u,v in live for j in range(7))
    n=7*len(live)
    a=[sum(H[x,y] for y in range(127)) for x in range(43)]
    b=[sum(H[x,y] for x in range(43)) for y in range(127)]
    order=sorted(range(127),key=lambda y:(b[y],y))
    ell=F(5407686363684509,5796623360354400)
    V=F(6596538701637223364875576721456129,77162428309189300957372500000000000000)
    bound=1+V/(1-ell)
    cut=0
    for x in range(43):
        old=F(43*(n-a[x]),42*n)
        mean=0
        for group in (order[:64],order[64:]):
            count=sum(n-a[x]-b[y]+H[x,y] for y in group)
            mu=F(43*127*count,42*126*n*len(group))
            assert mu>=ell
            mean+=len(group)*mu
            if mu>bound:
                g=(mu-ell)*(mu-bound)**2/(ell*bound*bound*mu)
                cut+=len(group)*(g*10**15//1)
        assert mean==127*old
    refund=F(cut,43*127*10**15)
    K5=F(15007470831624601,14371504259765625)/prod(1+F(l-j,l*l*(j-1)) for l,j in zip(Q,range(7,2,-1)))
    m=F(len(live),1575)/prod(F(l-1,l) for l in P)
    J=K5*(1+V/(ell*bound)-refund)/m
    U=F(7,4)*m
    k=F(271772074279126736580-759407019371064967,10**24)
    E=F(291803558458345998,10**24)
    low=(U-m)/(U*J-1)
    cap=E+(1-E)*k*(1/(U+k)+(U-m)/((U+k)*(low+k)))
    score=-(-cap*10**20//1)
    assert score==23274086129712288
    print("1185 independent literal two buckets, seed score",score)



def extra_zero_charts():
    models={9:((5,2,8),((8,4,2),(4,1,10))),
            10:((5,7,2),((4,4,2),(2,1,10)))}
    for i,(coeffs,offset) in models.items():
        base=f"receipts/1189-zero-{i}"
        status=loads(read(base+".json"))
        out=read(base+".stdout")
        assert status["exit_code"]==0
        assert status["stdout"]["sha256"]==sha256(out.encode()).hexdigest()
        [fit]=[ast.literal_eval(x[4:]) for x in out.splitlines() if x.startswith("FIT ")]
        _,(_,origin),W,abcd,o,_=fit
        assert abcd[3:]==coeffs and not any(origin[2:])
        assert o==tuple((x+y*origin[0]+z*origin[1])%p for x,y,z in offset)
        zero=sum((abcd[0]+abcd[1]*a+abcd[2]*b+abcd[3]*a*a+abcd[4]*a*b+abcd[5]*b*b)%p==0
                 for a,b in product(range(p),repeat=2))
        assert zero==21
        assert f"RESULT {i} 1 1 {{0: 121}} {21*p**37} " in out
        print("1189 independently replayed zero chart",i,fit[0],o)


def pooled_readback():
    old=read("inputs/1180-frozen-stdout.txt").splitlines()
    new=read("receipts/1185-full.stdout").splitlines()
    def lines(rows):
        return [x for x in rows if x.split() and x.split()[0].isdigit()]
    assert lines(new)[:-1]==lines(old)
    assert lines(new)[-1]=="9 224883775765992 227576280560369 [23, 131]"
    for x in ("native pooled 1e20 23274086129712288",
              "score tables sha256 53e7b48081218b6e9afd8dce5751cbe88f0dec2b2b292ceddc29c900213d71dc",
              "bucket tables sha256 68014fc60d9299642cb51427d05ebd9b9345c7bb8f11debe2bfa471c15d12e95",
              "unique and evaluated profiles 809028 330480"):
        assert x in new
    a=next(x for x in old if x.startswith("native slice 11 values"))
    b=next(x for x in new if x.startswith("native slice 11 values"))
    assert b==a+" 227576224183870"
    assert loads(read("receipts/1185-full.json"))["exit_code"]==0
    print("1185 full 216-slice replay: nine regression rows, both SHA-256, and exact new caps matched")


if __name__=="__main__":
    import sys
    pins()
    physical_keys()
    publication()
    p16()
    if "--skip-ancestors" not in sys.argv:
        ancestors()
    if "--skip-p15" not in sys.argv:
        selected_p15()
    buckets()
    pooled_readback()
    if "--skip-extra" not in sys.argv:
        extra_zero_charts()
