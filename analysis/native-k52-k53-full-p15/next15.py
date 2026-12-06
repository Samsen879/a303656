import base64, json, sys, zlib
from collections import Counter
from hashlib import sha256
from pathlib import Path

i, base, p14, p15, raw, stack, olddir, *selection = sys.argv[1:]
i = int(i)
K, X, fit_h, W, factors = {
    2: ((2,5,5,7,5), (398,214,38,7,5),
        "2b8569caa13b116ef8efdfdfda74823f675868e7e186b3414b0348c0832f1701",
        ((8,4,4,6,6,1,0,0,0,0,0), (0,0,1,0,0,0,1,0,0,0,0)),
        ((10,1,3), (1,5,7))),
    3: ((3,4,1,4,5), (245,136,23,4,5),
        "f67c8df6412b4d6466c25f4a22933833b1d7ecf2deac56a6fc4c5df544767f2e",
        ((8,7,9,6,6,1,0,0,0,0,0), (0,5,5,0,0,0,1,0,0,0,0)),
        ((7,1,3), (1,5,1))),
}[i]

def source(path, digest):
    b = Path(path).read_bytes()
    assert sha256(b).hexdigest() == digest
    return b.decode()

def edit(s, a, b):
    assert s.count(a) == 1, a
    return s.replace(a, b, 1)

s = source(base, "f528b8a19519242eeb570f9444c1b7757eea7f57d50359afa29a21e6482484c2")
source(p14, "6fe19fd0b064737ac4b964a9fad4cd57258fe72e5c953629502ae778fa0a646a")
source(p15, "527fcfdf4bcc02af6217796b02aac1dae1c6be6b40f41912cb08e7ce2f727b20")
rs = source(raw, "16c33012c0756236231357730ef28d523c554a356379e37cf6dbd5e7c0ac6c05")
rn = {}
exec(rs.split("from hashlib import sha256")[0], rn)
original = rn["original"]

