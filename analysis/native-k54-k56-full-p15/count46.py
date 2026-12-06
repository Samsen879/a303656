import ast, sys
from collections import Counter
from hashlib import sha256
from pathlib import Path

i,base,p14,p15,raw,stack,oldlog = sys.argv[1:]
i = int(i)
K,X,fit_h,factors = {
    4: ((4,3,8,1,5),(92,58,8,1,5),
        "cb9fcc96d66472ef051a5f9b0eb0cd760f3f62ffa051e549f172cf7fa9dbd437",
        ((10,1,4),(2,5,1))),
    6: ((6,1,0,6,5),(347,188,33,6,5),
        "3229ba3a2ecda037391f85eb812b4e635172b598da344e92859312b1f64d8595",
        ((8,1,5),(9,5,6))),
}[i]

def read(path,h):
    b=Path(path).read_bytes()
    assert sha256(b).hexdigest()==h
    return b.decode()

def edit(s,a,b):
    assert s.count(a)==1,a
    return s.replace(a,b,1)

s=read(base,"f528b8a19519242eeb570f9444c1b7757eea7f57d50359afa29a21e6482484c2")
read(p14,"6fe19fd0b064737ac4b964a9fad4cd57258fe72e5c953629502ae778fa0a646a")
read(p15,"527fcfdf4bcc02af6217796b02aac1dae1c6be6b40f41912cb08e7ce2f727b20")
rn={}
exec(read(raw,"16c33012c0756236231357730ef28d523c554a356379e37cf6dbd5e7c0ac6c05")
     .split("from hashlib import sha256")[0],rn)

def native(r,F,x,pos):
    p,m=11,11**15
    x=tuple(x)
    rr=rn["original"](x,m)
    assert tuple(rr)==tuple(F(x,m)) and len(rr)==33
    assert not any(t%p**14 for t in rr) and bool(any(rr))!=pos
    J=list(zip(*(tuple((b-a)%m//p**14 for a,b in zip(rr,rn["original"](
        r.add(x,r.unit(32,j),p**14),m))) for j in range(32))))
    rank=r.Frame(J,32).rank,r.Frame([a+(b//p**14,) for a,b in zip(J,rr)],33).rank
    assert rank==(27,27 if pos else 28)
    return x,rank,[(j,t//p**14) for j,t in enumerate(rr) if t]

def upgrade(s):
    s=edit(s,'            roots=list(blocks(lambda u:val(G,u,5),nvar,G,5))','''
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
    h='                print("RAW15",key,q,b,u,v,r.digest(x),'
    return edit(s,h,'                print("ORIGINAL15",h,v,native(r,F,x,bool(n)))\n'+h)

s=s.split("\nr,meta,scans=",1)[0]
s=s.replace("(5,2,4,9,5)",str(K)).replace("(500,266,48,9,5)",str(X))
s=edit(s,"skip={(33,9),(40,25)}","skip=set()")
s=edit(s,"    meta[h]=(anc,q0)",'''    meta[h]=(anc,q0)
    if h==fit_h:
        Wfit.extend(r.Frame(r.constant_translation(P,d,5,degrees_from=2).right,d).right)''')
s=edit(s,"        assert c\n","")
s=edit(s,"        if (c,len(parts)) in raw15ctl:continue",
         "        if not c or (c,len(parts)) in raw15ctl:continue")
s=edit(s,"    assert len(H)==1 and len(R)>1","    assert len(H)==1")
s=edit(s,"    rec=(anc,q0,h,len(parts)","    saved=rec\n    rec=(anc,q0,h,len(parts)")
s=edit(s,'    print("FAST",rec,flush=True)\n    return',
         '    print("FAST",rec,flush=True)\n    byq[h]=dict(saved)\n    if H[0][0]:return')
s=edit(s,'lift=lift[:lift.index("\\ndigest = r.digest(sorted(led15))")]',
         'lift=upgrade(lift)\nlift=lift[:lift.index("\\ndigest = r.digest(sorted(led15))")]')
s=edit(s,'skipped=skip,original=ra["original"])',
         'skipped=skip,original=ra["original"],native=native,byq={},fit={},Wfit=[],fit_h=fit_h)')
sys.argv=[base,p14,p15,raw,stack]
e=dict(upgrade=upgrade,native=native,fit_h=fit_h)
exec(compile(s,base,"exec"),e)
ns=e["ns"]
r=ns["r"]
scans,rows=sorted(ns["scans"]),sorted(ns["led15"])
lab=[(q,tuple(r.matvec(ns["Wfit"],q)),c) for q,c in sorted(ns["fit"].items())]
assert len(lab)==len({ab for q,ab,c in lab})==121
(a,b,c),(d,f,g)=factors
assert all((a+b*x+c*y)*(d+f*x+g*y)%11==z for q,(x,y),z in lab)
assert sum(c==0 for q,ab,c in lab)==21
print("FACTOR",ns["Wfit"],r.digest(lab))

lines=Path(oldlog).read_text().splitlines()
[old]=[ast.literal_eval(x.split(" ",1)[1]) for x in lines if x.startswith("P14LEDGER ")]
assert len(old)==211 and r.digest(old)=={
 4:"8a22123a1d759c0b24bce9e491394cfbe0e67aa6df13620d3295408ea31e422f",
 6:"014b9345fea24950dde54b7d39b68d41c24349a314d0912eff604f3e87c39331"}[i]
fix={}
for line in lines:
    if line.startswith("HASHFIX "):
        a,u,h,g=ast.literal_eval(line.split(" ",1)[1])
        fix[a,u,h]=g
assert len(fix)==(i==4) and set(fix)=={x[:3] for x in old if not isinstance(x[2],str)}
old=[(a,u,fix.get((a,u,h),h),t,n,g) for a,u,h,t,n,g in old]
P={x[:3]:(x[3],x[4]) for x in old}
assert len(P)==len(scans)==211 and {x[:3] for x in scans}==set(P)
assert all(P[a,u,h]==(t,n*w) for a,u,h,t,n,w,*_ in scans)
hist=Counter()
zero=set()
for a,u,h,t,n,w,H,l,g in scans:
    assert w==11**11 and len(H)==1
    hist.update(dict(H))
    if H[0][0]==0:
        zero.add(h)
assert hist=={0:1331,2:484,6:484,7:484,8:484,10:484}
assert zero=={x[0] for x in rows}=={x[2] for x in old if x[3:5]==(121,11**13)}
assert len(rows)==11
for h,t,n,S,w,g in rows:
    assert (t,n,S,w)==(121,1331,(((14,2,2,0),1100),((14,2,2,11**13),231)),21*11**14)
print("RESULT",i,dict(sorted(hist.items())),sum(x[4] for x in rows)*11**23,
      r.digest(scans),r.digest(rows))
