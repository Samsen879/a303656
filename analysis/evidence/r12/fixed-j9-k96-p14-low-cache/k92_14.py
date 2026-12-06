import sys
from hashlib import sha256
from pathlib import Path
from collections import Counter

D=Path(sys.argv[1]).resolve()
assert sha256((D/"fourteenth.py").read_bytes()).hexdigest()==(
    "37a7a6eb0d6f22ca90677c4a603331df4236eda91382b90b7d312406211cf697")
b=(D/"thirteenth.py").read_bytes()
assert sha256(b).hexdigest()=="f80d1282da8164e0d910abbdc9f848d76318236eef9ae2f8edab30407a6e8916"
s=b.decode().split("\nh12,h13=",1)[0]

def patch(a,b):
    global s
    assert s.count(a)==1,a
    s=s.replace(a,b)

for old,new in [
    ('"MOD = p**9"', '"MOD = p**10"'),
    ('nodes((1,)+(2,)*5,12)', 'nodes((1,)+(2,)*5,13)'),
    ('raw(line(e[0]),e[1:],13)', 'raw(line(e[0]),e[1:],14)'),
    ('t%p**13 for t in h', 't%p**14 for t in h'),
    ('len(C)==1386', 'len(C)==1848'),
    ('t%p**9 for t in c', 't%p**10 for t in c'),
    ('t%p**9 for t in f', 't%p**10 for t in f'),
    ('items())%p**8', 'items())%p**9'),
    ('"%p**8 for j"', '"%p**9 for j"'),
]:
    patch(old,new)
s=s.replace('raw(a,y,13)[0]', 'raw(a,y,14)[0]')
patch('P=unpack(proj(divide(project(ev(A,MOD),MOD),p**8),H.left,p),d)',
      'P=unpack(proj(divide(project(ev(A,p**9),p**9),p**8),H.left,p),d)')
patch('groups=(2,) if mode=="--probe14" else (1,) if mode=="--thin" else (1,0)','groups=(2,)')
patch('    for j in (range(1) if mode=="--probe14" else range(p)):','    for j in (9,):')
patch('                    zero8(Q,B,v1,raw,F,a,ctl,H2,units,checked8)',
      '                    if v1==(310,179,29,5,9): zero8(Q,B,v1,raw,F,a,ctl,H2,units,checked8)')
patch('    n=0\n    for q,N1,*_ in blocks(gate,d,P,m):\n        n+=p**len(N1)\n        if "+" not in ctl:',
      '    parts=list(blocks(gate,d,P,m))\n    inspect13(a,X,q0,P,parts,V,A,shifted,B,D,H,chi,raw,F,ev,d)\n    n=0\n    for q,N1,*_ in parts:\n        n+=p**len(N1)\n        if "+" not in ctl:')
s=s.replace('    print("controls",g,{k:ctl[k] for k in "+-"},ctl["stats"],flush=True)','    pass')

pairs=set()
led13=[]
led14=[]
controls=set()
raw6=[]

def slices(PP,parts,d):
    groups={}
    for q,N,*_ in parts:
        groups.setdefault(tuple(N),[]).append(q)
    for N,qs in groups.items():
        K=[v+(0,)*5 for v in N]+[r.unit(d+5,d+j) for j in range(5)]
        q0=qs[0]
        ids=[j for j in range(d) if any(q[j]!=q0[j] for q in qs)]
        J=[r.unit(d+5,j) for j in ids]
        shift=6*len(K)
        mask=(1<<shift)-1
        big=restrict(PP,q0+(0,)*5,K+J)
        jets=[[(e&mask,tuple((e>>(shift+6*j))&63 for j in range(len(J))),c)
               for e,c in g.items()] for g in big]
        for i,q in enumerate(qs):
            v=tuple(q[j]-q0[j] for j in ids)
            m=p**10
            out=[]
            cache={}
            for rows in jets:
                f={}
                for e,h,c in rows:
                    if h not in cache:
                        z=1
                        for a,b in zip(v,h):
                            z=z*pow(a,b,m)%m
                        cache[h]=z
                    f[e]=f.get(e,0)+c*cache[h]
                out.append({e:c%m for e,c in f.items() if c%m})
            out=tuple(out)
            if i in (0,len(qs)-1):
                assert out==restrict(PP,q+(0,)*5,K)
            yield q,K,out

def source_gate(G,q,s,m):
    packed=lambda e:sum(k<<(6*j) for j,k in enumerate(e))
    assert all(not any(c[2:]) for c in G.values())
    R=[{packed(e):c[j] for e,c in G.items() if c[j]} for j in (0,1)]
    if s:
        assert m==14 and R[1]=={0:7*s**2%p}
        assert 7*s**2%p==10*(2*s)**2%p
        assert max(map(sum,G),default=-1)==1
        return 0,(0,)*m
    assert m==15
    L=(1,10,2,9,3)
    h=R[1].get(1,0)*8%p
    z={0:h,**{1<<(6*j):c for j,c in enumerate(L)}}
    assert R[1]=={a:9*c%p for a,c in mul(z,z,p).items() if c%p}
    t0={0:-h%p,**{1<<(6*j):-L[j]%p for j in range(1,5)}}
    T=(t0,)+tuple({1<<(6*j):1} for j in range(1,m))
    rr={e:c%p for e,c in substitute((R[0],),T)[0].items() if c%p}
    assert all(not e or e&(e-1)==0 and (e.bit_length()-1)%6==0 for e in rr)
    a=rr.get(1<<30,0)
    u,v,w=q[:3]
    b=(u+6*v+3*w)%p
    assert a==(3+2*u+7*v+w)%p
    assert h==(3+2*u+6*v+4*w)%p
    Q=(5+10*a+2*b+3*b*b,8+2*a+10*b*b,8+7*b+b*b)
    assert q==tuple(x%p for x in Q)+(0,)*10
    u,v,w=(9+9*a+5*b+b*b,1+2*a+9*b+5*b*b,6+4*a+10*b+8*b*b)
    assert q[:3]==((u+3*w)%p,(6+4*u+8*v+4*w)%p,(10+3*u+8*v+3*w)%p)
    assert (a,b) not in pairs
    pairs.add((a,b))
    if not a:
        assert not rr
        return p**14,(-h%p,)+(0,)*14
    u=-rr.get(0,0)*pow(a,-1,p)%p
    return p**13,(-h%p,)+(0,)*4+(u,)+(0,)*9

