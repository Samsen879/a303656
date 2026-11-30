from pathlib import Path
from itertools import product
from hashlib import sha256
from ast import literal_eval
from collections import Counter
import argparse
import sys

p=11
here=Path(__file__).resolve().parent
bundle=here.parent/"a303656-second-ordinary/frozen-1257"
motion=here.parent/"a303656-zero-transport/motion.py"
source=bundle/"source17.py"
assert sha256(motion.read_bytes()).hexdigest()=="e3a07d3ee1603576a7196caacc02d42c21417307793031026e575545aa7598e0"
assert sha256(source.read_bytes()).hexdigest()=="96dd3134e583a8f1562da74a92ccfed4672ab8a7c11adf0758fe37eed4cfdc31"
parser=argparse.ArgumentParser()
parser.add_argument("charts",type=int,nargs="*",default=list(range(2,11)))
parser.add_argument("--diagnose-only",action="store_true")
parser.add_argument("--atlas-only",action="store_true")
args=parser.parse_args()
assert len(set(args.charts))==len(args.charts) and set(args.charts)<=set(range(2,11))
d0,d1=(64,2,74,6,33),(7,0,4,9,0)
slots=(0,1,2,3,7)
X=(194,110,18,3,5)
M={tuple((p*a*i+p*p*b*j)%p**3 for a,b in zip(d0,d1)):(i,j)
   for i,j in product(range(p*p),range(p))}
assert len(M)==p**3
def physical(v,i=0,j=0):
    return tuple((a+p*p*b*i+p**3*c*j)%p**4 for a,b,c in zip(v,d0,d1))
def displacement(columns):
    # Keep one actual section for each mixed-radix sum.
    entries={(0,0):()}
    for i,j in columns:
        entries={((a+t*i)%p**2,(b+t*j)%p):ds+(t,)
                 for (a,b),ds in entries.items() for t in range(p)}
    return entries

def diagnosis():
    cols=((120,4),(120,4),(4,7),(116,5),(120,2))
    got=set(displacement(cols))
    # J+2I eliminates the last digit d. For each choice of a,b,c,
    # sweeping d fills an 11-point cyclic interval in the I coordinate.
    diagonal=[set() for _ in range(p)]
    for a,b,c in product(range(21),range(p),range(p)):
        h=(-a+4*b-5*c)%121
        diagonal[(2*a+4*b+6*c)%p].update((h-d)%121 for d in range(p))
    calc={(i,(k-2*i)%p) for k,vals in enumerate(diagonal) for i in vals}
    assert calc==got
    assert (36,0) not in got and (35,0) in got
    assert len(got)==1241
    print("ZERO7",len(got),[121-len(v) for v in diagonal],
          sha256(repr(sorted(set(product(range(121),range(11)))-got)).encode()).hexdigest(),flush=True)

diagnosis()
if args.diagnose_only:
    raise SystemExit(0)

jet={}
cover=set()
ledger=[]
local=[]
def load_jet():
    if not jet:
        code=source.read_text().split("entries=[literal_eval",1)[0]
        jet["__file__"]=str(source)
        exec(compile(code.replace("motion_text=sys.stdin.read()","motion_text=''"),str(source),"exec"),jet)

