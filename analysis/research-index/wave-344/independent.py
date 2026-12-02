"""Independent Wave 344 arithmetic and coverage controls."""
from collections import Counter,defaultdict
from fractions import Fraction as F
from hashlib import sha256
from itertools import product
from math import floor,gcd,isqrt,prod
from pathlib import Path
from subprocess import check_output,run
from tempfile import TemporaryDirectory
import json
import sys

ROOT=Path(__file__).resolve().parent


def read(p):
    return (ROOT/p).read_bytes()


def decode(p):
    return json.loads(read(p))


def canonical(x):
    return (json.dumps(x,sort_keys=True,separators=(",",":"))+"\n").encode()


def sha(b):
    return sha256(b).hexdigest()


def count_norms(n,signed):
    if n<0:
        return []
    b=isqrt(n)
    if signed:
        return [(x,y) for x,y in product(range(-b,b+1),repeat=2) if x*x+y*y==n]
    return [(x,y) for y in range(b+1) for x in range(y+1) if x*x+y*y==n]


def twist():
    # Orthogonal coordinates split the determinant into the difference
    # of two squared radii. Check the numerator identities without roots.
    for a,b,c,d in product(range(-4,5),repeat=4):
        up=(a+d)**2+(b-c)**2
        down=(a-d)**2+(b+c)**2
        assert up+down==2*(a*a+b*b+c*c+d*d)
        assert up-down==4*(a*d-b*c)
    for H,T2,eta in ((1,2,F(1,2)),(65,182,F(1,10)),(41,180,F(1,8)),(13,26,F(1,4))):
        # This is the normalized slab volume: the slice in determinant d
        # has length (T2-2d)_+. Detect the half-slab loss at tangency.
        lo,hi=F(H)-eta,min(F(H)+eta,F(T2,2))
        assert lo<hi
        density=(T2*(hi-lo)-(hi**2-lo**2))/(2*eta)
        assert density==(T2-2*H if T2>2*H else eta/2)
    for H in (1,2,3):
        shares=Counter()
        for a,b,c,d in product(range(3),repeat=4):
            if (a*d-b*c-H)%3==0:
                shares[(2*(a*a+b*b+c*c+d*d)+H)%3]+=1
        assert shares==({0:1,1:16,2:16} if H%3==0 else {j:16 if j==H%3 else 4 for j in range(3)})
    for s,t,X,target,ties in ((4,134,160,[1,0,3],16),(2,28,180,[9,5,3],32)):
        H=(t-s)//2
        signed=Counter()
        tied=Counter()
        pivots=Counter()
        canonical_counts=Counter()
        for n in range(t,X+1):
            canonical_counts[n%3]+=len(count_norms(n-s,False))*len(count_norms(n-t,False))
            pairs=product(count_norms(n-s,True),count_norms(n-t,True))
            for (x,y),(z,w) in pairs:
                u,v=x-z,y-w
                f,g=x+z,y+w
                assert u%2==v%2==f%2==g%2==1
                a,b,c,d=(u+v)//2,(u-v)//2,(g-f)//2,(g+f)//2
                assert a*d-b*c==H and a*a+b*b+c*c+d*d==2*(n-s-H)
                size=max(map(abs,(a,b,c,d)))
                tied[n%3]+=sum(abs(j)==size for j in (a,b,c,d))>1
                pivots[n%3]+=a>max(map(abs,(b,c,d)))
                signed[n%3]+=1
        assert list(canonical_counts[j] for j in range(3))==target
        assert sum(tied.values())==ties
        assert all(signed[j]==tied[j]+8*pivots[j] for j in range(3))
        if H==65:
            assert isqrt(2*(X-s-H))<H and sum(signed.values())>0
    assert 7>isqrt(41) and 7*11-6*6==41 and 11>7
    X=F(123,4)
    assert [sum(2*len(count_norms(n-26,False))*len(count_norms(n-28,False))
                for n in range(floor(X)+1,floor(2*X)+1) if n%3==j) for j in range(3)]==[4,2,2]
    for delta in (F(1,1000),F(1,50),F(1,16)):
        assert 0<delta<F(1,15) and (F(16,15)-delta)*(F(15,16)+delta/4)<1
    print("2765: orthogonal determinant slice, tie counts, wide native pivots, and real endpoints",flush=True)


def period(b,k):
    pos={}
    x=1%k
    while x not in pos:
        pos[x]=len(pos)
        x=x*b%k
    return len(pos)-pos[x]


