import sys
from collections import Counter
from hashlib import sha256
from pathlib import Path

i,p14,p15,raw,stack=sys.argv[1:]
i=int(i)
K,X,old,scan,last={
 0:((0,7,2,2,5),(143,84,13,2,5),
    "311ce20585802246662d972585b44b7341093fc3ce03a867909dbf7e83d5a315",
    "487b94538c10305a4a4c6a17d58fbd1427d2a598871a694296c870f5672dc2ad",
    "86b43c1dc07ba4b6a498a0c0ee5565fff53f878ca51e336376ee08bd398296a3"),
 1:((1,6,9,10,5),(551,292,53,10,5),
    "7e02e2fa4cebfed496ee41f6a351ac3e957cc10097a17c506c6d29f400859bd3",
    "4bca6df901d543f251947aab591434a7182867c0c2d9d2bfe146e85455b88599",
    "9df1f85b692a1da58d68168089af4b5f4a5bb621eb0d0a38e1f5f2ce515200fd"),
}[i]

def get(path,digest):
    b=Path(path).read_bytes()
    assert sha256(b).hexdigest()==digest
    return b.decode()

s=get(p14,"6fe19fd0b064737ac4b964a9fad4cd57258fe72e5c953629502ae778fa0a646a")
lift=get(p15,"527fcfdf4bcc02af6217796b02aac1dae1c6be6b40f41912cb08e7ce2f727b20")
ra={}
exec(get(raw,"16c33012c0756236231357730ef28d523c554a356379e37cf6dbd5e7c0ac6c05")
     .split("from hashlib import sha256")[0],ra)
original=ra["original"]

