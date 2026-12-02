import re
import sys
from pathlib import Path

s14 = Path(sys.argv.pop(1)).read_text()
targets = """
58301f0683410a53888c61882114e3917fba87202c11b87566602e870e285b07
14a0c898a60f4255a050faea69ff3d17db662fbb50bf63e5b0ebbedb15491355
bb591b22c772593bb3c00c94e57b5935f5043f2b14f5c705ea943c3d053f8f65
9fd671623cec7584605e07c976f8c4312e40a36a98e68bc4329abf7c33883fcf
""".split()
if len(sys.argv) == 2:
    sys.argv.append(",".join(targets))

upgrade = '''
for a,b in [
 ('"MOD = p**10"','"MOD = p**11"'),
 ('nodes((1,)+(2,)*5,13)','nodes((1,)+(2,)*5,14)'),
 ('raw(line(e[0]),e[1:],14)','raw(line(e[0]),e[1:],15)'),
 ('t%p**14 for t in h','t%p**15 for t in h'),
 ('len(C)==1848','len(C)==2640'),
 ('"range(1,7)"','"range(1,8)"'),
 ('t%p**10 for t in c','t%p**11 for t in c'),
 ('t%p**10 for t in f','t%p**11 for t in f'),
 ('items())%p**9','items())%p**10'),
 ('"%p**9 for j"','"%p**10 for j"'),
 ('raw(a,y,14)[0]','raw(a,y,15)[0]'),
]:
    assert a in s,a
    s=s.replace(a,b)
'''

