import ast, base64, json, sys, zlib
from collections import Counter, defaultdict
from hashlib import sha256
from itertools import combinations
from pathlib import Path

p1,p2,p3,stack,rawref,key,*prior=sys.argv[1:]
key=int(key)
X,cache,oldhash,newhash,ah={
 5:((500,266,48,9,5),
    "503988d811b5ea48f0ebeffc0cb3fd33c6754de969a4030944948e07bc588990",
    "2fd5d1717bd9d31a76f8b1762d8129729030ba6c4d09d0443b44c92d07d92919",
    "8c28e811900bbd61ef18de9657843e4bacf05a5921d5862af65aa831291fa1a1",
    "17b7d35bccaf6b0c1f26c37d797a1b247af1689d6368541f04684d720a0b3163"),
 7:((194,110,18,3,5),
    "bcb5763975d4af9443589794ba42f7b5acb8b5ad8abe4799f7f050c3ba28917e",
    "0cd74a1ce279a78bb376bc8c9673851023daf019261cfbdc6b8388e43c80dab2",
    "221292ce869701a55d2b5cfeff155d2345529e609f9af24997097ef3edd41d9b",
    "07e80d6d45c615bc1e17a1c32f1e210118bef41d3d891223fb249062caeb52b3"),
 8:((41,32,3,0,5),
    "d6e01298e6af3bd6089edfa361bdd8e2861d9c4fbc81b501fb0e1f62af776ed0",
    "5aea3a5f3ed6fd9dff6db3424f32b02a44a64708ef214c25089ed74f0632689d",
    "dcde5589f69efa91e2fc7b9ef95626dafe637cea40efc9a496b255a465be5a27",
    "effc0b55a7177cbe22b063da352a967eee99f74625dd45c541583994101d82a2"),
 9:((449,240,43,8,5),
    "d7075ecd76533faecd3acfb1afe41abb887bdb73a3c1d6a3c79ffa5316c69651",
    "b7320083f08400c13247a4556eb6267a53d6b3f645d8cd5eacf9791cf08ae763",
    "f34a0a9d10a47a313826726e54b2b206d5cea754dd94c8de841b4cf2ede481f6",
    "7491ce09ea2bffc221a5d7818b882a896309afb5e59bdcf65c917664c45c5cbf"),
 10:((296,162,28,5,5),
    "2004840c1be8ea8880ce99ff495d9bf7bc670c657d89fe255ca384659e675e0d",
    "0f2b05f46200dbf07b0068ef8486167f310fff6926067a7bc594408a3ad0d163",
    "7f23384ff5b7f9bf893fa71cc07d9696df91e70c2842f8741f739b0b9fe18596",
    "ecb926f097fd80d37712c4fe68669331a2d5acbd72536ed4263a512e73936139"),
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
src=src.replace('env={"GROUP":g}','env={"GROUP":g,"original":original}')

batch=r'''    M=p**10
    R=proj(tail,D.ops,p**9)[0]
    J=divide(project(dirs[0],M),p**9)
    G=plus(project(tail,M),tuple(mul(R,f,M) for f in J),-p)
    assert not any(c%p**8 for c in R.values())
    assert tuple(map(tuple,H.left))==tuple(r.unit(5,j) for j in range(5))
    assert unpack(divide(project(tail,p**9),p**8),d)==P
    assert set(J[0])=={0} and not any(J[1:])
    et=tuple(1<<(6*j) for j in range(d,d+4))
    assert all(not any(e>>(6*d) and (e not in et or c%p**9)
                       for e,c in f.items()) for f in G)
    ell=tuple(G[0].get(e,0)//p**9 for e in et)
    assert any(ell) and not any(G[2:]) and not any(e>>(6*d) for e in G[1])

    def at(P,u,m=M):
        return tuple(sum(c*prod(pow(t,(e>>(6*j))&63,m)
                                for j,t in enumerate(u))
                         for e,c in f.items())%m for f in P)

    [N]={tuple(N) for _,N,*_ in parts}
    Q=[q for q,*_ in parts]
    n=len(N)
    a0=Q[0]
    ids=[j for j in range(d) if any(q[j]!=a0[j] for q in Q)]
    W=tuple(r.unit(d,j) for j in ids)
    S=restrict((G[1],),a0,N+W)[0]
    shift=6*n
    mask=(1<<shift)-1
    S0={e>>shift:c for e,c in S.items() if not e&mask}
    S1={e:c for e,c in S.items() if e&mask}
    if group==4:
        assert S1 and all(e in {1<<(6*j) for j in range(n)} and c%p**9==0
                          for e,c in S1.items())
    else:
        assert not S1

    chart=[]
    for q in Q:
        c=at((S0,),tuple(q[j]-a0[j] for j in ids))[0]
        assert c%p**9==0
        k=p**(n+2) if S1 else (p**(n+3) if c==0 else 0)
        chart.append((q,c//p**9,k))
        pos=k>0
        if pos in controls:
            continue
        w=[0]*n
        if S1:
            h,b=next(iter(S1.items()))
            w[(h.bit_length()-1)//6]=-(c//p**9)*pow(b//p**9,-1,p)%p
        u=r.shift(q,N,w)+(0,)*4
        g=at(G,u)
        assert all(t%p**9==0 for t in g) and bool(g[1])!=pos
        j=next(j for j,b in enumerate(ell) if b)
        u=r.add(u,r.unit(d+4,d+j),-(g[0]//p**9)*pow(ell[j],-1,p)%p)
        v=r.add(X,evalvec(U,u),p)
        C=at((R,),u,p**9)[0]
        assert C%p**8==0
        v=r.add(v,B.right[D.pivots[0]],p**7*(-(C//p**8)%p))
        f,x=raw(a,v,14)
        assert not any(F(x,p**13))
        carry=r.divide(f,p**13)
        assert r.matvec(D.left,carry)==tuple(t//p**9 for t in at(G,u))
        if pos:
            v=r.add(v,r.lin(B.right,D.solve(r.negative(carry)),5),p**8)
            f,x=raw(a,v,14)
        yy=tuple(x)
        ff=original(yy,p**14)
        assert len(ff)==33 and tuple(ff)==tuple(F(yy,p**14))
        assert not any(t%p**13 for t in ff) and bool(any(ff))!=pos
        jac=list(zip(*(tuple((b-c)%p**14//p**13 for b,c in zip(
            original(r.add(yy,r.unit(32,j),p**13),p**14),ff))
            for j in range(32))))
        aug=[row+(t//p**13,) for row,t in zip(jac,ff)]
        assert (r.Frame(jac,32).rank,r.Frame(aug,33).rank)==(27,27 if pos else 28)
        print("RAW",pos,anc,q0,q,v,r.digest(x),
              [(j,t//p**13) for j,t in enumerate(ff) if t],flush=True)
        controls.add(pos)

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
r,lo,hi=e["r"],sorted(e["led13"]),sorted(e["led14"])
assert len(lo)==len(hi)==len({(a,u) for a,u,*_ in hi})==211
assert r.digest(lo)==oldhash and r.digest(hi)==newhash
assert sum(row[-2]*row[-1] for row in lo)==231*11**33
T=Counter((n,k//11**11) for a,u,h,n,k,b in hi)
assert T=={(11,11):33,(121,11):165,(121,121):11,(1331,121):2}
total=sum(row[-2] for row in hi)*11**23
assert total==31*11**36 and e["controls"]=={False,True}

families=defaultdict(list)
for a,*row in e["chart_screens"]:
    families[a].append(row)
forms=[(j,j,0) for j in range(9)]
forms += [(j,k,t) for j,k in combinations(range(9),2) for t in range(1,11)]
atlas=[]
exceptions=[]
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
assert len(atlas)==16 and len(exceptions)==1 and r.digest(atlas)==ah

if key==8:
    [file928]=prior
    data=get(file928,"4d976e0f33c9cc1efaac111dcfed0c749913f4d48c6405d6755b8c330e30975d")
    old=[ast.literal_eval(s[4:]) for s in data.splitlines() if s.startswith("C14 ")]
    assert len(old)==len({x[0] for x in old})==200
    assert r.digest(sorted(x[:4] for x in old))==(
        "629ada0e4adb0008d2b6da119f82c0a6ab521ba253ea8aaf76a34d29c6e6b6a1")
    sig={h:s for a,u,h,s,n,w in lo}
    byh={row[2]:row for row in hi}
    assert len(sig)==len(byh)==211
    assert all(sig[h]==s and byh[h][-2]==n for h,s,t,n,b in old)
    assert r.digest(sorted(row[1:] for row in lo))==(
        "2cf2daf1deac7311b6e12c5338153189d2bc80c9d8e02e751fba2de8bd0293c7")
    assert sum(row[-2] for row in old)*11**23==20*11**36
    seen={row[0] for row in old}
    rem=[row for row in hi if row[2] not in seen]
    assert len(rem)==11 and {row[0] for row in rem}==set(exceptions)
    assert sum(row[-2] for row in rem)*11**23==11*11**36
    assert r.digest(sorted(row[2] for row in rem))==(
        "40aef4fccfaa7ed5cf1f8b08b802b7a78d28c86fa57da1b7d838f2a18f8a5ae1")
    print("JOIN928",200,11,r.digest(rem))

print("TOTAL",key,total,newhash,ah)
print("EXCEPTION",exceptions[0])
print("LEDGER64",base64.b64encode(zlib.compress(
    json.dumps(hi,separators=(",",":")).encode())).decode())
