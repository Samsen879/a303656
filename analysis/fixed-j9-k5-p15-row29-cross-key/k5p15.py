import ast, re, sys
from collections import Counter
from hashlib import sha256
from pathlib import Path

key,p14,p15,raw,stack,*archive=sys.argv[1:]
key=int(key)
def get(path,h):
    b=Path(path).read_bytes()
    assert sha256(b).hexdigest()==h
    return b.decode()

s=get(p14,"6fe19fd0b064737ac4b964a9fad4cd57258fe72e5c953629502ae778fa0a646a")
lift=get(p15,"527fcfdf4bcc02af6217796b02aac1dae1c6be6b40f41912cb08e7ce2f727b20")
ra={}
exec(get(raw,"16c33012c0756236231357730ef28d523c554a356379e37cf6dbd5e7c0ac6c05")
     .split("from hashlib import sha256")[0],ra)
if key==5:
    s=s.replace("(8,10,3,0,5)","(5,2,4,9,5)").replace(
        "(41,32,3,0,5)","(500,266,48,9,5)")
want={5:{(33,9),(40,25)},8:{(0,44)}}[key]
fit_h="eff9677bc60b10f5ebdca356895b9d4737c0b46b0cd567623b5f196207971139"

needle='    h = r.digest(tuple(sorted(P.items())))'
assert s.count(needle)==1
s=s.replace(needle,'''    f=sys._getframe(1)
    path=[]
    for name,var in (("twelfth","q0"),("eleventh","q0"),("tenth","w"),
                     ("nextblock","z"),("zero8","v")):
        f=f.f_back
        assert f.f_code.co_name==name
        if name=="zero8":path.append(f.f_locals["w"])
        path.append(f.f_locals[var])
    anc=tuple(reversed(path))
'''+needle)
s=s.replace('    if h in known or (selection is not None and h not in selection):',
'''    meta[h]=(anc,q0)
    if h==fit_h:
        Wfit.extend(r.Frame(r.constant_translation(P,d,5,degrees_from=2).right,d).right)
    if (anc[2][0],anc[-1][0]) not in wanted:''')
s="\n".join(t for t in s.split("\n") if not t.startswith(
    "assert r.digest(sorted(led13))"))
s=s[:s.index("\nfound = {v[0] for v in led14}\n")]

lift=lift.replace("s14 = Path(sys.argv.pop(1)).read_text()",
                  "s14=adapted\nsys.argv.pop(1)")
needle='            roots=list(blocks(lambda u:val(G,u,5),nvar,G,5))'
assert lift.count(needle)==1
lift=lift.replace(needle,'''            M=[r.matvec(list(zip(*B.left)),w) for w in D.left]
            A=r.Frame(list(zip(*M)),len(M))
            w29=A.solve(r.unit(6,3))
            assert w29 is not None and proj(get[:5],[w29],p)[0]==R[1]
            if h==fit_h:
                w28=A.solve(r.unit(6,2))
                assert w28 is not None and proj(get[:5],[w28],p)[0]==R[0]
                assert not any(R[1:]) and set(R[0])<={0}
                c28=R[0].get(0,0)
                assert c28==fit.setdefault(q,c28)
            cut=set(R[1])=={0}
            hist[h,"veto" if cut else "zero" if not R[1] else "varying"]+=1
            roots=[] if cut else list(blocks(lambda u:val(G,u,5),nvar,G,5))
            passes[h]+=bool(roots)''')
lift=lift.replace('                print("RAW15",key,q,b,u,v,r.digest(x),',
'''                rr=original(tuple(x),p**15)
                assert tuple(rr)==tuple(F15)
                jac=list(zip(*(tuple((b-c)%p**15//p**14 for b,c in zip(
                    original(r.add(tuple(x),r.unit(32,j),p**14),p**15),rr))
                    for j in range(32))))
                aug=[row+(t//p**14,) for row,t in zip(jac,rr)]
                rk=r.Frame(jac,32).rank,r.Frame(aug,33).rank
                assert rk==(27,27 if n else 28)
                print("NATIVE",h,meta[h],bool(n),v,rk,
                      [(j,t//p**14) for j,t in enumerate(rr) if t],r.digest(x))
                print("RAW15",key,q,b,u,v,r.digest(x),''')