def prime(k):
    return k>1 and all(k%d for d in range(2,isqrt(k)+1))


def divisor_allowed(k):
    for p,e in ((2,6),(3,3),(5,1),(17,1)):
        for _ in range(e):
            if k%p==0:
                k//=p
        if k%p==0:
            return False
    for p in range(7,isqrt(k)+1,4):
        if prime(p) and k%p==0:
            k//=p
            if k%p==0:
                return False
    return k==1 or (k%4==3 and prime(k))


def root_up(q):
    scale=10**28
    return F(isqrt(q.numerator*scale**2//q.denominator)+1,scale)


def projection():
    B=F(2350,119)
    ds=[k for k in range(1,4097) if divisor_allowed(k)]
    assert len(ds)==1883
    def schedule(base,L,axis):
        terms=[]
        intercept=B/L
        slope=F()
        for k in ds:
            w=4 if k%4==0 else k%2
            size=period(base,k)*axis
            mass=F(w,k*L)
            gradient=mass*F(size,4*L)
            intercept-=mass
            slope+=gradient
            terms.append((F(4*L,size),mass,gradient))
        assert intercept>=0
        return intercept,slope,sorted(terms,reverse=True)
    I3,S3,E3=schedule(3,180000000,2)
    I5,S5,E5=schedule(5,123000000,18)
    M=F(250,49)*F(31,100)*F(31734567,320000)**2
    transient=root_up(2*B)*(F(3,180000000)+F(1,123000000))
    size=F(11,90*2**26)
    used=value=F()
    for g in range(1,10001,2):
        while E3 and E3[-1][0]<=g:
            _,m,s=E3.pop()
            I3+=m
            S3-=s
        while E5 and E5[-1][0]<=g:
            _,m,s=E5.pop()
            I5+=m
            S5-=s
        mass=min(size*g,F(1,50)-used)
        value+=mass*root_up(M/g)*(root_up(I3+I5+g*(S3+S5))+transient)
        used+=mass
        if used==F(1,50):
            break
    assert g==6627 and used==F(1,50)
    assert F(15559390726487,10**18)<value<F(15559390726488,10**18)
    assert 15559390726488-6911483782151==8647906944337
    p,r=81944351,24461
    assert prime(p) and prime(61) and prime(401) and r==61*401
    assert pow(3,r,p)==1 and pow(3,r//61,p)!=1 and pow(3,r//401,p)!=1
    assert pow(3,r,4*p)!=1 and pow(3,2*r,4*p)==1
    assert r*7451==182258911 and 7451%2==1
    # Centered target formula with a nonuniform phase law on p=7.
    b=Counter((pow(9,j,7)+1)%7 for j in range(3))
    for s in range(7):
        center=[F(b[t],3)-F(1,7) for t in range(7)]
        v=sum((F(1,7)-(t==s))*center[t] for t in range(7))
        assert v==-center[s]
    print("2767: exact rebate breakpoint allocation, 6627 last order, primitive 4p control and frozen ledger gap",flush=True)


def independent_merge():
    plan=decode("sources/2766/plan.json")
    rank=decode("sources/2764/exact.json")
    merged=decode("sources/2766/merged.json")
    partial=decode("sources/2766/partial.json")
    assert len(rank["windows"])==74 and sum(r["terminal_rank"]==0 for r in rank["windows"])==5
    assert 74-5-2-4==63
    stocks=dict((i,int(s,16)) for i,s in plan["stock"])
    assert all(gcd(s,prod(v for j,v in stocks.items() if j!=i))==1 for i,s in stocks.items())
    expected={tuple(x["key"]):x for x in rank["windows"]}
    selected={tuple(w["key"]):w for w in plan["windows"]}
    by=defaultdict(dict)
    receipts=sorted((ROOT/"receipts/j11-clips").glob("*.clip.json"))
    assert len(receipts)==18
    for receipt in receipts:
        raw=receipt.read_bytes()
        envelope=json.loads(raw)
        r=envelope["receipt"]
        assert raw==canonical(envelope)
        assert sha(canonical(r))==envelope["receipt_sha256"]
        assert r["plan_sha256"]==merged["plan_sha256"]==sha(read("sources/2766/plan.json"))
        k=tuple(r["key"])
        assert k in selected and r["clip"] not in by[k]
        by[k][r["clip"]]=(r,sha(raw))
    for w,q in zip(plan["windows"],merged["windows"],strict=True):
        k=tuple(w["key"])
        assert w==expected[k] and q["key"]==w["key"]
        blocks=w["cover"]["blocks"]
        assert all(set(edge)&set(blocks) for edge in w["cover"]["edges"])
        R=prod(stocks[i] for i in blocks)
        assert R.bit_length()==q["modulus_bits"]
        residues=defaultdict(lambda:1)
        counts=Counter()
        commits=[]
        votes=[0]*4
        a,b,n=w["native"]
        lo,hi=w["physical"]
        assert b==32*3**23 and a-b<lo<=a<=a+b*(n-1)<=hi<a+b*n
        assert sorted(by[k])==list(range(w["clips"]))
        for clip,(r,h) in sorted(by[k].items()):
            left=clip*w["clip_width"]
            right=min(n-1,left+w["clip_width"]-1)
            assert r["index"]==[left,right] and r["u"]==[a+b*left,a+b*right]
            assert r["e"]==[44207255603145529268429377537*k[0]*u for u in r["u"]]
            assert r["stream_bytes"]==9*r["terminal"]
            assert len(set(r["stream_sha256"]))==1 and len(r["stream_sha256"][0])==64
            assert sha(canonical(r["atoms"]))==r["atom_sha256"][0]==r["atom_sha256"][1]
            assert prod(int(u,16) for tag,c,u in r["atoms"])%R==int(r["product"],16)
            assert gcd(int(r["product"],16),R)==int(r["gcd"],16)==1
            commits.append([clip,h,r["stream_sha256"][0]])
            for i,v in enumerate(r["visits"]):
                votes[i]+=v
            for tag,c,u in r["atoms"]:
                residues[tag]=residues[tag]*int(u,16)%R
                counts[tag]+=c
        assert q["atoms"]==[[j,counts[j],format(residues[j],"x")] for j in sorted(counts)]
        assert q["terminal"]==w["terminal_rank"]==sum(counts.values())
        assert votes==w["visits"]==q["visits"]
        assert sha(canonical(commits))==q["clip_commitment_sha256"]
        v=prod(residues.values())%R
        assert q["complete"] and q["status"]=="excluded" and q["whole_gcd"]=="1"
        assert int(q["whole_product"],16)==v and gcd(v,R)==1
    p=partial["windows"][0]
    assert partial["unique_clips"]==1 and p["missing"]==[[1,2]] and p["terminal"]==191613
    assert all(not w["complete"] and w["status"]=="open" and w["whole_gcd"] is None
               and w["whole_product"] is None for w in partial["windows"])
    assert sum(w["terminal"] for w in merged["windows"])==2974064
    print("2766: independent 18-clip product fold, all four graph covers and open partial coverage",flush=True)


def merge_controls():
    runner=ROOT/"sources/2766"
    clips=ROOT/"receipts/j11-clips"
    cmd=[sys.executable,"-IB",str(runner/"j11_batch.py"),"--budget",str(ROOT/"sources/2764"),
         "merge",str(runner/"plan.json")]
    with TemporaryDirectory(prefix="a303656-wave344-merge-") as tmp:
        work=Path(tmp)
        partial,conflict=work/"partial",work/"conflict"
        partial.mkdir()
        conflict.mkdir()
        name="1649-1-00000.clip.json"
        raw=(clips/name).read_bytes()
        (partial/name).write_bytes(raw)
        first=work/"first.json"
        full=work/"full.json"
        check_output([*cmd,str(partial),"--out",str(first)],cwd=ROOT)
        assert first.read_bytes()==read("sources/2766/partial.json")
        check_output([*cmd,str(clips),str(partial),"--out",str(full)],cwd=ROOT)
        assert full.read_bytes()==read("sources/2766/merged.json")
        mutated=json.loads(raw)
        claim=mutated["receipt"]
        tag="1"*64 if claim["stream_sha256"][0]!="1"*64 else "2"*64
        claim["stream_sha256"]=[tag,tag]
        mutated["receipt_sha256"]=sha(canonical(claim))
        (conflict/name).write_bytes(canonical(mutated))
        fail=work/"should-not-exist.json"
        trial=run([*cmd,str(clips),str(conflict),"--out",str(fail)],capture_output=True,cwd=ROOT)
        assert trial.returncode!=0 and b"conflicting duplicate" in trial.stderr and not fail.exists()
    print("2766: published merger matches partial and full bytes, deduplicates retries and rejects a conflicting commitment",flush=True)


if __name__=="__main__":
    twist()
    projection()
    independent_merge()
    merge_controls()
