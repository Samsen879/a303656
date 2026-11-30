import ast,base64,json,sys,zlib
from collections import Counter
from hashlib import sha256
from pathlib import Path

i,prev,base,p14,p15,raw,stack,oldlog,*only=sys.argv[1:]
i=int(i)
K,X={
 7:((7,0,7,3,5),(194,110,18,3,5)),
 9:((9,9,10,8,5),(449,240,43,8,5)),
 10:((10,8,6,5,5),(296,162,28,5,5)),
}[i]

def lift2(lift):
    lift=lift.replace('    ledger,stats,rstats=[],Counter(),Counter()', '''
    F0=[r.matvec(list(zip(*B.left)),w) for w in D.left]
    A=r.Frame(list(zip(*F0)),len(F0))
    w28=A.solve(r.unit(6,2))
    w29=A.solve(r.unit(6,3))
    assert w28 is not None and w29 is not None
    fit={}
    ledger,stats,rstats=[],Counter(),Counter()''')
    lift=lift.replace('            roots=list(blocks(lambda u:val(G,u,5),nvar,G,5))','''
            assert proj(get[:5],[w29],p)[0]==R[1]
            c29=byq[h][q]
            assert R[1]==({0:c29} if c29 else {})
            assert proj(get[:5],[w28],p)[0]==R[0] and set(R[0])<={0}
            c=R[0].get(0,0)
            assert c==fit.setdefault(q,c)
            roots=[] if c29 or c else list(blocks(lambda u:val(G,u,5),nvar,G,5))''')
    lift=lift.replace('    led15.append(out)', '''
    W=quotient[h]
    assert len(W)==2
    lab=[(q,tuple(r.matvec(W,q)),c) for q,c in sorted(fit.items())]
    assert len(lab)==len({w for q,w,c in lab})==p*p
    A=r.Frame([(1,x,y,x*x,x*y,y*y) for q,(x,y),c in lab],6)
    f=tuple(A.solve([c for q,w,c in lab]))
    assert A.rank==6
    c,l,m,a,b,k=f
    disc=(b*b-4*a*k)%p
    assert disc and pow(disc,(p-1)//2,p)==1
    H=r.Frame(((2*a,b),(b,2*k)),2)
    o=H.solve((-l%p,-m%p))
    x,y=o
    assert (c+l*x+m*y+a*x*x+b*x*y+k*y*y)%p==0
    assert sum(c==0 for q,w,c in lab)==2*p-1
    Q=(h,meta[h],W,f,tuple(o),r.digest(lab))
    fitleg.append(Q)
    print("FIT",Q,flush=True)
    led15.append(out)''')
    h='                print("RAW15",key,q,b,u,v,r.digest(x),'
    return lift.replace(h,'''                print("ORIGINAL15",h,meta[h],v,native(r,F,x,bool(n)))
'''+h)

code=Path(prev).read_bytes()
assert sha256(code).hexdigest()=="c55757704a17d5da50892efe80e867d8f25b007369c61f53951a65dbc76535aa"
s=code.decode().split('if ns["fit"]:',1)[0]
a=s.index("K, X, fit_h, W, factors = {")
s=s[:a]+s[s.index("def source(",a):]
a=s.index("def use_lift(")
s=s[:a]+s[s.index('s = s.split(',a):]
p0='s = edit(s, "skip={(33,9),(40,25)}", "skip=set()")'
assert s.count(p0)==1
s=s.replace(p0,p0+'''
s=edit(s,"    meta[h]=(anc,q0)","""    meta[h]=(anc,q0)
    quotient[h]=tuple(r.Frame(r.constant_translation(P,d,5,degrees_from=2).right,d).right)""")
''')
s=s.replace("use_lift(lift)","lift2(lift)").replace("use_lift=use_lift,","lift2=lift2,")
s=s.replace("fit={},fit_h=fit_h,","quotient={},fitleg=[],").replace(",fit_h=fit_h","")
sys.argv=[prev,i,base,p14,p15,raw,stack,oldlog,*only]
e=dict(K=K,X=X,lift2=lift2)
exec(compile(s,prev,"exec"),e)
ns=e["ns"]
r=ns["r"]
scans,rows,fac=(sorted(ns[k]) for k in ("scans","led15","fitleg"))

lines=Path(oldlog).read_text().splitlines()
[b]=[s.split()[1] for s in lines if s.startswith("LEDGER64 ")]
old=json.loads(zlib.decompress(base64.b64decode(b)))
assert len(old)==211 and r.digest(old)=={
 7:"221292ce869701a55d2b5cfeff155d2345529e609f9af24997097ef3edd41d9b",
 9:"f34a0a9d10a47a313826726e54b2b206d5cea754dd94c8de841b4cf2ede481f6",
 10:"7f23384ff5b7f9bf893fa71cc07d9696df91e70c2842f8741f739b0b9fe18596",
}[i]
fix={}
for line in lines:
    if line.startswith("HASHFIX "):
        a,u,h,g=ast.literal_eval(line[8:])
        fix[r.digest((a,u,h))]=g
assert len(fix)==(i in (9,10))
assert set(fix)=={r.digest(x[:3]) for x in old if isinstance(x[2],int)}
old=[(a,u,fix.get(r.digest((a,u,h)),h),t,n,g) for a,u,h,t,n,g in old]
P={r.digest(x[:3]):(x[3],x[4]) for x in old}
seen={r.digest(x[:3]) for x in scans}
assert len(P)==211 and len(seen)==len(scans)
hist=Counter()
zero=set()
for a,u,h,t,n,w,H,l,g in scans:
    assert w==11**11 and len(H)==1 and P[r.digest((a,u,h))]==(t,n*w)
    hist.update(dict(H))
    if H[0][0]==0:
        assert l==0
        zero.add(h)
assert zero=={x[0] for x in rows}=={x[0] for x in fac}
for h,t,n,S,w,g in rows:
    assert (t,n,S,w)==(121,1331,(((14,2,2,0),1100),((14,2,2,11**13),231)),21*11**14)
V,Q,O={
 7:((7,6,5,1),(5,3,0),((2,4,10),(9,1,10))),
 9:((7,1,5,6),(5,2,8),((8,4,2),(4,1,10))),
 10:((2,7,4,8),(5,7,2),((4,4,2),(2,1,10))),
}[i]
a,b,c,d=V
W=((8,a,b,6,6,1,0,0,0,0,0),(0,c,d,0,0,0,1,0,0,0,0))
for h,(anc,u),V,f,o,g in fac:
    assert W==V and Q==f[3:] and not any(u[2:])
    assert o==tuple((a+b*u[0]+c*u[1])%11 for a,b,c in O)
if not only:
    assert seen==set(P) and len(rows)==11
    assert zero=={x[2] for x in old if x[3:5]==(121,11**13)}
    assert hist=={0:1331,2:484,6:484,7:484,8:484,10:484}
print("RESULT",i,len(scans),len(rows),dict(sorted(hist.items())),
      sum(x[4] for x in rows)*11**23,r.digest(scans),r.digest(rows),r.digest(fac))
