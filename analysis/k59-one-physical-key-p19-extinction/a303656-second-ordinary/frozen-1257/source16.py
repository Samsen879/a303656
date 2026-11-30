import sys
from pathlib import Path
from hashlib import sha256
representative_only="--representatives-only" in sys.argv
if representative_only:
    sys.argv.remove("--representatives-only")
f=sys.argv.pop(1)
b=Path(f).read_bytes()
assert sha256(b).hexdigest()=="beae55b6b964dcfced1e5f9278f90c7e6e3c15dfc03d73abc1b5402f05972ac5"
ref=sys.argv.pop(1)
refb=Path(ref).read_bytes()
assert sha256(refb).hexdigest()=="16c33012c0756236231357730ef28d523c554a356379e37cf6dbd5e7c0ac6c05"
oracle={}
exec(refb.decode().split("from hashlib import sha256")[0],oracle)
text=b.decode()
def cut(s,a,b,t):
    i=s.index(a)
    return s[:i]+t+s[s.index(b,i):]
text=cut(text,"fingerprints=(", "tag=",r'''fingerprint="2f9780f7c818d35ec2dcd3328c319f8b78c7cf88e5cd41e27c85396cb79b1b2f"
active=0
done=[]
def begin(origin,P):
    if r.digest(tuple(sorted(P.items())))!=fingerprint:
        return False
    assert origin==(9,)+(0,)*8
    return True
def labels(q):
    W=((8,7,6,6,6,1,0,0,0,0,0),(0,5,1,0,0,0,1,0,0,0,0))
    return tuple(r.matvec(W,q))
def factors(a,b):
    return ((a-5)%11,(5*(a-5)+3*(b-7))%11)
'''.replace('\\"','"'))

