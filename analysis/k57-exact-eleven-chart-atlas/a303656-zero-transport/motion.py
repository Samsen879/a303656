from pathlib import Path
import argparse,sys
parser=argparse.ArgumentParser()
parser.add_argument("charts",nargs="*",type=int,default=list(range(11)))
charts=set(parser.parse_args().charts)
assert charts and charts <= set(range(11))
from ast import literal_eval
from hashlib import sha256
here=Path(__file__).resolve().parent
bundle=here.parent/"a303656-second-ordinary/frozen-1257"
for line in (bundle/"SHA256SUMS").read_text().splitlines():
    h,name=line.split("  ",1)
    if name.startswith("frozen/"):
        assert sha256((bundle/name).read_bytes()).hexdigest()==h,name
base=bundle/"frozen"
sys.argv=[__file__,str(base/"family16_child.py"),str(base/"raw_k51.py"),
          str(base/"replay9_p16.py"),str(base/"replay9_p15.py"),str(base/"771")]
anchors=literal_eval(here.joinpath("verify.py").read_text().split("anchors=",1)[1].split("seen=set()",1)[0])
f=sys.argv.pop(1)
b=Path(f).read_bytes()
assert sha256(b).hexdigest()=="beae55b6b964dcfced1e5f9278f90c7e6e3c15dfc03d73abc1b5402f05972ac5"
ref=sys.argv.pop(1)
refb=Path(ref).read_bytes()
assert sha256(refb).hexdigest()=="16c33012c0756236231357730ef28d523c554a356379e37cf6dbd5e7c0ac6c05"
oracle={}
exec(refb.decode().split("from hashlib import sha256")[0],oracle)
text=b.decode()
def cut(s,a,b,t):
    i=s.index(a)
    return s[:i]+t+s[s.index(b,i):]
text=cut(text,"fingerprints=(", "tag=",r'''charts=[["2f9780f7c818d35ec2dcd3328c319f8b78c7cf88e5cd41e27c85396cb79b1b2f",[9,0],[5,7]],["c68ac248422db49a5ae86529fd9b936e1ac095c6c145558dd8e8f972f0a1594a",[7,1],[7,4]],["24ec6642ea937e03024983f708fe9554be37776fb48f9ee0b2e86d0252bc09da",[2,2],[8,9]],["846d384acfbf0532b2a819376ec695b0ed19897783778c51c473d35af0ae8008",[5,3],[8,0]],["7c302ab4b7a45f5a1d25d6bf43e466519cc2f010b2d773a7f11edf442d7858d8",[5,4],[7,10]],["0f8565b564b0a2836fa8cb5f1e5380d0bcbc99f00a48363617988bf93fcfe87f",[2,5],[5,6]],["f741fbaa3bb3fde88369962aae52a4985d8af358fd183d97a091b77d79546d85",[7,6],[2,10]],["ccae5b6223ac1cc5cd0d9e326d3d91a8a6bf65e228b039ba5c1d4dcaf039ee78",[9,7],[9,0]],["f9c84dfb9fcc609c87f0844fa6c29cfc0d45dcd28a94dd5aff6928d4d026c379",[8,8],[4,9]],["20cd14272f7860146cdf1e2ea96ed57bfa14d21b9be1fe2f04b4fb91df109f02",[4,9],[9,4]],["d0c48587e1a30d5c3b86ed37c5aed8b65c24e535437be694c4b6362e1d0e85ba",[8,10],[2,7]]]
active=0
done=[]
def begin(origin,P):
    global active,wanted
    fp=r.digest(tuple(sorted(P.items())))
    for h,u,o in charts:
        if fp==h and u[1] in chosen:
            assert tuple(u)+(0,)*7==origin
            active=u[1]
            wanted=tuple(o)
            return True
    return False
def labels(q):
    W=((8,7,6,6,6,1,0,0,0,0,0),(0,5,1,0,0,0,1,0,0,0,0))
    return tuple(r.matvec(W,q))
def factors(a,b):
    j,k=wanted
    return ((a-j)%11,(5*(a-j)+3*(b-k))%11)
'''.replace('\\"','"'))

