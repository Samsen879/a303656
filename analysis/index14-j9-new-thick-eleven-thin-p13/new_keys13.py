import sys
from collections import Counter
from hashlib import sha256
from pathlib import Path

D = Path(sys.argv[1]).resolve()
thick = len(sys.argv)>2 and sys.argv[2]=="thick"
keys = {(0,5,4,0,9)} if thick else {
    (i,-i%11,(3-4*i)%11,(5-3*i)%11,5) for i in range(11)
}
b = (D/"thirteenth.py").read_bytes()
assert sha256(b).hexdigest() == (
    "f80d1282da8164e0d910abbdc9f848d76318236eef9ae2f8edab30407a6e8916")
s = b.decode().split("\nh12,h13=",1)[0]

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
patch('    n=0\n    for q,N1,*_ in blocks(gate,d,P,m):\n        n+=p**len(N1)\n        if "+" not in ctl:',
      '    parts=list(blocks(gate,d,P,m))\n    record(q0,X,P,parts,B,D,H,d,a)\n'
      '    n=0\n    for q,N1,*_ in parts:\n        n+=p**len(N1)\n        if "+" not in ctl:')
patch('    print("controls",g,{k:ctl[k] for k in "+-"},ctl["stats"],flush=True)',
      '    pass')

new13rows, visited, totals = [], [], {}
affine, nonlinear = Counter(), Counter()
leaf15 = {}
active = None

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
    if thick or active==(0,0,3,5,5):
        for sgn in "+-":
            if sgn not in ctl:
                continue
            v=ctl[sgn]
            x=v[-1]
            f=F(x,p**13)
            assert len(f)==33 and not any(t%p**12 for t in f)
            print("RAW",active,sgn,v[:-1],r.digest(x),
                  [(j,t//p**12) for j,t in enumerate(f) if t],x,flush=True)

def record(q0,X,P,parts,B,D,H,d,a):
    frame=sys._getframe(1)
    section=frame.f_locals
    path=[q0]
    for name,var in (("twelfth","q0"),("eleventh","q0"),
                     ("tenth","w"),("nextblock","z"),("zero8","v")):
        frame=frame.f_back
        assert frame.f_code.co_name==name
        if name=="zero8":
            path.append(frame.f_locals["w"])
        path.append(frame.f_locals[var])
    assert tuple(x%11 for x in path[-1])==active
    ad=(X,tuple(reversed(path)))
    rank=(B.rank,D.rank,H.rank)
    dmax=max(map(sum,P),default=-1)
    sizes=Counter(len(L) for _,L,*_ in parts)
    w=p**(25-3*rank[0]-2*rank[1]-rank[2])
    h=r.digest(tuple(sorted(P.items())))
    new13rows.append((ad,rank,d,dmax,tuple(sorted(sizes.items())),w,h))
    if dmax==1:
        c=P.get((0,)*d,(0,)*len(H.left))
        A=r.Frame(r.jacobian(P,(0,)*d,len(c)),d)
        assert (A.solve(r.negative(c)) is None)==(not parts)
        z=tuple(P.get(r.unit(d,j),(0,)*len(c))[1] for j in range(d))
        affine[(A.rank,c[1] if not any(z) else None)]+=1
    if parts:
        nonlinear.update((t[3],t[4]) for t in parts)
        print("LIVE",active,ad,tuple(sorted(sizes.items())),h,flush=True)
    if thick:
        return

    U,z,V,chi,ev=[section[n] for n in ("A","shifted","V","chi","ev")]
    Q0=ev(U,p**9)
    F0=unpack(divide(Q0,p**8),d)
    Z={tuple(c) for e,c in F0.items() if sum(e)}
    ans=[]
    for j in range(H.n):
        e=tuple({0:1} if j==i else {} for i in range(H.n))
        zz=z[:chi]+plus(z[chi:],e,p**4)
        W=plus(plus(U,substitute(V,zz),1),substitute(V,z),-1)
        R=divide(tuple(add(f,g,-1,p**9)
                       for f,g in zip(ev(W,p**9),Q0)),p**8)
        Z.update(unpack(R,d).values())
        ans.append(R[1])
    for j in B.pivots:
        e=tuple({0:1} if i==j else {} for i in range(B.n))
        R=divide(tuple(add(f,g,-1,p**9)
                       for f,g in zip(ev(plus(U,e,p**7),p**9),Q0)),p**8)
        Z.update(unpack(R,d).values())
    assert D.rank==0
    leaf15[active]=(Z,F0.get((0,)*d,(0,)*6))
    assert ans==[{0:1},{0:1},{0:2},{0:10}]
    if active==(0,0,3,5,5):
        u=(0,)*d
        for y,c in ((section["get"](u),8),
                    (section["move"](u,r.unit(H.n,0)),9)):
            _,x=section["raw"](a,y,12)
            f=section["F"](x,p**13)
            assert not any(t%p**12 for t in f)
            assert (f[15]//p**12,f[29]//p**12)==(c,8)
            for j in range(32):
                g=section["F"](r.add(x,r.unit(32,j),p**12),p**13)
                assert g[15]==f[15] and g[29]==f[29]
            print("SHIFT15",y,c,r.digest(x),x,flush=True)

sys.argv=["thirteenth.py",*[str(D/f) for f in (
    "twelfth.py rankzero_sixth.py rankzero_seventh.py eighth.py ninth.py "
    "tenth.py eleventh.py base205").split()]]
exec(s)

assert len(visited)==len(totals)==len(keys) and set(totals)==keys
assert len(new13rows)==len({t[0] for t in new13rows})
for key,(v,n12,n13) in sorted(totals.items()):
    R=[t for t in new13rows if tuple(x%p for x in t[0][1][0])==key]
    dist=Counter(t[1:6] for t in R)
    assert n13==sum(w*sum(p**k*c for k,c in sizes)
                    for _,_,_,_,sizes,w,_ in R)
    assert n12==(21*p**33 if thick else p**30)
    assert sum(w*p**(d+sum(rank)-5) for _,rank,d,_,_,w,_ in R)==n12
    if thick:
        assert len(R)==1221 and n13==21*p**36
    else:
        assert len(R)==1 and n13==0 and R[0][1:5]==((1,0,1),12,2,())
    print("TOTAL",key,v,len(R),sum(bool(t[4]) for t in R),
          n12,n13,r.digest(sorted(R)),flush=True)
    for x,n in sorted(dist.items()):
        print("CLASS",x,n,flush=True)

h=r.digest(sorted(new13rows))
if thick:
    assert h=="ae720374f5ba9c0a63cb3a6e73e0d59e7ece67e9126b86ab7c388ef8caf31345"
else:
    e=r.unit(6,3)
    assert set(leaf15)==keys
    for Z,C in leaf15.values():
        assert all(r.dot(e,z)%p==0 for z in Z)
        assert r.dot(e,C)%p==8
    assert h=="943353d068a686b591b97edb8e38e7bf289f762389eb915645848ac04fbbfb19"
    print("LAW",e,8)
print("AFFINE",affine,"NONLINEAR",nonlinear)
print("LEDGER",len(new13rows),h)