# Execute the frozen parent launcher only up to its final source execution.
env={}
exec(compile(text.rsplit("\nexec(z)",1)[0],f,"exec"),env)
s=env["s"].replace("(8,10,3,0,5)","(7,0,7,3,5)").replace("(41,32,3,0,5)","(194,110,18,3,5)")
z=env["z"]
old=env["s"]
assert z.count("s = "+repr(old))==1
z=z.replace("s = "+repr(old),"s = "+repr(s),1)
s0=s
z=cut(z,"    x,y=factors(*ab)\n    A,C=covectors()", "    if cert16:", '''    x,y=factors(*ab)
    assert x*y%p==0
    V1=(10,7,3,1,6,6,1,4)+(0,)*10
    V2=(8,4,3,9,8,8,5,8)+(0,)*10
    assert L==tuple((y*a+x*b)%p for a,b in zip(V1,V2))
    if not (x or y):assert c==0
''')
a0='            U1=plus(plus(U,substitute(V,l),1),Vz,-1)'
j0=z.rindex(a0)
z=z[:j0]+z[j0:].replace(a0, a0+'\n            assert all(c%p**8==0 for g in plus(U1,U,-1) for c in g.values())',1)
z=z.replace("    top16.append(",'''    mat=((704,704,451,132,583),(22,22,154,110,1111),
         (814,814,858,803,209),(66,66,220,1298,1155),(363,363,1210,484,363))
    vv=(0,1,2,3,7)
    assert all({e:n%p**3 for e,n in f.items() if e and n%p**3}==
               {1<<(6*j):t for j,t in zip(vv,rows)}
               for f,rows in zip(U,mat))
    assert not L[4]==0 or ab==(5,7)
    print("BALL",q[:3],ab,tuple((x+p*f.get(0,0))%p**4 for x,f in zip((194,110,18,3,5),U)),flush=True)
    Z=(0,)*18
    def reconstructed(t):
        a,raw,F=rawbox
        v=r.add((194,110,18,3,5),evalvec(U,t),p)
        f,x=raw(a,v,16)
        ff=original(x,p**16)
        assert len(ff)==33 and tuple(ff)==F(x,p**16) and not any(g%p**15 for g in ff)
        fv=tuple(sum(c*prod(tj**((e>>(6*j))&63) for j,tj in enumerate(t))
                     for e,c in g.items())%p**12 for g in tail)
        assert f==tuple(p**4*j for j in fv)
        assert r.matvec(D.left,r.matvec(B.left,r.divide(f,p**15)))==val(G,t,5)
        return v,f,x,ff
    def record(t,pos):
        a,raw,F=rawbox
        v,f,x,ff=reconstructed(t)
        if pos:
            c0=r.divide(f,p**15)
            v=r.shift(v,B.right,D.solve(r.negative(r.matvec(B.left,c0))),p**10)
            _,x=raw(a,v,16)
            ff=original(x,p**16)
            assert not any(ff) and tuple(ff)==F(x,p**16)
        J=list(zip(*(tuple((u-v)%p**16//p**15 for u,v in zip(original(
                r.add(x,r.unit(32,j),p**15),p**16),ff)) for j in range(32))))
        ranks=(r.Frame(J,32).rank,r.Frame([row+(v//p**15,) for row,v in zip(J,ff)],33).rank)
        assert ranks==(27,27 if pos else 28)
        if pos:print("PACK",(q[:3],ab,v,r.digest(x)),flush=True)
    if c and (False,) not in ctr:
        record(Z,False)
        ctr.add((False,))
    if any(L) or not c:
        t=Z
        if any(L):
            j=next(j for j,l in enumerate(L) if l)
            t=r.add(t,r.unit(18,j),-c*pow(L[j],-1,p)%p)
        t=r.add(t,E,-8*val(G,t,5)[0]%p)
        assert not any(val(G,t,5))
        record(t,True)
        ctr.add((True,not any(L)))
    if not (x or y):
        terms=dict(zip(ev.__code__.co_freevars,(c.cell_contents for c in ev.__closure__)))["terms"]
        assert all(len(E)<=5 for E,b,h in terms)
        out=tuple({} for _ in range(6))
        for E,b,h in terms:
            if len(E)!=5:continue
            assert all(c%p**11==0 for c in b)
            a={0:1}
            for j in E:a=mul(a,U[j],p)
            out=tuple(add(g,a,(c//p**11)%p,p) for g,c in zip(out,b))
        assert out==tuple({0:c} if c else {} for c in (1,9,1,0,3,8))
        assert c==0 and not any(L)
        print("QUINTIC-COEFFICIENTS",ab,out,flush=True)
    if (not x and not y) or (x,y) in ((0,1),(1,0)):
        from math import comb, factorial
        vals=tuple(f.get(0,0) for f in U)
        fifth=tuple({} for _ in range(6))
        for m in range(6):
            v0=tuple({0:m*k%MOD} for k in vals)
            fifth=plus(fifth,ev(v0,MOD),(-1)**(5-m)*comb(5,m)*pow(factorial(5),-1,MOD))
        assert all(all(c%p**11==0 for c in g.values()) for g in fifth)
        print("QUINTIC",ab,(x,y),tuple(g.get(0,0)//p**11 for g in fifth),flush=True)
    if x or y:
        v0=r.unit(18,0)
        t0=r.add(Z,v0,-c*pow(L[0],-1,p)%p)
        t0=r.add(t0,E,-8*val(G,t0,5)[0]%p)
        assert not any(val(G,t0,5))
        Ut=evalvec(U,t0)
        I0={1:1,64:1,4096:7,262144:5,4398046511104:111}
        J0={4096:1,262144:7,4398046511104:9}
        I0[0]=-sum(t0[j]*v for j,v in zip((0,1,2,3,7),(1,1,7,5,111)))
        J0[0]=-sum(t0[j]*v for j,v in zip((2,3,7),(1,7,9)))
        D0={}
        for row,w in [(U[1],1),(U[2],1),(U[3],2),(I0,-p*88),(J0,-p*p*22)]:
            for ee,rr in row.items():D0[ee]=D0.get(ee,0)+w*rr
        D0[0]=D0.get(0,0)-Ut[1]-Ut[2]-2*Ut[3]
        assert all(v%p**3==0 for v in D0.values())
        gg={ee:(rr//p**3+7*I0.get(ee,0)+5*J0.get(ee,0))%p for ee,rr in D0.items()}
        assert set(I0)|set(J0) <= set(gg)
        assert not any(((ee>>(6*17))&63) and rr for ee,rr in gg.items())
        Y=list({1<<(6*j):1} for j in range(18))
        Y[4]={0:-c*pow(L[4],-1,p)%p, **{1<<(6*j):-L[j]*pow(L[4],-1,p)%p for j in range(18) if j!=4 and L[j]}}
        ff=substitute((gg,),Y)[0]

        assert not any(rr%p for rr in ff.values()), q
        sheets.add(q)
        print("SHEET",q[:3],ab,{},flush=True)
    if x and every_key:
        # Choose field representatives for all (I,J) in the physical module.
        from itertools import product
        from hashlib import sha256
        reps={}
        for a,b,d,e in product(range(2*p-1),range(p),range(p),range(p)):
            ij=((a+7*b+5*d+111*e)%p**2,(b+7*d+9*e)%p)
            r0=min(a,p-1)
            reps.setdefault(ij,(r0,a-r0,b,d,e))
        assert len(reps)==p**3
        root_hash=sha256()
        for ij,tt in sorted(reps.items()):
            t=[0]*18
            for idx,digit in zip((0,1,2,3,7),tt):
                t[idx]=digit
            t[4]=-(c+sum(a*b for a,b in zip(L,t)))*pow(L[4],-1,p)%p
            t[17]=-8*val(G,t,5)[0]%p
            assert not any(val(G,t,5)), (q,ij)
            a,raw,F=rawbox
            u=r.add((194,110,18,3,5),evalvec(U,t),p)
            f,_=raw(a,u,16)
            correction=D.solve(r.negative(r.matvec(B.left,r.divide(f,p**15))))
            u=r.shift(u,B.right,correction,p**10)
            f,coords=raw(a,u,16)
            assert not any(f) and len(coords)==32
            ff=tuple(original(coords,p**16))
            assert not any(ff) and ff==F(coords,p**16), (q,ij)
            ball=tuple(v%p**4 for v in u)
            assert ball not in actual_keys, (q,ij,ball)
            actual_keys.add(ball)
            root_hash.update((repr((ball,coords))+"\\n").encode())
        print("ALLROOTS",q[:3],len(reps),root_hash.hexdigest(),flush=True)
    top16.append(''')