def inspect13(a,X,q0,P,parts,V,A,old,B,D,H,chi,raw,F,ev,d):
    if not parts:
        return
    assert (a,X)==((1,47,9,0),(310,179,29,5,9))
    f=sys._getframe(1)
    path=[]
    for name,var in (("twelfth","q0"),("eleventh","q0"),
                     ("tenth","w"),("nextblock","z"),("zero8","v")):
        f=f.f_back
        assert f.f_code.co_name==name
        if name=="zero8":
            path.append(f.f_locals["w"])
        path.append(f.f_locals[var])
    assert tuple(reversed(path))==(
        X,(2,0,7),(34,35,2,0,7),(1,4,0,0,0,0),(10,1,0,0),(4,6,0,0,0,0,0))
    idx=q0[0]
    assert q0==(idx,(4+5*idx)%p)+(0,)*8
    assert (B.rank,D.rank,H.rank,len(H.right))==(0,0,0,5)
    h=r.digest(tuple(sorted(P.items())))
    sig=(B.rank,D.rank,H.rank,d,max(map(sum,P)),len(parts))
    led13.append((idx,h,sum(p**len(N) for _,N,*_ in parts)))
    assert all(sum((e>>(6*j))&63 for j in range(chi,chi+5))<=1
               for f in V for e in f)
    eta=tuple({1<<(6*(d+j)):1} for j in range(5))
    zz=old[:chi]+plus(old[chi:],eta,p**4)
    U=plus(plus(A,substitute(V,zz),1),substitute(V,old),-1)

    def project(T,m):
        return proj(proj(T,B.left,m),D.left,m)

    tail=ev(U,p**10)
    PP=project(tail,p**10)
    for i in range(5):
        e=tuple({0:1} if j==i else {} for j in range(5))
        z=zz[:chi]+plus(zz[chi:],e,p**5)
        delta=plus(substitute(V,z),substitute(V,zz),-1)
        assert all(c%p**6==0 for f in delta for c in f.values())
        df=plus(ev(plus(U,delta,1),p**10),tail,-1)
        assert all(c%p**9==0 for f in df for c in f.values())
        assert not any(project(df,p**10))

    stats=Counter()
    bundle=[]
    for q,K,T in slices(PP,parts,d):
        m=len(K)
        G=unpack(divide(T,p**9),m)
        assert max(map(sum,G),default=-1)<p
        n,t=source_gate(G,q,idx,m)
        assert (not any(val(G,t,6)))==bool(n)
        deg=max(map(sum,G),default=-1)
        rank=r.constant_translation(G,m,6,degrees_from=2).rank
        stats[(m,deg,rank,n)]+=1
        bundle.append((q,r.digest(tuple(sorted(G.items()))),n))
        key=(len(parts),n)
        if key not in controls or (idx==6 and not raw6):
            if idx==6:
                raw6.append(q)
            v=r.add(X,evalvec(U,r.shift(q+(0,)*5,K,t)),p)
            f,x=raw(a,v,14)
            assert len(F(x,p**14))==33 and not any(F(x,p**13))
            carry=r.matvec(D.left,r.matvec(B.left,r.divide(f,p**13)))
            assert carry==val(G,t,6)
            assert (not any(F(x,p**14)))==bool(n)
            print("RAW14",idx,q,t,v,r.digest(x),
                  [(i,z//p**13) for i,z in enumerate(F(x,p**14)) if z],x,flush=True)
            controls.add(key)
    assert stats==({(15,2,2,p**13):110,(15,2,2,p**14):11}
                   if idx==0 else {(14,1,0,0):121})
    led14.append((q0,h,sig,tuple(sorted(stats.items())),
                  sum(t[-1] for t in bundle),r.digest(sorted(bundle))))

sys.argv=["thirteenth.py",*[str(D/f) for f in
    "twelfth.py rankzero_sixth.py rankzero_seventh.py eighth.py ninth.py tenth.py eleventh.py base205".split()]]
patch('exec(mid)', '''mid = mid.replace('        ctl["n10"]+=tenth(Q,X,V,B,D,P,chi,w,N1,raw,F,a,ctl,ev)',
                  '        if z==(34,35,2,0,7) and w==(1,4,0,0,0,0): ctl["n10"]+=tenth(Q,X,V,B,D,P,chi,w,N1,raw,F,a,ctl,ev)')
exec(mid)''')
exec(s)

assert {i for i,_,_ in led13}==set(range(p)) and len(led13)==11
assert r.digest([h for _,h,_ in sorted(led13)])==(
    "bb447800e33466e92958568b12c56ac6529bf1912449c4e55c0d68f0027707b6")
assert sum(n for _,_,n in led13)*p**25==21*p**36
assert pairs==set(product(range(p),repeat=2))
assert len(led14)==11 and len(raw6)==1
n=sum(row[-2] for row in led14)*p**25
h=r.digest(sorted(led14))
assert (n,h)==(231*p**38,"70fea54e44506fe59539c918f35ed76e316d29af3075bea39f9e5b3f391d26d9")
print("TOTAL14",len(led14),n,h,"PAIRED",len(pairs))

