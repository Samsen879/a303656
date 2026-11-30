import sys
from hashlib import sha256
from pathlib import Path

if len(sys.argv)!=7:
    raise SystemExit("usage: replay9_p20.py p19.py p18.py p17.py p16.py p15.py evidence771")
b=Path(sys.argv[1]).read_bytes()
assert sha256(b).hexdigest()=="6e0048eb31d964fdd8fd31aca884bfc4f1339f9e799caf1d0000c08909e470b6"
s=b.decode()

def patch(a,b):
    global s
    assert s.count(a)==1,a
    s=s.replace(a,b)

for a,b in [
    ("'\"MOD = p**13\"','\"MOD = p**15\"'","'\"MOD = p**13\"','\"MOD = p**16\"'"),
    ("((1,)+(2,)*5,18)","((1,)+(2,)*5,19)"),
    ("raw(line(e[0]),e[1:],19)","raw(line(e[0]),e[1:],20)"),
    ("t%p**19 for t in h","t%p**20 for t in h"),
    ("len(C)==8008","len(C)==10010"),
    ("'t%p**15 for t in c'","'t%p**16 for t in c'"),
    ("'t%p**15 for t in f'","'t%p**16 for t in f'"),
    ("'items())%p**15'","'items())%p**16'"),
    ("'\"%p**15 for j\"'","'\"%p**16 for j\"'"),
    ("raw(a,y,19)[0]","raw(a,y,20)[0]"),
    ("'\"f,x = raw(a,v,19)\"'","'\"f,x = raw(a,v,20)\"'"),
    (" for lam in range(1,p):"," for lam in (4,7):"),
    (" assert r.digest(rows)=='871990a2dcae546c7fa7a008a26e4c9737775b2e5f54bdda80346039ff8697f3'"," assert len(rows)==2"),
    (" print('ROWS18',r.digest(rows),10*p**43)"," finish20(r)"),
    (" if lam==10:\n    print('DENSE DIGEST',r.digest(rec19),flush=True)"," step20(lam,G,H28,V,Y,ZZ,B,D,chi,ev)"),
]:
    patch(a,b)

ledger20=[]

def step20(lam,P,H,V,U,zz,B,D,chi,ev):
    p=11
    m=p**16
    def enc(e):
        return sum(t<<(6*j) for j,t in enumerate(e))
    def addv(a,b,c=1):
        return tuple(add(x,y,c,m) for x,y in zip(a,b))
    def W(f):
        return proj(proj(f,B.left,m),D.left,m)

    f28=r.unit(24,8)
    unit=r.unit(24,23)
    slope=H[f28]
    assert slope=={4:10,7:1}[lam]
    assert all(not e[8] or e==f28 for e in H)
    assert P[unit]==(7,0,0,0,0)
    assert all((not e[-1] or e==unit) and not any(c[2:]) for e,c in P.items())
    T=[{} for _ in range(24)]
    for j,i in enumerate(i for i in range(23) if i!=8):
        T[i]={1<<(6*j):1}
    def section(f,k):
        return {e:k*t%p for e,t in substitute((f,),tuple(T))[0].items() if t%p}
    T[8]=section({enc(e):t for e,t in H.items() if e!=f28},-pow(slope,-1,p))
    T[23]=section({enc(e):c[0] for e,c in P.items() if not e[-1] and c[0]},-8)
    assert not section({enc(e):c for e,c in H.items()},1)
    assert not section({enc(e):c[0] for e,c in P.items() if c[0]},1)

    Z=substitute(zz,tuple(T))
    eta=tuple({1<<(6*(22+j)):1} for j in range(4))
    ZZ=Z[:chi]+plus(Z[chi:],eta,p**10)
    Y=addv(substitute(U,tuple(T)),addv(substitute(V,ZZ),substitute(V,Z),-1))
    c=solve(divide(proj(ev(Y,p**15),B.left,p**15),p**14),D)
    Y=plus(Y,proj(c,list(zip(*B.right))),p**12)
    hi=ev(Y,m)
    P20=unpack(proj(divide(proj(hi,B.left,m),p**15),D.left,p),26)
    print("D20",lam,len(P20),[(len(g),g.get(0,0)//p**15) for g in hi],flush=True)
    assert hi[3:]==({0:2*p**15},{},{})
    print("TERMINAL20",lam,[sorted(g.items())[:16] for g in hi[3:]],flush=True)
    for j in range(4):
        e=tuple({0:1} if i==j else {} for i in range(4))
        z=ZZ[:chi]+plus(ZZ[chi:],e,p**11)
        dy=addv(substitute(V,z),substitute(V,ZZ),-1)
        assert all(t%p**12==0 for f in dy for t in f.values())
        delta=addv(ev(addv(Y,dy),m),hi,-1)
        assert not any(W(delta)) and not any(delta[3:])
    for j in D.pivots:
        e=tuple({0:t} if t else {} for t in B.right[j])
        delta=addv(ev(plus(Y,e,p**13),m),hi,-1)
        assert proj(divide(proj(delta,B.left,m),p**15),D.ops,p)==({0:1},)
        assert not any(W(delta)) and not any(delta[3:])

    t=(0,)*26
    v=r.add((41,32,3,0,5),evalvec(Y,t),p)
    f,x=raw((1,47,9,0),v,20)
    a=F(x,p**20)
    assert len(a)==33 and not any(t%p**19 for t in a)
    assert f==tuple(p**4*t for t in evalvec(hi,t))
    assert r.matvec(D.left,r.matvec(B.left,r.divide(f,p**19)))==val(P20,t,5)
    print("RAW20",lam,v,r.digest(x),[(i,t//p**19) for i,t in enumerate(a) if t],x,flush=True)
    ledger20.append((lam,tuple(sorted(P20.items())),tuple(tuple(sorted(g.items())) for g in hi[3:])))

def finish20(r):
    assert [t[0] for t in ledger20]==[4,7]
    assert r.digest(ledger20)=="ca0dda47a3a04786c3818189e51cf82a2fea4c9cccb17b558494acb1bc4e736b"
    print("ROWS20",r.digest(ledger20),flush=True)

sys.argv=sys.argv[1:]
exec(s)
