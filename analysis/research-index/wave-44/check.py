"""Verify Wave 44 immutable sources, chart evidence, and original-coordinate controls."""
import ast
import base64
from collections import Counter
from hashlib import sha1, sha256
import json
from pathlib import Path
import re
import runpy
import zlib

ROOT = Path(__file__).resolve().parent
P = 11
ALPHA = (1,47,9,0)
KEYS = ((0,7,2,2,5),(1,6,9,10,5))
CENTERS = ((143,84,13,2,5),(551,292,53,10,5))
OLD = ("311ce20585802246662d972585b44b7341093fc3ce03a867909dbf7e83d5a315",
       "7e02e2fa4cebfed496ee41f6a351ac3e957cc10097a17c506c6d29f400859bd3")
SCANS = ("487b94538c10305a4a4c6a17d58fbd1427d2a598871a694296c870f5672dc2ad",
         "4bca6df901d543f251947aab591434a7182867c0c2d9d2bfe146e85455b88599")
LAST = ("86b43c1dc07ba4b6a498a0c0ee5565fff53f878ca51e336376ee08bd398296a3",
        "9df1f85b692a1da58d68168089af4b5f4a5bb621eb0d0a38e1f5f2ce515200fd")
LOGS = ("51b02c1fdb2e2be0eaa55d304351b944c08248ab164de5368992787d3cdcf56e",
        "1a8d096967811c1ac13ca5c3fca2c5cc72109c28faf4bb80d6737ad598abdb91")
EXCEPTIONS = (
    ((143,84,13,2,5),(0,0),(88,43,8,0,0),(38,4,0,0,0,0),(4,0,0,0),(37,0,7,0,0,0,0)),
    ((551,292,53,10,5),(0,0),(77,42,7,0,0),(61,8,0,0,0,0),(8,0,0,0),(15,0,0,7,0,0,0)),
)
NATIVES = (
    (((12629802537,229415500178,202830498224,39634089211,844308767),()),
     ((24382401857,69628932270,13012276873,2542652774,54161948),((14,7),(15,1),(28,7)))),
    (((131399336630,97608038435,71418436978,14051514003,28269323),()),
     ((1443527317,2927909,545994,107557,214),((14,9),(28,8)))),
)


def read(path):
    return (ROOT/path).read_text()


def rawbytes(path):
    return (ROOT/path).read_bytes()


def document(path):
    return json.loads(read(path))


def digest(rows):
    return sha256((json.dumps(rows,separators=(",",":"))+"\n").encode()).hexdigest()


def frozen(obj):
    return tuple(map(frozen,obj)) if isinstance(obj,(list,tuple)) else obj


def check_pins():
    for r in document("source-map.json"):
        b=rawbytes(r["file"])
        assert sha1(b"blob "+str(len(b)).encode()+b"\0"+b).hexdigest()==r["blob"],r
    if (ROOT/"manifest.json").exists():
        for p,d in document("manifest.json").items():
            assert sha256(rawbytes(p)).hexdigest()==d,p
    m=document("pr-metadata.json")
    heads={row["number"]:row["head_sha"] for row in m["prs"]}
    assert heads[1148]=="69fab42a1184b9f56f61fe4a5c09f734438ef55a"
    for e in m["git_compares"]:
        assert (e["base"],e["head"])==(heads[e["from"]],heads[e["to"]])
    upstream=read("sources/1148/README.md")
    for expected in (*OLD,*SCANS,*LAST,*LOGS):
        if expected not in upstream:
            assert expected in read("sources/1148/k5pair15.py")
    for n in ("partition14.py","lift15_four.py","raw_k51.py"):
        assert sha256(rawbytes("inputs/"+n)).hexdigest() in read("sources/1148/k5pair15.py")