z=cut(z,"def check16(a,raw,F):","\nexec(s)",r'''def check16(a,raw,F):
    assert len(top16)==len({row[1] for row in top16})==21
    M=[(q,ab,c,L,n) for q,ab,_,c,L,n in top16]
    assert len(old14)==len(new15)==121 and len({ab for _,_,ab in new15})==121
    assert r.digest(sorted((q,ab,c) for q,c,ab in new15))=="e51fc12edcf6bb9bdff06a2705481d34c2eb26309dd7106bbd23ebfea4fffb3b"
    print("OLD15",r.digest([(q,c) for q,c,_ in new15]),sum(c==0 for _,c,_ in new15)*p**37)
    assert sum(n for *_,n in M)*p**23==31*p**39
    assert r.digest(top16)=="ed55b7681ea9d77b7bb52c6ef759e9590089718852b42a144599caefaa13a37a"
    assert r.digest(M)=="868caf08e82ae93bcb4f362ec542ba2fcccc41bfc8cb2bc2e40725a16fed6b10"
    assert len(sheets)==20
    if every_key:
        assert len(actual_keys)==13310
        from hashlib import sha256
        print("ACTUAL_KEY_SHA",sha256(repr(sorted(actual_keys)).encode()).hexdigest(),flush=True)
    print("COVER16", len(M),sum(n for *_,n in M)*p**23,r.digest(top16),r.digest(M),flush=True)
    raise SystemExit(0)
''')
s=s.replace('def visit(Q,B,v,raw,F,a,ctl,H2,units,checked8):','def visit(Q,B,v,raw,F,a,ctl,H2,units,checked8):\n    rawbox[:]=[a,raw,F]')
# Rewrite the embedded p15 text once more after adding the low chart hook.
old=s0
assert z.count("s = "+repr(old))==1
z=z.replace("s = "+repr(old),"s = "+repr(s),1)
env.update(original=oracle["original"], rawbox=[], ctr=set(),
           sheets=set(),actual_keys=set(),every_key=not representative_only)
exec(compile(z,"<K57 p16>","exec"),env)