patches = '''
def slices(PP,parts,d,new=4,m=11**10):
    groups={}
    for q,N,*_ in parts:
        groups.setdefault(tuple(N),[]).append(q)
    for N,qs in groups.items():
        K=[v+(0,)*new for v in N]+[r.unit(d+new,d+j) for j in range(new)]
        q0=qs[0]
        ids=[j for j in range(d) if any(q[j]!=q0[j] for q in qs)]
        J=[r.unit(d+new,j) for j in ids]
        shift=6*len(K)
        mask=(1<<shift)-1
        big=restrict(PP,q0+(0,)*new,K+J)
        jets=[[(e&mask,tuple((e>>(shift+6*j))&63 for j in range(len(J))),c)
               for e,c in g.items()] for g in big]
        for i,q in enumerate(qs):
            v=tuple(q[j]-q0[j] for j in ids)
            out=[]
            cache={}
            for rows in jets:
                f={}
                for e,h,c in rows:
                    if h not in cache:
                        f0=1
                        for a,b in zip(v,h):f0=f0*pow(a,b,m)%m
                        cache[h]=f0
                    f[e]=f.get(e,0)+c*cache[h]
                out.append({e:c%m for e,c in f.items() if c%m})
            out=tuple(out)
            if i in (0,len(qs)-1):
                assert out==tuple({e:c%m for e,c in g.items() if c%m}
                                 for g in restrict(PP,q+(0,)*new,K))
            yield q,K,out

led15=[]
raw15ctl=set()
def lift15(h,a,X,V,U,zz,B,D,chi,raw,F,ev,d,source,Gkids):
    m=p**11
    assert source
    I=list(zip(*B.right))
    eta=tuple({1<<(6*(d+4+j)):1} for j in range(4))
    z=zz[:chi]+plus(zz[chi:],eta,p**5)
    S=plus(plus(U,substitute(V,z),1),substitute(V,zz),-1)

    def projD(f,m):
        return proj(proj(f,B.left,m),D.left,m)

    C=divide(proj(proj(ev(S,p**10),B.left,p**10),D.ops,p**10),p**9)
    t=[{} for _ in range(D.n)]
    for j,g in zip(D.pivots,C):
        t[j]={e:-c%p for e,c in g.items() if c%p}
    S=plus(S,proj(t,I),p**7)
    tail=ev(S,m)
    assert not any(proj(proj(tail,B.left,p**10),D.ops,p**10))
    P=projD(tail,m)

    for j in range(4):
        e=tuple({0:1} if i==j else {} for i in range(4))
        z1=z[:chi]+plus(z[chi:],e,p**6)
        delta=plus(substitute(V,z1),substitute(V,z),-1)
        assert all(c%p**7==0 for f in delta for c in f.values())
        df=plus(ev(plus(S,delta,1),m),tail,-1)
        assert all(c%p**10==0 for f in df for c in f.values())
        assert not any(projD(df,m))
    for j in D.pivots:
        u=tuple({0:c} if c else {} for c in B.right[j])
        df=plus(ev(plus(S,u,p**8),m),tail,-1)
        assert proj(divide(proj(df,B.left,m),p**10),D.ops,p)==({0:1},)
        assert not any(projD(df,m))

    ledger,stats,rstats=[],Counter(),Counter()
    for q,K,T in slices(P+tail[2:],source,d,8,m):
        l0=len(K)-4
        for b,L,*_ in Gkids[q]:
            b0=b+(0,)*4
            LL=[u+(0,)*4 for u in L]+[r.unit(l0+4,l0+j) for j in range(4)]
            assert len(b)==l0
            get=divide(restrict(T,b0,LL),p**10)
            nvar=len(LL)
            G=unpack(get[:5],nvar)
            R=get[5:]
            deg=max(map(sum,G),default=-1)
            RR=r.constant_translation(G,nvar,5,degrees_from=2).rank
            assert deg<p
            roots=list(blocks(lambda u:val(G,u,5),nvar,G,5))
            n=sum(p**len(L2) for _,L2,*_ in roots)
            shape=tuple(-1 if not g else 0 if set(g)=={0} else 1 for g in R)
            const=tuple(g.get(0,0) if k==0 else None for g,k in zip(R,shape))
            stats[(nvar,deg,RR,n)]+=1
            rstats[(bool(n),shape,const)]+=1
            ledger.append((q,b,tuple(sorted(G.items())),
                           tuple(tuple(sorted(f.items())) for f in R),n))
            key=(h,bool(n))
            if key not in raw15ctl:
                u=roots[0][0] if n else (0,)*nvar
                tt=r.shift(b0,LL,u)
                v=r.add(X,evalvec(S,r.shift(q+(0,)*8,K,tt)),p)
                f,x=raw(a,v,15)
                F15=F(x,p**15)
                assert len(F15)==33 and not any(t%p**14 for t in F15)
                c=r.divide(f,p**14)
                assert r.matvec(D.left,r.matvec(B.left,c))==val(G,u,5)
                if n:
                    v=r.shift(v,B.right,D.solve(r.negative(r.matvec(B.left,c))),p**9)
                    _,x=raw(a,v,15)
                    F15=F(x,p**15)
                    assert not any(F15)
                else:
                    assert any(val(G,u,5))
                print("RAW15",key,q,b,u,v,r.digest(x),
                      [(i,t//p**14) for i,t in enumerate(F15) if t],x,flush=True)
                raw15ctl.add(key)
    out=(h,len(source),len(ledger),tuple(sorted(stats.items())),
         sum(x[-1] for x in ledger),r.digest(sorted(ledger)))
    led15.append(out)
    print("ROW15",out,rstats,flush=True)

'''

def replace(pattern, text):
    global s14
    s14, n = re.subn(pattern, lambda _: text, s14, flags=re.M)
    assert n == 1, (pattern, n)

replace(r"^known\s*=\s*set\(", upgrade+"\nknown=set(")
replace(r"^def slices\([\s\S]*?(?=^def inspect13\()", patches)
replace(r"^    for q,K,T in slices\(PP,parts,d\):",
        "    Gkids={}\n    for q,K,T in slices(PP,parts,d):")
hit = re.search(
    r"(?m)^        n\s*=\s*sum\(p\*\*len\(L\) for _,L,\*_ in (roots|out)\)$", s14)
assert hit
s14 = s14[:hit.end()]+"\n        if n:Gkids[q]="+hit[1]+s14[hit.end():]
replace(r"^    led14.append\(row\)$",
        "    lift15(h,a,X,V,U,zz,B,D,chi,raw,F,ev,d,"
        "[v for v in parts if v[0] in Gkids],Gkids)\n    led14.append(row)")
exec(compile(s14,"<partition14+15>","exec"))
digest = r.digest(sorted(led15))
total = sum(v[-2] for v in led15)*p**23
if {v[0] for v in led15} == set(targets):
    assert len(led15) == 4 and total == 0
    assert digest == "2b4a71ff9d4406fbdb16598f7f86ae7a8e4f519b7e90537b500b5235737bad93"
print("TOTAL15",len(led15),digest,total,flush=True)

