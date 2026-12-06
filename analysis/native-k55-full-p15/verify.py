import sys
from collections import Counter
from hashlib import sha256
from pathlib import Path

p14,p15,raw,stack=sys.argv[1:]

def get(path,digest):
    b=Path(path).read_bytes()
    assert sha256(b).hexdigest()==digest
    return b.decode()

s=get(p14,"6fe19fd0b064737ac4b964a9fad4cd57258fe72e5c953629502ae778fa0a646a")
lift=get(p15,"527fcfdf4bcc02af6217796b02aac1dae1c6be6b40f41912cb08e7ce2f727b20")
ra={}
exec(get(raw,"16c33012c0756236231357730ef28d523c554a356379e37cf6dbd5e7c0ac6c05")
     .split("from hashlib import sha256")[0],ra)
s=s.replace("(8,10,3,0,5)","(5,2,4,9,5)").replace(
    "(41,32,3,0,5)","(500,266,48,9,5)")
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
    if (anc[2][0],anc[-1][0]) in skipped:''')
s="\n".join(x for x in s.split("\n") if not x.startswith(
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
    T=restrict((PP[1],R),qbase,N+W)
    sh=6*n
    mask=(1<<sh)-1
    factors=[]
    for f,mod in zip(T,(p**10,m)):
        f={e:c%mod for e,c in f.items() if c%mod}
        a0={e>>sh:c for e,c in f.items() if not(e&mask)}
        a1={e:c for e,c in f.items() if e&mask}
        assert all(not e>>sh and e in {1<<(6*j) for j in range(n)}
                   for e in a1)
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

    def value(f,q,m):
        return sum(c*prod(pow(t,(e>>(6*j))&63,m)
                          for j,t in enumerate(q))
                   for e,c in f.items())%m
    rec=[]
    for q in Q:
        delta=tuple(q[j]-qbase[j] for j in ids)
        c0=value(C0,delta,p**10)
        assert c0%p**9==0
        c0//=p**9
        if c0 and not any(csl):continue
        r0=value(R0,delta,m)
        assert r0%p**10==0
        c=(r0//p**10-ratio*c0)%p
        assert c
        rec.append((q,c))
        if (c,len(parts)) in raw15ctl:continue
        w=[0]*n
        if any(csl):w[k]=-c0*pow(csl[k],-1,p)%p
        u=r.shift(q,N,w)+(0,)*8
        g=tuple(value(f,u,p**10) for f in PP)
        assert all(f%p**9==0 for f in g) and not any(g[1:])
        j=next(i for i,b in enumerate(ell) if b)
        u=r.add(u,r.unit(d+8,d+j),-(g[0]//p**9)*pow(ell[j],-1,p)%p)
        v=r.add(X,evalvec(S,u),p)
        _,x=raw(a,v,15)
        rr=original(tuple(x),p**15)
        assert len(rr)==33 and tuple(rr)==tuple(F(x,p**15))
        assert not any(f%p**14 for f in rr) and rr[29]==p**14*c
        jac=list(zip(*(tuple((b-a)%p**15//p**14 for a,b in zip(rr,
              original(r.add(tuple(x),r.unit(32,j),p**14),p**15)))
              for j in range(32))))
        aug=[row+(f//p**14,) for row,f in zip(jac,rr)]
        assert not any(jac[29])
        assert (r.Frame(jac,32).rank,r.Frame(aug,33).rank)==(27,28)
        print("NATIVE",h,meta[h],q,v,
              [(i,f//p**14) for i,f in enumerate(rr) if f],r.digest(x))
        raw15ctl.add((c,len(parts)))
    w=p**(n+3-int(bool(any(csl))))
    H=tuple(sorted(Counter(c for q,c in rec).items()))
    assert len(H)==1 and len(R)>1
    rec=(anc,q0,h,len(parts),len(rec),w,H,len(R),r.digest(sorted(rec)))
    scans.append(rec)
    print("FAST",rec,flush=True)
    return
'''
needle="    stats, bundle = Counter(), []"
assert s.count(needle)==1
s=s.replace(needle,fast+needle)
lift=lift.replace("s14 = Path(sys.argv.pop(1)).read_text()",
                  "s14=adapted\nsys.argv.pop(1)")
lift=lift[:lift.index("\ndigest = r.digest(sorted(led15))")]
skip={(33,9),(40,25)}
ns=dict(adapted=s,meta={},scans=[],skipped=skip,original=ra["original"])
sys.argv=["lift15_four.py","partition14.py",stack,"-"]
exec(compile(lift,"<K5(5) row29>", "exec"),ns)

r,meta,scans=ns["r"],ns["meta"],sorted(ns["scans"])
done={v[2] for v in scans}
old={h for h,(a,u) in meta.items() if (a[2][0],a[-1][0]) in skip}
assert len(done)==len(scans)==189 and len(old)==22
assert not done&old and done|old==set(meta)
assert r.digest(sorted(done))=="9e70e39f517170c603b1812529dbf0b2790d497e668485b0cf81b95afa3834fa"
assert r.digest(sorted(old))=="f6e10d3273f85045206e31ce1f9d06315fe1360782f6d978c93ccfcc6b50db25"
ld=sorted((a,u,*o[1:]) for o in ns["led13"] for a,u in [meta[o[1]]])
assert r.digest(ld)=="2fd5d1717bd9d31a76f8b1762d8129729030ba6c4d09d0443b44c92d07d92919"
assert r.digest(scans)=="d7c4b7b3e31c70448a7670c86f833841caba061f70df86eab6f51a689d101287"
assert Counter((c,s) for a,u,h,s,n,w,[(c,k)],l,z in scans)=={
    (8,121):44,(6,121):33,(7,121):33,(10,121):33,(2,121):11,
    (6,11):11,(10,11):11,(2,11):11,(7,1331):1,(2,1331):1}
for a,u,h,s,n,w,H,l,z in scans:
    assert w==11**11 and n==H[0][1]==(121 if s==1331 else 11)
assert sum(v[4]*v[5] for v in scans)*11**23==19*11**36
print("NEW",189,19*11**36,0)
print("FULL_K5_5",211,31*11**36,21*11**38)