def native(r,F,x,pos):
    x=tuple(x)
    p=11
    m=p**15
    ff=original(x,m)
    assert len(ff)==33 and tuple(ff)==tuple(F(x,m))
    assert not any(t%p**14 for t in ff) and bool(any(ff))!=pos
    J=list(zip(*(tuple((b-a)%m//p**14 for a,b in zip(ff,
          original(r.add(x,r.unit(32,j),p**14),m)))
          for j in range(32))))
    aug=[u+(t//p**14,) for u,t in zip(J,ff)]
    rk=r.Frame(J,32).rank,r.Frame(aug,33).rank
    assert rk==(27,27 if pos else 28)
    return [(j,t//p**14) for j,t in enumerate(ff) if t],x,rk

s=s.replace("(8,10,3,0,5)",str(K)).replace("(41,32,3,0,5)",str(X))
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
            '    meta[h]=(anc,q0)\n    if False:')
s="\n".join(t for t in s.split("\n") if not t.startswith(
    "assert r.digest(sorted(led13))"))
s=s[:s.index("\nfound = {v[0] for v in led14}\n")]

fast=r'''    m=p**11
    eta2=tuple({1<<(6*(d+4+j)):1} for j in range(4))
    z=zz[:chi]+plus(zz[chi:],eta2,p**5)
    Y=plus(plus(U,substitute(V,z),1),substitute(V,zz),-1)
    def pivot(f,m):
        return proj(proj(f,B.left,m),D.ops,m)
    y0=ev(Y,p**10)
    t=[{} for _ in range(D.n)]
    for j,g in zip(D.pivots,divide(pivot(y0,p**10),p**9)):
        e=tuple({0:c} if c else {} for c in B.right[j])
        df=plus(ev(plus(Y,e,p**7),p**10),y0,-1)
        assert divide(pivot(df,p**10),p**9)==({0:1},)
        t[j]={e:-c%p for e,c in g.items() if c%p}
    S=plus(Y,proj(t,list(zip(*B.right))),p**7)
    assert not any(pivot(ev(S,p**10),p**10))

    terms=dict(zip(ev.__code__.co_freevars,
                   (c.cell_contents for c in ev.__closure__)))["terms"]
    def row(U):
        F={}
        for E,c,_ in terms:
            t=c[3]%m
            if t:
                k=p**next(j for j in range(11) if t%p**(j+1))
                f={0:1}
                for j in E:f=mul(f,U[j],m//k)
                F=add(F,f,t,m)
        return F
    R=row(S)
    for j in D.pivots:
        e=tuple({0:c} if c else {} for c in B.right[j])
        assert row(plus(S,e,p**8))==R
    for j in range(4):
        ee=tuple({0:1} if i==j else {} for i in range(4))
        z1=z[:chi]+plus(z[chi:],ee,p**6)
        delta=plus(substitute(V,z1),substitute(V,z),-1)
        assert all(c%p**7==0 for f in delta for c in f.values())
        assert row(plus(S,delta,1))==R

    assert all(c%p**10==0 for c in R.values())
    assert not any(e>>(6*d) for e in R)
    et=tuple(1<<(6*j) for j in range(d,d+4))
    assert all(not any(e>>(6*d) and (e not in et or c%p**9)
                       for e,c in f.items()) for f in PP)
    ell=tuple(PP[0].get(e,0)//p**9 for e in et)
    assert any(ell) and not any(PP[2:]) and not any(e>>(6*d) for e in PP[1])
    M=[r.matvec(list(zip(*B.left)),w) for w in D.left]
    assert r.Frame(list(zip(*M)),len(M)).solve(r.unit(6,3)) is not None

    [N]={tuple(x[1]) for x in parts}
    Q=[q for q,*_ in parts]
    n=len(N)
    qbase=Q[0]
    ids=[j for j in range(d) if any(q[j]!=qbase[j] for q in Q)]
    W=tuple(r.unit(d,j) for j in ids)
    sh=6*n
    mask=(1<<sh)-1
    factors=[]
    for f,mod in zip(restrict((PP[1],R),qbase,N+W),(p**10,m)):
        f={e:c%mod for e,c in f.items() if c%mod}
        a0={e>>sh:c for e,c in f.items() if not e&mask}
        a1={e:c for e,c in f.items() if e&mask}
        assert all(e in {1<<(6*j) for j in range(n)} for e in a1)
        factors.append((a0,a1))
    (C0,C1),(R0,R1)=factors
    assert all(c%p**9==0 for c in C1.values())
    assert all(c%p**10==0 for c in R1.values())
    csl,rsl=(tuple(f.get(1<<(6*j),0)//p**k for j in range(n))
             for f,k in ((C1,9),(R1,10)))
    k=ratio=0
    if any(csl):
        k=next(j for j,c in enumerate(csl) if c)
        ratio=rsl[k]*pow(csl[k],-1,p)%p
    assert all((a-ratio*b)%p==0 for a,b in zip(rsl,csl))
    def val0(f,q,m):
        return sum(c*prod(pow(t,(e>>(6*j))&63,m)
                          for j,t in enumerate(q))
                   for e,c in f.items())%m
    rec=[]
    for q in Q:
        delta=tuple(q[j]-qbase[j] for j in ids)
        c0=val0(C0,delta,p**10)
        assert c0%p**9==0
        c0//=p**9
        if c0 and not any(csl):continue
        r0=val0(R0,delta,m)
        assert r0%p**10==0
        c=(r0//p**10-ratio*c0)%p
        rec.append((q,c))
        if not c or (c,len(parts)) in raw15ctl:continue
        w=[0]*n
        if any(csl):w[k]=-c0*pow(csl[k],-1,p)%p
        u=r.shift(q,N,w)+(0,)*8
        g=tuple(val0(f,u,p**10) for f in PP)
        assert all(f%p**9==0 for f in g) and not any(g[1:])
        j=next(j for j,b in enumerate(ell) if b)
        u=r.add(u,r.unit(d+8,d+j),-(g[0]//p**9)*pow(ell[j],-1,p)%p)
        v=r.add(X,evalvec(S,u),p)
        _,x=raw(a,v,15)
        rows,xx,rk=native(r,F,x,False)
        assert dict(rows)[29]==c
        assert all((b-a)%p**15==0 for a,b in zip(
            [p**14*c]*32,
            [original(r.add(xx,r.unit(32,j),p**14),p**15)[29]
             for j in range(32)]))
        print("NATIVE29",h,q,v,rows,xx,rk)
        raw15ctl.add((c,len(parts)))
    w=p**(n+3-int(bool(any(csl))))
    H=tuple(sorted(Counter(c for q,c in rec).items()))
    assert len(rec)==len({q for q,c in rec})
    scans.append((anc,q0,h,len(parts),len(rec),w,H,len(R),r.digest(sorted(rec))))
    byq[h]=dict(rec)
    if all(c for c,k in H):return
'''
needle="    stats, bundle = Counter(), []"
assert s.count(needle)==1
s=s.replace(needle,fast+needle)

lift=lift.replace("s14 = Path(sys.argv.pop(1)).read_text()",
                  "s14=adapted\nsys.argv.pop(1)")
needle='            roots=list(blocks(lambda u:val(G,u,5),nvar,G,5))'
assert lift.count(needle)==1
lift=lift.replace(needle,'''            M=[r.matvec(list(zip(*B.left)),w) for w in D.left]
            w29=r.Frame(list(zip(*M)),len(M)).solve(r.unit(6,3))
            assert w29 is not None and proj(get[:5],[w29],p)[0]==R[1]
            c29=byq[h][q]
            assert R[1]==({0:c29} if c29 else {})
            roots=[] if c29 else list(blocks(lambda u:val(G,u,5),nvar,G,5))''')
needle='                print("RAW15",key,q,b,u,v,r.digest(x),'
assert lift.count(needle)==1
lift=lift.replace(needle,'''                print("NATIVE15",h,meta[h],v,native(r,F,x,bool(n)))
'''+needle)
lift=lift[:lift.index("\ndigest = r.digest(sorted(led15))")]

ns=dict(adapted=s,meta={},scans=[],byq={},native=native,original=original)
sys.argv=["lift15_four.py","partition14.py",stack,"-"]
exec(compile(lift,"<K5 pair p15>","exec"),ns)
r,meta,scans,rows=(ns[k] for k in ("r","meta","scans","led15"))
scans.sort()
assert len(ns["led13"])==len(meta)==len(scans)==211
assert {v[2] for v in scans}==set(meta)
assert r.digest([v[:3] for v in scans])==old
assert r.digest(scans)==scan and r.digest(sorted(rows))==last
zero={h for a,u,h,s,n,w,H,l,g in scans if H[0][0]==0}
assert len(zero)==len(rows)==11 and {v[0] for v in rows}==zero
assert len({meta[h][0] for h in zero})==1

hist=Counter()
for a,u,h,s,n,w,H,l,g in scans:
    [(c,k)]=H
    assert k==n and w==11**11 and (l==0)==(c==0)
    assert n==(121 if s==1331 or c==0 else 11)
    hist[c]+=n
assert hist=={0:1331,2:484,6:484,7:484,8:484,10:484}
for h,j,k,stats,n,checksum in rows:
    assert (j,k,n)==(121,1331,231*11**13)
    assert stats==(((14,2,2,0),1100),((14,2,2,11**13),231))
assert sum(v[-2] for v in rows)*11**23==21*11**38
print("COVER",i,211,200,11,31*11**36,21*11**38,scan,last)
