"""Offline Wave 41 checksum, partition, original-equation and small class checks."""
import ast
from collections import Counter
from hashlib import sha1, sha256
import json
from pathlib import Path
import re
import runpy

ROOT = Path(__file__).resolve().parent
P = 11
ALPHA = (1,47,9,0)


def read(file):
    return (ROOT/file).read_text()


def checksum(file):
    return sha256((ROOT/file).read_bytes()).hexdigest()


def doc(file):
    return json.loads(read(file))


def digest(value):
    return sha256((json.dumps(value,separators=(",",":"))+"\n").encode()).hexdigest()


def source_integrity():
    for row in doc("source-map.json"):
        blob = (ROOT/row["file"]).read_bytes()
        header = b"blob "+str(len(blob)).encode()+b"\0"
        assert sha1(header+blob).hexdigest()==row["blob"],row
    if (ROOT/"manifest.json").exists():
        for file,pin in doc("manifest.json").items():
            assert checksum(file)==pin,file


def chart_rows(text):
    rows = {}
    for line in text.splitlines():
        if not line.startswith("CHART "):
            continue
        group,u,sha,bins,passed,total,sha15 = re.fullmatch(
            r"CHART (\([^()]+\)) (\([^()]+\)) (\w+) (\([^()]+\)) (\d+) (\d+) (\w+)",
            line).groups()
        assert sha not in rows
        rows[sha] = (ast.literal_eval(group),ast.literal_eval(u),ast.literal_eval(bins),
                     int(passed),int(total),sha15)
    return rows


def extinct_union():
    all_dead = [ast.literal_eval(t[4:])[0] for t in read("inputs/partition14_all.out").splitlines()
                if t.startswith("C14 ")]
    raw4 = [t[6:].split(" Counter(",1) for t in read("inputs/lift15_four.out").splitlines()
            if t.startswith("ROW15 ")]
    four = {}
    for row, histogram in raw4:
        h,_,n,_,count,_=ast.literal_eval(row)
        assert n==121 and count==0 and h not in four
        [digit] = re.findall(r"\(None, (\d+), None, None\)",histogram)
        four[h] = int(digit)
    overlaid = {}
    for line in read("inputs/row29_receipt.out").splitlines():
        if not line.startswith("ROW29 "):
            continue
        h,hist,n,_ = re.fullmatch(r"ROW29 (\w+) (\([^()]+\)) (\d+) (\w+)",line).groups()
        bins = ast.literal_eval(hist)
        assert h not in overlaid and int(n)==sum(bins)==121
        assert len(bins)==12 and bins[0]==bins[-1]==0
        overlaid[h]=bins
    assert len(all_dead)==len(set(all_dead))==len(overlaid)==200
    assert set(all_dead)==set(overlaid)
    assert len(four)==4 and all(overlaid[h][d]==121 for h,d in four.items())
    remaining = set(overlaid)-set(four)
    assert len(remaining)==196 and sum(sum(overlaid[h]) for h in remaining)==23716
    return set(all_dead),four,remaining


def check_charts():
    dead,four,remaining = extinct_union()
    freeze = chart_rows(read("sources/1118/receipts.txt"))
    groups = Counter(row[0] for row in freeze.values())
    assert groups=={(0,44):11,(33,9):11,(40,25):11}
    live8 = {h for h,row in freeze.items() if row[0]==(0,44)}
    assert not (dead & live8) and len(dead|live8)==211
    assert set(row[1] for h,row in freeze.items() if h in live8)=={
        ((9*s*s+4*s+2)%P,s,*([0]*7)) for s in range(P)}
    f17 = [int(line.split()[1]) for line in read("inputs/family17_all.out").splitlines()
           if line.startswith("FAMILY16 ")]
    assert sorted(f17)==list(range(P))
    assert "9s^2+4s+2" in read("inputs/937-README.md")
    for _,group in freeze.items():
        kind,_,bins,blocks,count,_=group
        if kind==(40,25):
            assert bins==(121,0,0) and blocks==count==0
        else:
            assert bins==(0,1331,0) and blocks==231 and count==231*P**36
    for kind in groups:
        n=sum(row[4] for row in freeze.values() if row[0]==kind)
        assert n==(0 if kind==(40,25) else 21*P**38)
    assert len(freeze)-len(live8)==22 and 211-22==189

    def new(q):
        a=sum(x*y for x,y in zip(q,(8,7,3,6,6,1,0,0,0,0,0)))%P
        b=sum(x*y for x,y in zip(q,(0,5,1,0,0,0,1,0,0,0,0)))%P
        return (5+a+4*b)*(5*a+6*b)%P
    def old(q):
        a,b=(q[0]+4*q[1])%P,(q[2]+2*q[1])%P
        return (a+b+3)*(a+4*b+8)%P
    assert [(old(q),new(q)) for q in ((0,5,0),(12,12,6))]==[(0,4),(5,0)]
    assert sum((5+a+4*b)*(5*a+6*b)%P==0 for a in range(P) for b in range(P))==21
    print("K5(8) scoped p15",len(four),len(remaining),len(live8),21*P**38)
    print("K5(5) scoped p15",22,189,"row28 transfer (0,4), (5,0)")
    return freeze