def census():
    run=document("receipts/972-run.json")
    current=read(run["output"]).splitlines()
    old=read("inputs/remaining20_5.out").splitlines()
    assert run["exit_code"]==0 and sha256(rawbytes(run["output"])).hexdigest()==run["sha256"]
    predecessors=(("pr1061","join50.py"),("pr1074","join51.py"))
    sets=[]
    for i,key in enumerate(KEYS):
        d,g=predecessors[i]
        assert OLD[i] in read(f"inputs/{d}/{g}")
        assert str(31*P**36) in read(f"inputs/{d}/join-output.txt")
        pattern=f"TOTAL {key} "
        [line]=[l for l in current if l.startswith(pattern)]
        [pin]=[l for l in old if l.startswith(pattern)]
        assert line==pin and "1221 211" in line
        prefix=f"IDENTITY64 {i} "
        [data]=[l[len(prefix):] for l in current if l.startswith(prefix)]
        rows=frozen(json.loads(zlib.decompress(base64.b64decode(data))))
        assert len(rows)==211 and digest([r[:3] for r in rows])==OLD[i]
        by_h={r[2]:r for r in rows}
        assert len(by_h)==211
        assert len({(r[0],r[1]) for r in rows})==211
        assert all(r[0][0]==CENTERS[i] and tuple(x%P for x in r[0][0])==key for r in rows)
        assert Counter(r[3][-1] for r in rows)=={121:176,11:33,1331:2}
        assert sum(r[0]==EXCEPTIONS[i] for r in rows)==11
        assert sum(r[-2]*r[-1] for r in rows)==231*P**33
        sets.append(by_h)
    ac=[{r[:2] for r in old.values()} for old in sets]
    assert not ac[0]&ac[1]
    print("independent #972 live chart census",*[len(s) for s in sets],
          "physical address overlap",len(ac[0]&ac[1]),"coefficient hash overlap",len(sets[0].keys()&sets[1].keys()))
    return sets


def check_chart_side(i,old,selection=False):
    stem=("selected" if selection else "key")+str(i)
    run=document(f"receipts/{stem}-run.json")
    stage=rawbytes(run["output"])
    assert sha256(stage).hexdigest()==run["sha256"]
    records=[ast.literal_eval(l) for l in read(f"receipts/{stem}.charts").splitlines()]
    assert all(a[2]<=b[2]<=len(stage) for a,b in zip(((0,0,0),*records),records))
    charts={}
    totals=Counter()
    group=Counter()
    lastrows=[]
    for r,end,off in records:
        a,u,h,s,n,w,H,term_count,idx=r
        assert h not in charts
        asc=old[h]
        assert (a,u,h,s)==(*asc[:3],asc[3][-1])
        [(c,k)]=H
        assert c in (0,2,6,7,8,10)
        assert n==k==(121 if s==1331 or c==0 else 11)
        assert w==P**11 and (term_count==0)==(c==0)
        assert (a==EXCEPTIONS[i])==(c==0)
        totals[c]+=n
        group[c,s]+=1
        if c==0:
            assert end is not None
            hh,j,k,stats,reduced,checksum=end
            assert (hh,j,k,reduced)==(h,121,1331,231*P**13)
            assert stats==(((14,2,2,0),1100),((14,2,2,P**13),231))
            lastrows.append(end)
        else:
            assert end is None
        charts[h]=r
    if selection:
        chosen=document("receipts/selection.json")[str(i)]
        assert run["exit_code"]==0 and len(charts)==len(lastrows)==1
        r=charts[chosen["h"]]
        assert (r[0],r[1])==(frozen(chosen["ancestor"]),tuple(chosen["q0"]))
        assert totals=={0:121} and lastrows[0][-2]*P**23==21*P**37
    elif run["exit_code"]==0:
        assert run["sha256"]==LOGS[i]
        assert len(charts)==211 and set(old)==set(charts)
        assert digest(sorted(charts.values()))==SCANS[i] and digest(sorted(lastrows))==LAST[i]
        assert totals=={0:1331,2:484,6:484,7:484,8:484,10:484}
        assert group=={(0,121):11,(2,121):22,(2,11):11,(2,1331):1,
                       (6,121):33,(6,11):11,(7,121):33,(7,1331):1,
                       (8,121):44,(10,121):33,(10,11):11}
        assert sum(r[4]*r[5] for r in charts.values())*P**23==31*P**36
        assert sum(r[-2] for r in lastrows)*P**23==21*P**38
        s=f"COVER {i} 211 200 11 {31*P**36} {21*P**38} {SCANS[i]} {LAST[i]}"
        assert stage.decode().splitlines()[-1]==s and s in read("sources/1148/README.md")
    else:
        assert run["exit_code"]==124
    cutoff=records[-1][-1] if records else 0
    status="single-chart gate" if selection else ("published stdout SHA-256 matched" if run["exit_code"]==0 else "bounded prefix")
    print(stem,"exact chart checkpoints",len(charts),
          "row29 veto",len(charts)-len(lastrows),"full terminal",len(lastrows),status)
    return charts,stage[:cutoff].decode()