def native(r, F, x, pos):
    x = tuple(x)
    p, m = 11, 11**15
    rr = original(x, m)
    assert len(rr) == 33 and tuple(rr) == tuple(F(x, m))
    assert not any(t % p**14 for t in rr) and bool(any(rr)) != pos
    J = list(zip(*(tuple((b-a) % m // p**14 for a,b in zip(rr,
        original(r.add(x, r.unit(32,j), p**14), m))) for j in range(32))))
    aug = [row+(t//p**14,) for row,t in zip(J,rr)]
    rank = (r.Frame(J,32).rank, r.Frame(aug,33).rank)
    assert rank == (27, 27 if pos else 28)
    return [(j,t//p**14) for j,t in enumerate(rr) if t], x, rank

def use_lift(s):
    s = edit(s, '            roots=list(blocks(lambda u:val(G,u,5),nvar,G,5))', '''
            M=[r.matvec(list(zip(*B.left)),w) for w in D.left]
            A=r.Frame(list(zip(*M)),len(M))
            w29=A.solve(r.unit(6,3))
            assert w29 is not None and proj(get[:5],[w29],p)[0]==R[1]
            c29=byq[h][q]
            assert R[1]==({0:c29} if c29 else {})
            if h==fit_h:
                w28=A.solve(r.unit(6,2))
                assert w28 is not None and proj(get[:5],[w28],p)[0]==R[0]
                assert set(R[0])<={0}
                c=R[0].get(0,0)
                assert c==fit.setdefault(q,c)
            roots=[] if c29 else list(blocks(lambda u:val(G,u,5),nvar,G,5))''')
    head = '                print("RAW15",key,q,b,u,v,r.digest(x),'
    return edit(s, head, '''                print("ORIGINAL15",h,meta[h],v,native(r,F,x,bool(n)))
'''+head)

s = s.split("\nr,meta,scans=",1)[0]
s = s.replace("(5,2,4,9,5)",str(K)).replace("(500,266,48,9,5)",str(X))
s = edit(s, "skip={(33,9),(40,25)}", "skip=set()")
if selection:
    s = edit(s, "    if (anc[2][0],anc[-1][0]) in skipped:",
                "    if h != selected_charts[0]:")
s = edit(s, "        assert c\n", "")
s = edit(s, "        if (c,len(parts)) in raw15ctl:continue",
            "        if not c or (c,len(parts)) in raw15ctl:continue")
s = edit(s, "    assert len(H)==1 and len(R)>1", "    assert len(H)==1")
s = edit(s, "    rec=(anc,q0,h,len(parts)", "    saved=rec\n    rec=(anc,q0,h,len(parts)")
s = edit(s, '    print("FAST",rec,flush=True)\n    return',
            '    print("FAST",rec,flush=True)\n    byq[h]=dict(saved)\n    if H[0][0]:return')
s = edit(s, 'lift=lift[:lift.index("\\ndigest = r.digest(sorted(led15))")]',
            'lift=use_lift(lift)\nlift=lift[:lift.index("\\ndigest = r.digest(sorted(led15))")]')
s = edit(s, 'skipped=skip,original=ra["original"])',
            'skipped=skip,original=ra["original"],native=native,'
            'byq={},fit={},fit_h=fit_h,selected_charts=selected_charts)')
sys.argv = [base,p14,p15,raw,stack]
e = dict(use_lift=use_lift,native=native,fit_h=fit_h,selected_charts=selection)
exec(compile(s,base,"exec"),e)
ns = e["ns"]
r = ns["r"]
scans, rows = sorted(ns["scans"]), sorted(ns["led15"])

if ns["fit"]:
    lab = [(q,tuple(r.matvec(W,q)),c) for q,c in sorted(ns["fit"].items())]
    assert len(lab) == len({ab for q,ab,c in lab}) == 121
    (e,a,b),(f,g,h) = factors
    assert all((e+a*u+b*v)*(f+g*u+h*v)%11 == c for q,(u,v),c in lab)
    assert sum(c==0 for q,ab,c in lab) == 21
    print("FACTOR",r.digest(lab))

files = sorted(Path(olddir).glob(f"k5{i}_g?.out"))
assert len(files) == 6
old = []
for f in files:
    [b] = [line.split()[1] for line in f.read_text().splitlines()
           if line.startswith("LEDGER64 ")]
    old.extend(json.loads(zlib.decompress(base64.b64decode(b))))
old.sort()
oldsha = {
    2: "696946f4ce8f4597866c404a5c108b596f98db12d237a38c343cadeea4889124",
    3: "ec9765794fb7854517791db7d1166253065cc008a62175833600415f9ebe4bab",
}
assert len(old) == 211 and r.digest(old) == oldsha[i]
P = {r.digest(x[:3]): (x[3][-1],x[-2]) for x in old}
seen = {r.digest([a,u,h]) for a,u,h,*_ in scans}
assert len(P) == 211 and len(seen) == len(scans)
assert all(P[r.digest([a,u,h])] == (t,n*w) for a,u,h,t,n,w,*_ in scans)
pending = {h for a,u,h,t,n,w,H,l,g in scans if dict(H).get(0)}
assert pending == {v[0] for v in rows} and len(pending) == len(rows)
hist = Counter()
for a,u,h,t,n,w,H,l,g in scans:
    assert w == 11**11 and len(H) == 1
    hist.update(dict(H))
for h,t,n,stats,weight,dig in rows:
    assert (t,n,stats,weight) == (
        121,1331,(((14,2,2,0),1100),((14,2,2,11**13),231)),21*11**14)
if not selection:
    assert seen == set(P)
    assert pending == {x[2] for x in old if x[3][-1]==121 and x[-2]==11**13}
    assert hist == {0:1331,2:484,6:484,7:484,8:484,10:484}
    assert len(rows) == 11
print("RESULT",i,len(scans),len(rows),dict(sorted(hist.items())),
      sum(t[4] for t in rows)*11**23,r.digest(scans),r.digest(rows))
