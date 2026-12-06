import sys
from collections import Counter, defaultdict
from hashlib import sha256
from itertools import combinations
from pathlib import Path

p1,p2,p3,stack,rawref,key=sys.argv[1:]
key=int(key)
X,cache,oldhash,newhash,atlas_hash={
 4:((92,58,8,1,5),
    "9d47ae5c21aebb2e9f58d7636b20cb60177e51710feb174603c37955eaea8bd3",
    "1b4f603e9ee82c137962760897ea545a79882587f9c064cf9b2f1884169a6d8b",
    "8a22123a1d759c0b24bce9e491394cfbe0e67aa6df13620d3295408ea31e422f",
    "6f055a5bdca5f1fbd274db3a9a9dd41c9768f4537d99a8949be2fa1f91e26246"),
 6:((347,188,33,6,5),
    "79455a936cb0f2cbee0f41a1bc689bce5a1e71218e4ee261b65e32472591c9f7",
    "3a0dfe23b78d646802a60a9a9973f3cd7daf5e742b6c0e6af24f13af9fb10662",
    "014b9345fea24950dde54b7d39b68d41c24349a314d0912eff604f3e87c39331",
    "aabf19f602bc12b4f61b7bc6fcc795d2c9279028742acafe67384e5a4a14b9d3"),
}[key]

def get(path,h):
    b=Path(path).read_bytes()
    assert sha256(b).hexdigest()==h
    return b.decode()

src=get(p1,"e46a5075d5d6f7df10fcca7b5c946a2ff53f363441847e5bc8735220b6077d92")
get(p2,"70844bc8bf5c9526d11a9f5a2b41c5d774ed29bbfd33abbb21a01c296d7ca893")
raw=get(rawref,"16c33012c0756236231357730ef28d523c554a356379e37cf6dbd5e7c0ac6c05")
ra={}
exec(raw.split("from hashlib import sha256")[0],ra)
src=src.split("\nr,hi,lo=",1)[0]
src=src.replace("(551,292,53,10,5)",str(X)).replace(
    "88412b15ec84c54fba1af2cd5cb30bbfd5743be353d748fd62a553f60a2f3f28",cache)
term='span("    row=(q0,h","\\nsys.argv=",receipt)'
assert src.count(term)==1
src=src.replace(term,term+r'''
patch("def inspect13(", "chart_screens=[]\ndef inspect13(")
span("    tab=[]\n    bundle=[]", "\nsys.argv=", batch)
''')
src=src.replace('env={"GROUP":g}', 'env={"GROUP":g,"original":original}')