def check_native(frozen):
    cross=runpy.run_path(str(ROOT/"inputs/raw-stack/cross.py"))
    raw,F,closure,env=cross["chart"](14)
    anchor=cross["head"](ALPHA,closure,env,14)
    count=Counter()
    headline={
      (138380946885,1956146513,364566635,71727698,2101434):((14,4),(28,1),(29,2)),
      (283027620111,68213499180,12713228356,2501779014,71946143):(),
      (212634073624,1644786288,306550831,60323536,1730569):((14,6),(15,6),(28,1))}
    for key,parents,expected_key in (
        (5,{(33,9),(40,25)},(5,2,4,9,5)),(8,{(0,44)},(8,10,3,0,5))):
        data=read(f"receipts/key{key}.stdout")
        log=doc(f"receipts/key{key}-run.json")
        assert checksum(f"receipts/key{key}.stdout")==log["sha256"]
        if log["exit_code"]==0:
            assert log["frozen_equal"] and log["sha256"]==log["frozen_sha256"]
            got=chart_rows(data)
            assert got=={h:r for h,r in frozen.items() if r[0] in parents}
            if key==8:
                assert f"COVER8 4 196 11 {21*P**38}" in data
        for line in data.splitlines():
            if not line.startswith("NATIVE "):
                continue
            h,meta,positive,v,r,digits,point_sha=re.fullmatch(
                r"NATIVE (\w+) (.+) (True|False) (\([^()]+\)) (\([^()]+\)) (\[.*\]) (\w+)",
                line).groups()
            anc,u=ast.literal_eval(meta)
            v,r,digits=ast.literal_eval(v),ast.literal_eval(r),tuple(ast.literal_eval(digits))
            f=frozen[h]
            assert f[:2]==((anc[2][0],anc[-1][0]),u)
            assert f[0] in parents
            x,control=cross["probe"](raw,F,ALPHA,v,15,(0,1),digits,point_sha)
            assert control["ranks"]==r and (positive=="True")== (not digits)
            assert cross["key_from_physical"](x,anchor,closure["fc"])==expected_key
            assert tuple(t%P for t in anc[0])==expected_key and x[0]==1
            if v in headline:
                assert digits==headline.pop(v)
            count[key]+=1
        if log["exit_code"]==0:
            assert count[key]=={5:33,8:22}[key]
    assert not headline
    print("independent original 33 rows and 32 highest-digit directions",dict(count))


def check_literal_limit():
    for pr, row in doc("receipts/literal-replays.json").items():
        assert row["exit_code"]==0 and row["frozen_equal"]
        assert checksum(f"receipts/{pr}.stdout")==row["sha256"]==checksum(f"sources/{pr}/replay.txt")
    m=2**17
    for e in (1,2,m-1,m,m+1,m*m-1,m*m):
        i,j=divmod(-e,m)
        i=-i
        assert 1<=i<=m and 0<=j<m and i*m-j==e
    assert read("receipts/1121.stdout").splitlines()[-1]==f"literal first return > {2*m*m}"
    print("literal verified lower bound",2*m*m)


if __name__=="__main__":
    source_integrity()
    frozen=check_charts()
    check_native(frozen)
    check_literal_limit()
    runpy.run_path(str(ROOT/"class_controls.py"),run_name="__main__")
