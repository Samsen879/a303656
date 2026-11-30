import sys
from collections import Counter
from hashlib import sha256
from pathlib import Path

D=Path(sys.argv[1]).resolve()
typ=int(sys.argv[2])
assert typ in (5,9)
universe=set(range(11))-{8 if typ==5 else 0}
wanted=set(map(int,sys.argv[3].split(","))) if len(sys.argv)>3 else universe
assert wanted and wanted<=universe
c0={5:7,9:5}[typ]
keys={(i,(c0-i)%11,(3*c0-4*i+2*typ+4)%11,(7-3*i-2*c0+4*typ)%11,typ)
      for i in wanted}
b=(D/"thirteenth.py").read_bytes()
assert sha256(b).hexdigest()==(
    "f80d1282da8164e0d910abbdc9f848d76318236eef9ae2f8edab30407a6e8916")
s=b.decode().split("\nh12,h13=",1)[0]

def patch(a,b):
    global s
    assert s.count(a)==1,a
    s=s.replace(a,b)

patch('groups=(2,) if mode=="--probe14" else (1,) if mode=="--thin" else (1,0)',
      'groups=(2,)')
patch('    for j in (range(1) if mode=="--probe14" else range(p)):',
      '    for j in (9,):')
patch('                    zero8(Q,B,v1,raw,F,a,ctl,H2,units,checked8)',
      '                    if tuple(t%p for t in v1) in keys: visit(Q,B,v1,raw,F,a,ctl,H2,units,checked8)')
patch('    n=0\n    for q,N1,*_ in blocks(gate,d,P,m):\n'
      '        n+=p**len(N1)\n        if "+" not in ctl:',
      '    parts=list(blocks(gate,d,P,m))\n    record(q0,X,P,parts,B,D,H,d,a)\n'
      '    n=0\n    for q,N1,*_ in parts:\n'
      '        n+=p**len(N1)\n        if "+" not in ctl:')
patch('    print("controls",g,{k:ctl[k] for k in "+-"},ctl["stats"],flush=True)',
      '    pass')

new13rows,visited,totals=[],[],{}
key_affine,key_nonlin,live_lineage={},{},{}
active=None

def visit(Q,B,v1,raw,F,a,ctl,H2,units,checked8):
    global active
    assert a==(1,47,9,0)
    active=tuple(t%p for t in v1)
    visited.append(tuple(v1))
    old12,old13=ctl["n12"],ctl["n13"]
    ctl.pop("+",None)
    ctl.pop("-",None)
    zero8(Q,B,v1,raw,F,a,ctl,H2,units,checked8)
    totals[active]=(tuple(v1),ctl["n12"]-old12,ctl["n13"]-old13)
    if active[0]==min(wanted):
        for sgn in "+-":
            v=ctl[sgn]
            x=v[-1]
            f=F(x,p**13)
            assert len(f)==33 and not any(t%p**12 for t in f)
            q,m=p**12,p**13
            cols=[tuple((z-u)%m//q for z,u in
                        zip(F(r.add(x,r.unit(32,j),q),m),f))
                  for j in range(32)]
            J=list(zip(*cols))
            assert r.Frame(J,32).rank==27
            assert r.Frame([row+(z//q,) for row,z in zip(J,f)],33).rank==(
                27 if sgn=="+" else 28)
            print("RAW",active,sgn,v[:-1],r.digest(x),
                  [(j,t//q) for j,t in enumerate(f) if t],x,flush=True)

def record(q0,X,P,parts,B,D,H,d,a):
    f=sys._getframe(1)
    path=[q0]
    for name,var in (("twelfth","q0"),("eleventh","q0"),
                     ("tenth","w"),("nextblock","z"),("zero8","v")):
        f=f.f_back
        assert f.f_code.co_name==name
        if name=="zero8":
            path.append(f.f_locals["w"])
        path.append(f.f_locals[var])
    assert tuple(x%11 for x in path[-1])==active
    ad=(X,tuple(reversed(path)))
    rank=(B.rank,D.rank,H.rank)
    deg=max(map(sum,P),default=-1)
    sizes=Counter(len(L) for _,L,*_ in parts)
    w=p**(25-3*rank[0]-2*rank[1]-rank[2])
    h=r.digest(tuple(sorted(P.items())))
    new13rows.append((ad,rank,d,deg,tuple(sorted(sizes.items())),w,h))
    if deg==1:
        c=P.get((0,)*d,(0,)*len(H.left))
        A=r.Frame(r.jacobian(P,(0,)*d,len(c)),d)
        assert (A.solve(r.negative(c)) is None)==(not parts)
        z=tuple(P.get(r.unit(d,j),(0,)*len(c))[1] for j in range(d))
        ai=(A.rank,c[1] if not any(z) else None)
        key_affine.setdefault(active,Counter())[ai]+=1
    if parts:
        key_nonlin.setdefault(active,Counter()).update((t[3],t[4]) for t in parts)
        live_lineage.setdefault(active,Counter())[ad[1][:-1]]+=1
    if len(new13rows)%200==0:
        print("PROGRESS",active,len(new13rows),flush=True)

sys.argv=["thirteenth.py",*[str(D/f) for f in (
    "twelfth.py rankzero_sixth.py rankzero_seventh.py eighth.py ninth.py "
    "tenth.py eleventh.py base205").split()]]
exec(s)

assert len(visited)==len(totals)==len(keys) and set(totals)==keys
assert len(new13rows)==len({t[0] for t in new13rows})
summary=[]
for key,(v,n12,n13) in sorted(totals.items()):
    R=[t for t in new13rows if tuple(x%p for x in t[0][1][0])==key]
    dist=Counter(t[1:6] for t in R)
    assert n13==sum(w*sum(p**j*c for j,c in sizes)
                    for _,_,_,_,sizes,w,_ in R)
    assert n12==(21 if typ==9 else 1)*p**33
    assert sum(w*p**(d+sum(rank)-5) for _,rank,d,_,_,w,_ in R)==n12
    nlive=sum(bool(t[4]) for t in R)
    summary.append((key,(len(R),nlive,n12,n13),sorted(dist.items())))
    print("TOTAL",key,v,len(R),nlive,n12,n13,r.digest(sorted(R)),flush=True)
    for x,n in sorted(dist.items()):
        print("CLASS",key,x,n,flush=True)
    print("STRUCT",key,key_affine.get(key),key_nonlin.get(key),
          Counter(live_lineage.get(key,{}).values()),flush=True)

h=r.digest(summary)
if wanted==universe:
    assert h=={
        5:"4d9260c1d0a5d1779c9a2f68313668022c69a6de776c0235cb1e108f0d7e45ab",
        9:"2e503640917bfac687171c10518f261447249abcdd1dacbc00b6ce04e0920cd0",
    }[typ]
print("PARTITION",len(summary),h)
print("LEDGER",len(new13rows),r.digest(sorted(new13rows)))