def original_filters(charts_by_key,stage_by_key,selection=False):
    c=runpy.run_path(str(ROOT/"inputs/raw-stack/cross.py"))
    raw,F,closure,env=c["chart"](14)
    anchor=c["head"](ALPHA,closure,env,14)

    def evaluate(i,v,digits):
        x,info=c["probe"](raw,F,ALPHA,v,15,(0,1),digits)
        assert x[0]==1 and c["key_from_physical"](x,anchor,closure["fc"])==KEYS[i]
        return tuple(x),info

    named=document("receipts/named-controls.json") if not selection else []
    for i in (0,1):
        named_key=[x for x in named if x["key"]==i]
        if not selection:
            assert len(named_key)==2
        for (v,d),w in zip(NATIVES[i],named_key):
            x,info=evaluate(i,v,d)
            assert 29 not in dict(info["nonzero_digits"])
            assert info["ranks"]==(27,28 if d else 27)==tuple(w["rank"])
            assert x==tuple(w["coordinates"]) and c["digest"](x)==w["sha256"]
        counters=Counter()
        for l in stage_by_key[i].splitlines():
            if l.startswith("NATIVE29 "):
                h,q,v,d,x,rk=re.fullmatch(
                    r"NATIVE29 (\w+) (\([^()]+\)) (\([^()]+\)) (\[.*\]) (\([^()]+\)) (\([^()]+\))",l).groups()
                actual,info=evaluate(i,ast.literal_eval(v),tuple(ast.literal_eval(d)))
                assert actual==ast.literal_eval(x) and info["ranks"]==ast.literal_eval(rk)==(27,28)
                sd=charts_by_key[i][h][6][0][0]
                assert sd==dict(info["nonzero_digits"])[29] and 29 in info["zero_gradient_rows"]
                counters["nonzero_row29"]+=1
            if l.startswith("NATIVE15 "):
                h,meta,v,info=re.fullmatch(
                    r"NATIVE15 (\w+) (.+) (\([^()]+\)) (\(\[.*\], \([^()]+\), \([^()]+\)\))",l).groups()
                d,x,rk=ast.literal_eval(info)
                actual,result=evaluate(i,ast.literal_eval(v),tuple(d))
                assert actual==x and result["ranks"]==rk and ast.literal_eval(meta)==charts_by_key[i][h][:2]
                assert 29 not in dict(d)
                counters["terminal_veto" if d else "terminal_positive"]+=1
        if len(charts_by_key[i])==211:
            assert counters=={"nonzero_row29":10,"terminal_positive":11,"terminal_veto":11}
        if selection:
            assert counters=={"terminal_positive":1,"terminal_veto":1}
        print(f"K5({i}) original rows/gauge and 32 digit directions, named controls",len(named_key),dict(counters))


if __name__=="__main__":
    check_pins()
    old=census()
    result=[check_chart_side(i,old[i]) for i in (0,1)]
    original_filters([r[0] for r in result],[r[1] for r in result])
    sel=[check_chart_side(i,old[i],selection=True) for i in (0,1)]
    original_filters([r[0] for r in sel],[r[1] for r in sel],selection=True)
    for i,(complete,prefix) in enumerate(result):
        for h,row in sel[i][0].items():
            assert h not in complete or complete[h]==row