# Execute the frozen parent launcher only up to its final source execution.
env={}
exec(compile(text.rsplit("\nexec(z)",1)[0],f,"exec"),env)
s=env["s"].replace("(8,10,3,0,5)","(7,0,7,3,5)").replace("(41,32,3,0,5)","(194,110,18,3,5)")
z=env["z"]
old=env["s"]
assert z.count("s = "+repr(old))==1
z=z.replace("s = "+repr(old),"s = "+repr(s),1)
s0=s
z=cut(z,"    x,y=factors(*ab)\n    A,C=covectors()", "    if cert16:", '''    x,y=factors(*ab)
    assert x*y%p==0
    V1=(10,7,3,1,6,6,1,4)+(0,)*10
    V2=(8,4,3,9,8,8,5,8)+(0,)*10
    print('MATCHED-OLD-L', (x,y), L==tuple((y*a+x*b)%p for a,b in zip(V1,V2)),flush=True)
''')
a0='            U1=plus(plus(U,substitute(V,l),1),Vz,-1)'
j0=z.rindex(a0)
z=z[:j0]+z[j0:].replace(a0, a0+'\n            assert all(c%p**8==0 for g in plus(U1,U,-1) for c in g.values())',1)
z=z.replace("    top16.append(","    assert not (x or y) and c==0 and not any(L)\n    from itertools import product\n    dd0=(64,2,74,6,33);dd1=(7,0,4,9,0)\n    module={tuple((p*a*i+p*p*b*j)%p**3 for a,b in zip(dd0,dd1)):(i,j)\n            for i,j in product(range(p*p),range(p))}\n    assert len(module)==p**3\n    base=(194,110,18,3,5)\n    native=tuple((a+p*g.get(0,0))%p**4 for a,g in zip(base,U))\n    shift=tuple(((a-b)%p**4)//p for a,b in zip(native,anchors[active]))\n    assert all((a-b)%p==0 for a,b in zip(native,anchors[active])) and shift in module\n    slots=(0,1,2,3,7)\n    powers={1<<(6*j) for j in slots}\n    assert all(e==0 or e in powers or v%p**3==0 for f in U for e,v in f.items())\n    cols=[tuple(g.get(1<<(6*j),0)%p**3 for g in U) for j in slots]\n    ij=[module[v] for v in cols]\n    image={(0,0)}\n    for i,j in ij:\n        image={((a+t*i)%p**2,(b+t*j)%p) for a,b in image for t in range(p)}\n    sigma=(0,4,4,3,1,0,4,9,4,2,7)[active]\n    i0,j0=module[shift]\n    keys={((a+i0)%p**2,(b+j0)%p) for a,b in image}\n    live=sum(any((2*(i+9*j-sigma)*(i+9*j-sigma+2)+y*y)%p==0\n                 for y in range(p)) for i,j in keys)\n    print(\"MOTION\",active,q[:3],ij,\"PHYSICAL\",len(keys),\"AT18\",live,flush=True)\n    top16.append(")
z=cut(z,"def check16(a,raw,F):","\nexec(s)",r'''def check16(a,raw,F):
    assert len(top16)==len(new15)==1 and new15[0][1]==0
    done.append(active)
    print("FINISH",active,r.digest(top16),flush=True)
    top16.clear();old14.clear();new15.clear()
    if len(done)==len(chosen):
        assert set(done)==chosen
        raise SystemExit(0)
''')
tag='def advance(typ,q0,P,V,U,moved,B,D,H,chi,ev):'
assert s.count(tag)==1
s=s.replace(tag,tag+'\n    if labels(q0)!=wanted:return',1)
s=s.replace('def visit(Q,B,v,raw,F,a,ctl,H2,units,checked8):','def visit(Q,B,v,raw,F,a,ctl,H2,units,checked8):\n    rawbox[:]=[a,raw,F]')
# Rewrite the embedded p15 text once more after adding the low chart hook.
s=s.replace("    assert n*w==p**33 and len(old14)==len(new15)==121","    assert len(new15)==1").replace("    assert len({ab for _,_,ab in new15})==121","").replace("    assert sum(t[-2]*t[-1] for t,_,_ in old14)==p**36","").replace("    assert sum(c==0 for _,c,_ in new15)==21","").replace("    if active==1:\n        assert r.digest([(q,c) for q,c,_ in new15])==\"8dda8c48ce0285034b9b4cd8dc185bb88d1d678088063caac01f132910491b1f\"","")
old=s0
assert z.count("s = "+repr(old))==1
z=z.replace("s = "+repr(old),"s = "+repr(s),1)
env.update(original=oracle["original"], rawbox=[], ctr=set(),chosen=charts,anchors=anchors)
exec(compile(z,"<K57 p16>","exec"),env)
