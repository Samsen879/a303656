import sys
from hashlib import sha256
from pathlib import Path

if len(sys.argv) not in (5,6):
    raise SystemExit("family17.py family16.py replay9_p16.py replay9_p15.py evidence771 [s]")
parent=Path(sys.argv.pop(1)).read_bytes()
assert sha256(parent).hexdigest()=="beae55b6b964dcfced1e5f9278f90c7e6e3c15dfc03d73abc1b5402f05972ac5"
extra = """for a0,b0 in [
 ('"MOD = p**12"','"MOD = p**13"'),
 ('nodes((1,)+(2,)*5,15)','nodes((1,)+(2,)*5,16)'),
 ('raw(line(e[0]),e[1:],16)','raw(line(e[0]),e[1:],17)'),
 ('t%p**16 for t in h','t%p**17 for t in h'),
 ('len(C)==3432','len(C)==4719'),
 ('"range(1,8)"','"range(1,9)"'),
 ('t%p**12 for t in c','t%p**13 for t in c'),
 ('t%p**12 for t in f','t%p**13 for t in f'),
 ('items())%p**11','items())%p**13'),
 ('"%p**11 for j"','"%p**13 for j"'),
 ('raw(a,y,16)[0]','raw(a,y,17)[0]'),
]:
 assert a0 in s,a0
 s=s.replace(a0,b0)
"""
def lift_source(z):
    i=z.index('\n"""\nfor a,b in [')+4
    z=z[:i]+"\nupgrade += "+repr(extra)+z[i:]
    for a,b in (
        ('"f,x = raw(a,v,16)"','"f,x = raw(a,v,17)"'),
        ('\n    tail=ev(U,MOD)','\n    tail=ev(U,p**12)'),
        ('return plus(ev(U1,MOD),tail,-1)',
         'return tuple(add(f,g,-1,p**12) for f,g in zip(ev(U1,p**12),tail))'),
        ('return proj(proj(f,B.left,MOD),D.left,MOD)',
         'return proj(proj(f,B.left,p**12),D.left,p**12)'),
        ('    top16.append(', '    step17(q,ab,G,V,U,zz,B,D,chi,ev)\n    top16.append('),
    ):
        assert z.count(a)==1,a
        z=z.replace(a,b)
    return z

def enc(e):
    return sum(t<<(6*j) for j,t in enumerate(e))