lift=lift.replace('if {v[0] for v in led15} == set(targets):','if False:')
sys.argv=["lift15_four.py","partition14.py",stack,"-"]
ns=dict(adapted=s,wanted=want,meta={},hist=Counter(),passes=Counter(),
        fit={},Wfit=[],fit_h=fit_h,original=ra["original"])
exec(compile(lift,"<K5 p15>","exec"),ns)
r,old,rows,meta=(ns[k] for k in ("r","led13","led15","meta"))
assert len(old)==len(meta)==211 and len(rows)==11*len(want)
assert {v[0] for v in rows}=={h for h,(a,u) in meta.items()
                              if (a[2][0],a[-1][0]) in want}
ld=sorted((a,u,*o[1:]) for o in old for a,u in [meta[o[1]]])
assert r.digest(ld)=={
 5:"2fd5d1717bd9d31a76f8b1762d8129729030ba6c4d09d0443b44c92d07d92919",
 8:"5aea3a5f3ed6fd9dff6db3424f32b02a44a64708ef214c25089ed74f0632689d"}[key]

for j in sorted(want):
    out=sorted((a,u,v,tuple(ns["hist"][v[0],k] for k in
              ("veto","zero","varying")),ns["passes"][v[0]])
              for v in rows for a,u in [meta[v[0]]]
              if (a[2][0],a[-1][0])==j)
    assert len(out)==11 and len({t[0] for t in out})==1
    for a,u,v,h,b in out:
        if j==(40,25):
            assert v[1:3]==(11,121) and (h,b,v[-2])==((121,0,0),0,0)
        else:
            assert v[1:3]==(121,1331) and (h,b,v[-2])==(
                (0,1331,0),231,231*11**13)
        print("CHART",j,u,v[0],h,b,v[-2]*11**23,v[-1])
    digest=r.digest(out)
    assert digest=={
      (40,25):"77e729e30aec24bf76f44973d6e4a9883114c0c424aaf17987c2f7fca8b39675",
      (33,9):"8b4b60841fb86661897f3754fd9af49eb729c6a4ef8611e59ed9894bb8f7c8a7",
      (0,44):"dc045e3b300bd1b3d6c6d6eade34beda4fbf55cb23d9e829b43e6bc617e53953"}[j]
    print("GROUP",key,j,out[0][0],sum(v[-2] for a,u,v,h,b in out)*11**23,digest)

if key==5:
    W=ns["Wfit"]
    lab=[(q,tuple(r.matvec(W,q)),c) for q,c in sorted(ns["fit"].items())]
    assert len(lab)==len({w for q,w,c in lab})==121
    assert all((5+a+4*b)*(5*a+6*b)%11==c for q,(a,b),c in lab)
    assert r.digest(lab)=="e69e55f4bd76e27a9405d3038471ed25104396ee2c9ce4eb60a9529dd7adf16b"
if key==8 and archive:
    x,y,z=archive
    K={ast.literal_eval(t[4:])[0] for t in get(x,
      "4d976e0f33c9cc1efaac111dcfed0c749913f4d48c6405d6755b8c330e30975d"
      ).splitlines() if t.startswith("C14 ")}
    old4=[ast.literal_eval(t[6:].split(" Counter(",1)[0]) for t in get(y,
      "b59c7c98a147b74899d7cbd3f865f31b568e414ff8b15f490ed0dbc12780b9ea"
      ).splitlines() if t.startswith("ROW15 ")]
    dead4={v[0] for v in old4}
    assert len(dead4)==4 and all(v[2]==121 and v[-2]==0 for v in old4)
    dead={}
    for t in get(z,"b07a99c5d978b37a5d9da56a4a70e7c2055f4772b018e03a1d2f41874f47ef37").splitlines():
        if t.startswith("ROW29 "):
            h,c,n,d=re.fullmatch(r"ROW29 (\w+) (\([^)]*\)) (\d+) (\w+)",t).groups()
            assert h not in dead and int(n)==121
            dead[h]=ast.literal_eval(c)
    live={v[0] for v in rows}
    assert len(K)==200 and K==set(dead) and dead4<=K
    assert all(sum(dead[h])==121 and dead[h][0]==dead[h][-1]==0
               for h in K-dead4)
    assert not K&live and K|live==set(meta)
    print("COVER8",4,196,11,21*11**38)
