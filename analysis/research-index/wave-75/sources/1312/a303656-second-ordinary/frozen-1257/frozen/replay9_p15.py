import sys
from pathlib import Path
from hashlib import sha256

base = Path(sys.argv[1]).resolve()
cert = "--cert" in sys.argv
b = (base/"fourteenth.py").read_bytes()
assert sha256(b).hexdigest() == (
    "37a7a6eb0d6f22ca90677c4a603331df4236eda91382b90b7d312406211cf697"
)
sys.argv = ["fourteenth.py", *[str(base/f) for f in (
    "thirteenth.py twelfth.py rankzero_sixth.py rankzero_seventh.py "
    "eighth.py ninth.py tenth.py eleventh.py base205").split()]]
s = b.decode().split("\nassert len(last)==",1)[0]
old14, new15 = [], []

def replace(a,b):
    global s
    assert s.count(a)==1,a
    s=s.replace(a,b,1)

replace("exec(s)", """s=s.replace('else (0,1,6)):', 'else (9,)):')
s=s.replace('groups=(2,) if mode=="--probe14" else (1,) if mode=="--thin" else (1,0)',
            'groups=(2,)')
s=s.replace('                    zero8(Q,B,v1,raw,F,a,ctl,H2,units,checked8)',
            '                    visit(Q,B,v1,raw,F,a,ctl,H2,units,checked8)')
for a0,b0 in [
 ('"MOD = p**10"', '"MOD = p**11"'),
 ('nodes((1,)+(2,)*5,13)', 'nodes((1,)+(2,)*5,14)'),
 ('raw(line(e[0]),e[1:],14)', 'raw(line(e[0]),e[1:],15)'),
 ('t%p**14 for t in h', 't%p**15 for t in h'),
 ('len(C)==1848','len(C)==2640'),
 ('"range(1,7)"','"range(1,8)"'),
 ('t%p**10 for t in c','t%p**11 for t in c'),
 ('t%p**10 for t in f','t%p**11 for t in f'),
 ('items())%p**9','items())%p**10'),
 ('"%p**9 for j"','"%p**10 for j"'),
 ('raw(a,y,14)[0]','raw(a,y,15)[0]'),
]:
    assert a0 in s,a0
    s=s.replace(a0,b0)
needle='    ctl["stats"][B.rank,D.rank,H.rank,d,deg,n]+=1'
assert s.count(needle)==1
s=s.replace(needle,needle+'\\n    if old14: finish(a,X,q0,n,p**(25-3*B.rank-2*D.rank-H.rank))')
exec(s)""")
replace("f,x = raw(a,v,14)", "f,x = raw(a,v,15)")
replace("    n = sum(p**len(K) for _,K,*_ in blocks(lambda q:val(P,q,m),d,P,m))",
        "    n = p**11")
replace('    ctl["n14"] += n*p**(25-3*B.rank-2*D.rank-H.rank)', '''
    J=r.Frame(r.jacobian(P,(0,)*d,m),d)
    typ=(B.rank,D.rank,H.rank,d,max(map(sum,P)),J.rank,n,
         p**(25-3*B.rank-2*D.rank-H.rank))
    advance(typ,q0,P,V,U,moved,B,D,H,chi,ev)
    old14.append((typ,q0,tuple(sorted(P.items()))))
    ctl["n14"]+=n*typ[-1]
''')

def visit(Q,B,v,raw,F,a,ctl,H2,units,checked8):
    if tuple(t%p for t in v)==(8,10,3,0,5):
        zero8(Q,B,v,raw,F,a,ctl,H2,units,checked8)

def basis(n,i):
    return tuple({0:1} if j==i else {} for j in range(n))

