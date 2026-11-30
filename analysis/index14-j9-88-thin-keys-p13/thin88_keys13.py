import sys
from collections import Counter
from hashlib import sha256
from pathlib import Path

D = Path(sys.argv[1]).resolve()
want = {1:10, 2:2, 3:10, 5:10, 6:3, 8:2, 9:8, 10:6}
groups = set(map(int,sys.argv[2].split(","))) if len(sys.argv)>2 else set(want)
assert groups and groups <= set(want)
keys = {(i,(c-i)%11,(3+3*c-4*i)%11,(5-2*c-3*i)%11,5)
        for c in groups for i in range(11)}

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
patch('    n=0\n    for q,N1,*_ in blocks(gate,d,P,m):\n'
      '        n+=p**len(N1)\n        if "+" not in ctl:',
      '    parts=record(q0,X,P,B,D,H,d,a)\n'
      '    n=0\n    for q,N1,*_ in parts:\n'
      '        n+=p**len(N1)\n        if "+" not in ctl:')
patch('    print("controls",g,{k:ctl[k] for k in "+-"},ctl["stats"],flush=True)',
      '    pass')

seen,ledger = {},[]
active = None

def visit(Q,B,v1,raw,F,a,ctl,H2,units,checked8):
    global active
    assert a==(1,47,9,0)
    active=tuple(t%p for t in v1)
    assert active not in seen
    o12,o13=ctl["n12"],ctl["n13"]
    ctl.pop("+",None)
    ctl.pop("-",None)
    zero8(Q,B,v1,raw,F,a,ctl,H2,units,checked8)
    seen[active]=(tuple(v1),ctl["n12"]-o12,ctl["n13"]-o13)

def record(q0,X,P,B,D,H,d,a):
    section=sys._getframe(1).f_locals
    U,z,V,chi,ev=[section[n] for n in ("A","shifted","V","chi","ev")]
    assert (B.rank,D.rank,H.rank,d)==(1,0,1,12)
    assert all(sum((e>>(6*j))&63 for j in range(chi,chi+H.n))<=1
               for f in V for e in f)

    Q0=ev(U,p**9)
    bag=unpack(divide(Q0,p**8),d)
    C=bag.get((0,)*d,(0,)*6)
    Z={tuple(c) for e,c in bag.items() if sum(e)}

    def compare(W):
        diff=tuple(add(f,g,-1,p**9) for f,g in zip(ev(W,p**9),Q0))
        Z.update(unpack(divide(diff,p**8),d).values())

    for j in range(H.n):
        e=tuple({0:1} if j==i else {} for i in range(H.n))
        zz=z[:chi]+plus(z[chi:],e,p**4)
        delta=plus(substitute(V,zz),substitute(V,z),-1)
        assert all(c%p**5==0 for f in delta for c in f.values())
        compare(plus(U,delta,1))
    for j in B.pivots:
        e=tuple({0:1} if i==j else {} for i in range(B.n))
        compare(plus(U,e,p**7))

    c=sum(active[:2])%p
    assert all(v[3]%p==0 for v in Z) and C[3]==want[c]
    rk=r.Frame(sorted(Z),6).rank
    assert rk==3
    h=r.digest(tuple(sorted(P.items())))
    ledger.append((active,X,q0,tuple(C),tuple(sorted(Z)),h))
    print("ROW29",active,c,C[3],rk,h,flush=True)

    if active[0]==0:
        y=section["get"]((0,)*d)
        _,x=section["raw"](a,y,12)
        F=section["F"]
        m,q=p**13,p**12
        f=F(x,m)
        assert len(f)==33 and not any(v%q for v in f)
        assert f[29]//q==C[3]
        cols=[]
        for j in range(32):
            g=F(r.add(x,r.unit(32,j),q),m)
            assert g[29]==f[29]
            cols.append(tuple((u-v)%m//q for u,v in zip(g,f)))
        J=list(zip(*cols))
        assert r.Frame(J,32).rank==27
        assert r.Frame([row+(t//q,) for row,t in zip(J,f)],33).rank==28
        print("RAW29",active,y,r.digest(x),
              [(i,t//q) for i,t in enumerate(f) if t],x,flush=True)
    return []

sys.argv=["thirteenth.py",*[str(D/f) for f in (
    "twelfth.py rankzero_sixth.py rankzero_seventh.py eighth.py ninth.py "
    "tenth.py eleventh.py base205").split()]]
exec(s)
assert set(seen)==keys
assert {v[0] for v in ledger}==keys and len(ledger)==len(keys)
assert all((n12,n13)==(p**30,0) for _,n12,n13 in seen.values())
T={}
for k,X,q0,C,Z,h in ledger:
    T.setdefault(sum(k[:2])%p,Counter())[C[3]]+=1
for c in sorted(T):
    print("FAMILY",c,T[c])
h=r.digest(sorted(ledger))
if groups==set(want):
    assert h=="e97f30b940061047fd352c4a35d77c3ac8328d1b85fef431b96bb57a40dfdebb"
print("LEDGER",len(ledger),h,flush=True)