batch=r'''    M=p**10
    R=proj(tail,D.ops,p**9)[0]
    J=divide(project(dirs[0],M),p**9)
    E=project(tail,M)
    RJ=tuple(mul(R,g,M) for g in J)
    hi=plus(E,RJ,-p)
    assert not any(c%p**8 for c in R.values())
    assert tuple(map(tuple,H.left))==tuple(r.unit(5,j) for j in range(5))
    assert unpack(divide(project(tail,p**9),p**8),d)==P
    assert set(J[0])=={0} and not any(J[1:])
    et=tuple(1<<(6*j) for j in range(d,d+4))
    assert all(not any(e>>(6*d) and (e not in et or c%p**9)
                       for e,c in f.items()) for f in hi)
    Aeta=tuple(tuple(f.get(e,0)//p**9 for e in et) for f in hi)
    assert any(Aeta[0]) and not any(any(w) for w in Aeta[1:])
    assert not any(hi[2:])
    if not led14:
        mixed=1+et[0]
        c=4 if X[0]==92 else 5
        assert E[0].get(mixed)==c*p**9
        assert RJ[0].get(mixed,0)%p**9==c*p**8 and hi[0].get(mixed,0)%M==0
        print("MIXED",X[0],E[0][mixed],RJ[0].get(mixed,0),hi[0].get(mixed,0),flush=True)

    def at(P,u,m=M):
        return tuple(sum(c*prod(pow(t,(e>>(6*j))&63,m)
                                for j,t in enumerate(u))
                         for e,c in f.items())%m for f in P)

    [N]={tuple(N) for _,N,*_ in parts}
    Q=[q for q,*_ in parts]
    a0=Q[0]
    n=len(N)
    ids=[j for j in range(d) if any(q[j]!=a0[j] for q in Q)]
    W=tuple(r.unit(d,j) for j in ids)
    S=restrict((hi[1],),a0,N+W)[0]
    shift=6*n
    mask=(1<<shift)-1
    S0={e>>shift:c for e,c in S.items() if not(e&mask)}
    S1={e:c for e,c in S.items() if e&mask}
    if group==4:
        assert S1 and all(e in {1<<(6*j) for j in range(n)} and c%p**9==0
                          for e,c in S1.items())
    else:
        assert not S1
    slope={e:c//p**9 for e,c in S1.items()}
    chart=[]
    for q in Q:
        c=at((S0,),tuple(q[j]-a0[j] for j in ids))[0]
        assert c%p**9==0
        n14=p**(n+2) if slope else (p**(n+3) if c==0 else 0)
        chart.append((q,c//p**9,n14))
        positive=n14>0
        special=X[0]==347 and (anc[2][0],anc[-1][0])==(93,12)
        control=special,positive
        if control in controls:
            continue
        z=[0]*n
        if slope:
            h,b=next(iter(slope.items()))
            z[(h.bit_length()-1)//6]=-(c//p**9)*pow(b,-1,p)%p
        u=r.shift(q,N,z)+(0,)*4
        gv=at(hi,u)
        assert all(t%p**9==0 for t in gv) and bool(gv[1])!=positive
        i=next(i for i,b in enumerate(Aeta[0]) if b)
        u=r.add(u,r.unit(d+4,d+i),-(gv[0]//p**9)*pow(Aeta[0][i],-1,p)%p)
        C=at((R,),u,p**9)[0]
        assert C%p**8==0
        v=r.add(X,evalvec(U,u),p)
        v=r.add(v,B.right[D.pivots[0]],p**7*(-(C//p**8)%p))
        f,x=raw(a,v,14)
        assert not any(F(x,p**13))
        carry=r.divide(f,p**13)
        assert r.matvec(D.left,carry)==tuple(t//p**9 for t in at(hi,u))
        if positive:
            v=r.add(v,r.lin(B.right,D.solve(r.negative(carry)),5),p**8)
            f,x=raw(a,v,14)
            assert not any(F(x,p**14))
        yy=tuple(x)
        ff=original(yy,p**14)
        assert len(ff)==33 and tuple(ff)==tuple(F(yy,p**14))
        assert not any(t%p**13 for t in ff)
        jac=list(zip(*(tuple((b-c)%p**14//p**13 for b,c in
             zip(original(r.add(yy,r.unit(32,j),p**13),p**14),ff))
             for j in range(32))))
        aug=[row+(t//p**13,) for row,t in zip(jac,ff)]
        assert (r.Frame(jac,32).rank,r.Frame(aug,33).rank)==(27,27 if positive else 28)
        Wc=r.Frame(r.constant_translation(P,d,5,degrees_from=2).right,d).right
        lam=tuple(r.matvec(Wc,q)) if group<4 else ()
        print("RAW",special,positive,anc,q0,q,lam,v,r.digest(x),
              [(j,t//p**13) for j,t in enumerate(ff) if t],flush=True)
        controls.add(control)
    if group<4:
        T0=r.constant_translation(P,d,5,degrees_from=2)
        W0=r.Frame(T0.right,d).right
        assert T0.rank==2 and len(W0)==2
        lab={tuple(r.matvec(W0,q)):c for q,c,k in chart}
        assert len(lab)==p*p
        c0=lab[(0,0)]
        L=((lab[(1,0)]-c0)%p,(lab[(0,1)]-c0)%p)
        assert all((c0+r.dot(L,t))%p==c for t,c in lab.items())
        cov=tuple(r.dot(L,col)%p for col in zip(*W0))
        chart_screens.append((anc,q0,W0,L,cov,c0))
    led14.append((anc,q0,h,len(parts),sum(k for q,c,k in chart),
                  r.digest(sorted(chart))))
'''
sys.argv=[p1,p2,p3,stack,"-1"]
z={"batch":batch,"original":ra["original"]}
exec(compile(src,p1,"exec"),z)
e=z["env"]
r,lo,hi=e["r"],e["led13"],e["led14"]
assert len(lo)==len(hi)==len({(a,u) for a,u,*_ in hi})==211
assert r.digest(sorted(lo))==oldhash and r.digest(sorted(hi))==newhash
assert sum(row[-2]*row[-1] for row in lo)==231*11**33
T=Counter((n,k//11**11) for a,u,h,n,k,b in hi)
assert T=={(11,11):33,(121,11):165,(121,121):11,(1331,121):2}
total=sum(x[-2] for x in hi)*11**23
assert total==31*11**36

families=defaultdict(list)
for a,*row in e["chart_screens"]:
    families[a].append(row)
atlas=[]
exceptions=[]
forms=[(j,j,0) for j in range(9)]
forms += [(j,k,t) for j,k in combinations(range(9),2) for t in range(1,11)]
for a,rows in sorted(families.items()):
    assert len(rows)==11 and len({str(x[1:4]) for x in rows})==1
    W,L,cov=rows[0][1:4]
    for j,k,t in forms:
        h={(u[j]+t*u[k])%11:c for u,*_,c in rows}
        if len(h)!=11:
            continue
        f=(h[0],6*(h[1]-h[10])%11,6*(h[1]+h[10]-2*h[0])%11)
        if all((f[0]+f[1]*s+f[2]*s*s)%11==c for s,c in h.items()):
            break
    else:
        raise AssertionError(a)
    if not any(L):
        assert f==(0,0,0)
        exceptions.append(a)
    atlas.append((a,W,L,cov,(j,k,t),f))
assert len(atlas)==16 and len(exceptions)==1
assert r.digest(atlas)==atlas_hash
print("TOTAL",key,total,newhash,atlas_hash)
print("EXCEPTION",exceptions[0])