def advance(typ,q0,P,V,U,moved,B,D,H,chi,ev):
    assert typ==(0,1,0,12,2,1,p**11,p**23)
    E=r.unit(12,11)
    assert P[E]==(7,0,0,0,0)
    assert all((not e[11] or e==E) and not any(c[1:])
               for e,c in P.items())
    T=tuple({1<<(6*j):1} for j in range(11))
    T+=({sum(z<<(6*j) for j,z in enumerate(e)):-8*c[0]%p
         for e,c in P.items() if e!=E and c[0]},)
    U=substitute(U,T)
    base=substitute(moved,T)
    eta=tuple({1<<(6*(11+j)):1} for j in range(4))
    assert H.right==[r.unit(4,j) for j in range(4)]
    zz=base[:chi]+plus(base[chi:],eta,p**5)
    U=plus(plus(U,substitute(V,zz),1),substitute(V,base),-1)
    c=solve(divide(proj(ev(U,p**10),B.left,p**10),p**9),D)
    U=plus(U,proj(c,list(zip(*B.right))),p**7)
    tail=ev(U,MOD)
    G=unpack(proj(divide(proj(tail,B.left,MOD),p**10),D.left,p),15)
    c=G.get((0,)*15,(0,)*5)
    E=r.unit(15,14)
    assert G[E]==(7,0,0,0,0)
    assert all((not e[14] or e==E) and (not sum(e) or not any(w[1:]))
               for e,w in G.items())
    assert not any(c[2:])
    q=c[1]
    assert tail[2]==({0:p**10*q} if q else {})
    a,b=(q0[0]+4*q0[1])%p,(q0[2]+2*q0[1])%p
    assert q==(a+b+3)*(a+4*b-3)%p
    if cert:
        def delta(U1):
            return plus(ev(U1,MOD),tail,-1)
        def W(f):
            return proj(proj(f,B.left,MOD),D.left,MOD)
        for i in range(5):
            assert not delta(plus(U,basis(5,i),p**7))[2]
        Vz=substitute(V,zz)
        for i in range(4):
            l=zz[:chi]+plus(zz[chi:],basis(4,i),p**6)
            U1=plus(plus(U,substitute(V,l),1),Vz,-1)
            assert not any(W(delta(U1)))
        for i in D.pivots:
            a1=tuple({0:c} if c else {} for c in B.right[i])
            f=delta(plus(U,a1,p**8))
            assert proj(divide(proj(f,B.left,MOD),p**10),D.ops,p)==({0:1},)
            assert not any(W(f))
    new15.append((q0,q,(a,b)))

def finish(a,X,origin,n,w):
    assert (a,X,origin)==((1,47,9,0),(41,32,3,0,5),(2,)+(0,)*8)
    assert n*w==p**33 and len(old14)==len(new15)==121
    assert len({ab for _,_,ab in new15})==121
    assert sum(t[-2]*t[-1] for t,_,_ in old14)==p**36
    assert r.digest(old14)==(
        "6258c51730aeea3c49cfc943b64cc992ceea19e0b6c906c37b1c21dc84e25851")
    h=r.digest([(q,c) for q,c,_ in new15])
    assert h=="5512a0d1293f37b4868bae2c1f6449856895c24bbd3a8dfdfee28755ef387665"
    n15=sum(c==0 for _,c,_ in new15)*p**37
    assert n15==21*p**37
    for v,c in [
        ((1378602084461,679501085,127205268,24813624,18062192),2),
        ((2098293175437,236657057,44301876,8644515,58580494),0),
    ]:
        _,x=raw(a,v,15)
        M=p**15
        f=F(x,M)
        assert len(f)==33 and all(t%p**14==0 for t in f) and f[28]==c*p**14
        if not c:
            assert not any(f)
        y=tuple(t%p**14 for t in x)
        z=F(y,M)
        cols=[r.divide(tuple((b-d)%M for b,d in
               zip(F(r.add(y,r.unit(32,i),p**14),M),z)),p**14)
               for i in range(32)]
        assert r.Frame(list(zip(*cols)),32).rank==27
        assert r.Frame(list(zip(*cols,r.divide(z,p**14))),33).rank==27+bool(c)
        print("original",r.digest(x),c)
    print("sheet",p**33,p**36,n15,h)
    raise SystemExit(0)

exec(s)
raise AssertionError("missing sheet")