def inspect(s,q,ab,xy,c,L,U,G,tail,B,D,r,rawbox,original,evalvec,val,prod):
    x,y=xy
    assert x*y%p==0 and (any(L) if (x or y) else c==0 and not any(L))
    powers={1<<(6*j) for j in slots}
    assert all(e==0 or e in powers or v%p**3==0 for f in U for e,v in f.items())
    cols=[M[tuple(g.get(1<<(6*j),0)%p**3 for g in U)] for j in slots]
    if not (x or y):
        print("ZERO_SOURCE",s,q[:3],cols,flush=True)
        if s==6:
            assert cols==[(120,4),(120,4),(4,7),(116,5),(120,2)]
        return
    outside=[j for j in range(17) if j not in slots and L[j]]
    if outside:
        pivot=outside[0]
        image=displacement(cols)
    else:
        assert not L[17] and any(L)
        # Shared routine for a low-motion pivot. Preserve the constraint in DP.
        triples={(0,0,c):()}
        for j,(i,k) in zip(slots,cols):
            triples={((a+t*i)%p**2,(b+t*k)%p,(l+t*L[j])%p):ds+(t,)
                for (a,b,l),ds in triples.items() for t in range(p)}
        image={(a,b):ds for (a,b,l),ds in triples.items() if l==0}
    assert image
    def assemble(ds):
        t=[0]*18
        for j,d in zip(slots,ds):
            t[j]=d
        if outside:
            t[pivot]=-(c+sum(a*b for a,b in zip(L,t)))*pow(L[pivot],-1,p)%p
        t[17]=-8*val(G,t,5)[0]%p
        assert not any(val(G,t,5))
        a,raw,F=rawbox
        v=r.add(X,evalvec(U,t),p)
        f,node=raw(a,v,16)
        ff=original(node,p**16)
        assert tuple(ff)==F(node,p**16) and not any(g%p**15 for g in ff)
        delta=D.solve(r.negative(r.matvec(B.left,r.divide(f,p**15))))
        v=r.shift(v,B.right,delta,p**10)
        _,node=raw(a,v,16)
        assert tuple(original(node,p**16))==F(node,p**16)==(0,)*33
        return v,node
    ij=min(image)
    v,node=assemble(image[ij])
    base=tuple((a+p*f.get(0,0))%p**4 for a,f in zip(X,U))
    assert physical(v)==physical(base,*ij)
    reached={physical(base,*k) for k in image}
    assert len(reached)==len(image)
    check=ordinary_coefficients(v,x,y)
    assert check[0],(s,q[:3],x,y,check)
    local.append((q[:3],ab,(x,y),v,reached,check[1]))
    def raw_control(v):
        f,coords,ff=jet["out"](v,True)
        assert not any(t%p**16 for t in ff)
        jj=list(zip(*(tuple((a-b)%p**17//p**16 for a,b in zip(original(
            coords[:i]+(coords[i]+p**16,)+coords[i+1:],p**17),ff)) for i in range(32))))
        aa=[row+(u//p**16,) for row,u in zip(jj,ff)]
        assert (r.Frame(jj,32).rank,r.Frame(aa,33).rank)==(27,28)
        return [(i,k//p**16) for i,k in enumerate(ff) if k],sha256(repr(coords).encode()).hexdigest()
    sentinel=raw_control(v) if len(local)==1 else None
    print("ORDINARY",s,q[:3],(x,y),len(image),check[1],
          (v,sentinel) if sentinel else "",flush=True)

def ordinary_coefficients(v,x,y):
    load_jet()
    polyadd,polymul,comp=(jet[n] for n in ("polyadd","polymul","comp"))
    m=p**17
    def units(n):
        return [tuple(int(i==j) for i in range(n)) for j in range(n)]
    E,P=units(7),units(5)
    Z=(0,)*5
    O=(0,)*7
    I,J,a,b,c=({e:1} for e in P)
    z4=polyadd((6,I),(10,J),mod=p)
    z0=polyadd((-1,a),(6,b),(3,c),(-2,z4),mod=p)
    normal=[I,J,z0,a,b,c,z4]
    g=polyadd((7,I),(5,J),(1,a),(1,b),(2,c),mod=p)
    gg=polymul(g,g,p)
    subs=[{O:(t-w)//p,E[0]:p*u,E[1]:p*p*r,E[j+2]:p**3}
          for j,(t,w,u,r) in enumerate(zip(v,X,d0,d1))]
    C=jet["C"]
    Q=[comp({e:c[j] for e,c in C.items() if c[j]},subs,m) for j in range(6)]
    rows=[Q[0],polyadd((1,Q[1]),(-6*p,Q[0]),mod=m),Q[2],
          polyadd((1,Q[3]),(-7*p,Q[2]),mod=m)]
    def divide(f,w):
        assert all(c%p**w==0 for c in f.values()),(v,w,f)
        return {e:c//p**w%p for e,c in f.items() if c//p**w%p}
    R=[divide(f,w) for f,w in zip(rows,(9,11,14,16))]
    H=[{u:n%p for u,n in zip(E,t) if n}
       for t in ((0,0,5,5,3,7,10),(2,7,6,6,8,4,8))]
    assert R[:2]==H,(v,R[:2])
    got=[comp(f,normal,p) for f in R[2:]]
    expect=[polyadd((4,gg),(8*x+6*y,g),mod=p),
            polyadd((6,gg),(9*x+3*y,g),(2*x*x+10*y*y,{Z:1}),mod=p)]
    if got!=expect:
        # The physical scalar can acquire a chart-dependent shift or scaling.
        # Recover the affine scalar in coefficient space using the unit a slope.
        for s,k in product(range(1,p),range(p)):
            h=polyadd((s,g),(k,{Z:1}),mod=p)
            hh=polymul(h,h,p)
            alt=[polyadd((4,hh),(8*x+6*y,h),mod=p),
                 polyadd((6,hh),(9*x+3*y,h),(2*x*x+10*y*y,{Z:1}),mod=p)]
            if got==alt:
                return True,(s,k)
        return False,got
    assert all(c%p**16==0 for f in Q[4:] for c in f.values())
    return True,(1,0)

def ordinary_finish(s,r,top16,new15,old14,factors):
    assert len(old14)==len(new15)==121 and len({ab for _,_,ab in new15})==121
    expected={ab for _,c,ab in new15 if not c}
    assert expected=={ab for ab in product(range(p),repeat=2) if not all(factors(*ab))}
    assert len(top16)==21 and {ab for _,ab,*_ in top16}==expected
    assert len(local)==20
    keys=set().union(*(b[4] for b in local))
    # Intersections are decided in the literal coordinates, including incomplete images.
    mult=Counter(k for _,_,_,_,ks,_ in local for k in ks)
    assert set(mult)==keys
    print("OVERLAP",s,len(cover&keys),flush=True)
    cover.update(keys)
    print("CHART",s,len(keys),dict(sorted(Counter(mult.values()).items())),
          sha256(repr(sorted(keys)).encode()).hexdigest(),r.digest(top16),flush=True)
    ledger.append((s,len(keys),sha256(repr(sorted(keys)).encode()).hexdigest()))
    local.clear()

def atlas(s,X,A):
    assert all(coeff%p==0 for f in A for e,coeff in f.items() if e)
    key=tuple((x+p*f.get(0,0))%p**2 for x,f in zip(X,A))
    if s in atlas_keys:
        assert atlas_keys[s]==key
        return
    assert key not in atlas_keys.values()
    atlas_keys[s]=key
    print("ATLAS",s,key,flush=True)
    if set(atlas_keys)==set(args.charts):
        print("ATLAS_SHA",sha256(repr(sorted(atlas_keys.items())).encode()).hexdigest(),flush=True)
        raise SystemExit(0)

atlas_keys={}
sys.argv=[str(motion),*map(str,args.charts)]
code=motion.read_text()
start=code.index('z=z.replace("    top16.append("')
stop=code.index('tag=\'def advance',start)
code=code[:start]+'''z=z.replace("    top16.append(", """    inspect(active,q,ab,(x,y),c,L,U,G,tail,B,D,r,rawbox,original,evalvec,val,prod)
    top16.append(""")
z=cut(z,"def check16(a,raw,F):","\\nexec(s)",r\'''def check16(a,raw,F):
    ordinary_finish(active,r,top16,new15,old14,factors)
    done.append(active)
    top16.clear();old14.clear();new15.clear()
    if set(done)==chosen:
        done_report()
        raise SystemExit(0)
\''')
'''+code[stop:]
code=code.replace("    if labels(q0)!=wanted:return","    pass")
start=code.index('s=s.replace("    assert n*w==p**33')
stop=code.index('old=s0',start)
code=code[:start]+code[stop:]
code=code.replace("chosen=charts,anchors=anchors","chosen=charts,anchors=anchors,inspect=inspect,ordinary_finish=ordinary_finish,done_report=done_report")
if args.atlas_only:
    old='if begin(q0,P): fourteenth(Q,X,V,B,D,H,A,shifted,q,N1,chi,raw,F,a,ctl,ev)'
    new='if begin(q0,P): atlas(active,X,A)'
    # This replacement acts on the inner frozen launcher, before it is compiled.
    needle='s0=s'
    assert code.count(needle)==1
    code=code.replace(needle, needle+'\nassert s.count('+repr(old)+')==1\ns=s.replace('
                      +repr(old)+','+repr(new)+')')
    code=code.replace('done_report=done_report)','done_report=done_report,atlas=atlas)')
def done_report():
    print("UNION",len(cover),sha256(repr(sorted(cover)).encode()).hexdigest(),sorted(ledger),flush=True)
exec(compile(code,str(motion),"exec"),{"__file__":str(motion),"inspect":inspect,
     "ordinary_finish":ordinary_finish,"done_report":done_report,"atlas":atlas})