def step17(q0,ab,P,V,U,moved,B,D,chi,ev):
    L=tuple(P.get(r.unit(18,i),(0,)*5)[1] for i in range(18))
    k=4 if any(L) else None
    free=[i for i in range(17) if i!=k]
    T=[None]*18
    for j,i in enumerate(free):
        T[i]={1<<(6*j):1}
    if k is not None:
        f=-pow(L[k],-1,p)
        T[k]={0:f*P.get((0,)*18,(0,)*5)[1]%p}
        T[k].update({1<<(6*j):f*L[i]%p for j,i in enumerate(free) if L[i]})
    T[-1]={}
    f={enc(e):-8*w[0]%p for e,w in P.items() if not e[-1] and w[0]}
    T[-1]={e:c%p for e,c in substitute((f,),tuple(T))[0].items() if c%p}
    U=substitute(U,tuple(T))
    base=substitute(moved,tuple(T))
    n=len(free)
    eta=tuple({1<<(6*(n+j)):1} for j in range(4))
    zz=base[:chi]+plus(base[chi:],eta,p**7)
    U=plus(plus(U,substitute(V,zz),1),substitute(V,base),-1)
    c=solve(divide(proj(ev(U,p**12),B.left,p**12),p**11),D)
    U=plus(U,proj(c,list(zip(*B.right))),p**9)
    tail=ev(U,MOD)

    def W(f):
        return proj(proj(f,B.left,MOD),D.left,MOD)
    def delta(U1):
        return plus(ev(U1,MOD),tail,-1)
    for j in range(4):
        e=tuple({0:1} if i==j else {} for i in range(4))
        zz1=zz[:chi]+plus(zz[chi:],e,p**8)
        U1=plus(plus(U,substitute(V,zz1),1),substitute(V,zz),-1)
        df=delta(U1)
        assert not any(W(df)) and not any(df[3:])
    for j in D.pivots:
        e=tuple({0:c} if c else {} for c in B.right[j])
        f=delta(plus(U,e,p**10))
        assert proj(divide(proj(f,B.left,MOD),p**12),D.ops,p)==({0:1},)
        assert not any(W(f)) and not any(f[3:])

    d=n+4
    G=unpack(proj(divide(proj(tail,B.left,MOD),p**12),D.left,p),d)
    E=r.unit(d,d-1)
    assert G[E]==(7,0,0,0,0)
    assert all(not e[-1] or e==E for e in G)

    a=(1,47,9,0)
    X=(41,32,3,0,5)
    def rawat(t):
        v=r.add(X,evalvec(U,t),p)
        f,x=raw(a,v,17)
        rows=F(x,p**17)
        assert len(rows)==33 and not any(q%p**16 for q in rows)
        assert f==tuple(p**4*q for q in evalvec(tail,t))
        assert r.matvec(D.left,r.matvec(B.left,r.divide(f,p**16)))==val(G,t,5)
        return v,f,x,rows

    R=tail[3:]
    assert all(e==0 for g in R for e in g)
    residues=tuple(g.get(0,0)//p**12 for g in R)
    l1,l2=factors(*ab)
    b1,b2=(6,7) if active==4 else (7,6)
    assert residues==((b1*l1*l1+b2*l2*l2)%p,0,0)
    count=0
    if not any(residues):
        assert not any(L) and d==21
        A0,C0=covectors()
        pair=[(h,k) for h in range(p) for k in range(p)
              if all((A0[i]*k+C0[i]*h)%p==G.get(r.unit(d,i),(0,)*5)[1]
                     for i in range(8))]
        assert len(pair)==1
        h,k=pair[0]
        form=lambda w,c:{0:c,**{1<<(6*j):t%p for j,t in enumerate(w) if t%p}}
        test=add(mul(form(A0,h),form(C0,k),p),{0:3},1,p)
        assert test=={enc(e):w[1] for e,w in G.items() if w[1]}
        assert any((A0[i]*C0[j]-A0[j]*C0[i])%p
                   for i in range(8) for j in range(8))
        assert tail[2]=={e:p**12*t for e,t in test.items()}
        print('INTERSECTION17',active,ab,(h,k),flush=True)
        count=10*p**18
        if active in (1,4):
            t0=next((i,j)+(0,)*(d-2) for i in range(p) for j in range(p)
                    if not val(G,(i,j)+(0,)*(d-2),5)[1])
            t=r.add(t0,E,-8*val(G,t0,5)[0]%p)
            v,f,x,_=rawat(t)
            c=D.solve(r.negative(r.matvec(B.left,r.divide(f,p**16))))
            v=r.shift(v,B.right,c,p**11)
            _,x=raw(a,v,17)
            assert len(F(x,p**17))==33 and not any(F(x,p**17))
            print("POS17",active,ab,v,r.digest(x),x,flush=True)

    if active in (1,4) and (not any(L) or not any(row[0]==active for row in ledger17)):
        v,_,x,rows=rawat((0,)*d)
        for j in range(32):
            assert F(r.add(x,r.unit(32,j),p**16),p**17)[29]==rows[29]
        print("RAW17",active,ab,v,r.digest(x),
              [(j,q//p**16) for j,q in enumerate(rows) if q],x,flush=True)
    ledger17.append((active,q0,ab,tuple(sorted(G.items())),
                     tuple(tuple(sorted(g.items())) for g in R)))
    summary17.append((active,q0,ab,residues,count*p**23))
    print("CARRY17",active,ab,residues,count,flush=True)

ledger17=[]
summary17=[]
def report17():
    batch=[v for v in summary17 if v[0]==active]
    assert len(batch)==len({(v[1],v[2]) for v in batch})==21
    print("CHART17",active,[(a,c) for _,_,a,_,c in batch if c],
          r.digest([v for v in ledger17 if v[0]==active]),flush=True)
    if len(summary17)==21*len(selected):
        assert {v[0] for v in summary17}==selected
        normalized=sorted((s,a,b,F[0],n) for s,_,(a,b),F,n in summary17)
        if len(selected)==11:
            assert sum(v[-1] for v in normalized)==110*p**41
            assert r.digest(normalized)=="7ec375b19c724e2e6fdc6713dce3ec91d6c0b8734054993e2c397ff102fab0fd"
        print("LEDGER17",r.digest(ledger17),r.digest(normalized),flush=True)

s16=parent.decode()
tag='i=z.index("    if ab==(6,2):")'
assert s16.count(tag)==1
s16=s16.replace(tag,'z=lift_source(z)\n'+tag)
tag='    assert len(top16)==len('
assert s16.count(tag)==1
s16=s16.replace(tag,'    report17()\n'+tag)
exec(s16)
