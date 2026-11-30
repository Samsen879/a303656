import sys
from pathlib import Path
from hashlib import sha256

f, ref = sys.argv.pop(1), sys.argv.pop(1)
b, rb = Path(f).read_bytes(), Path(ref).read_bytes()
assert sha256(b).hexdigest() == "beae55b6b964dcfced1e5f9278f90c7e6e3c15dfc03d73abc1b5402f05972ac5"
assert sha256(rb).hexdigest() == "16c33012c0756236231357730ef28d523c554a356379e37cf6dbd5e7c0ac6c05"
oracle = {}
exec(rb.decode().split("from hashlib import sha256")[0], oracle)

def cut(s,a,b,t):
    i=s.index(a)
    return s[:i]+t+s[s.index(b,i):]

text=cut(b.decode(),"fingerprints=(","tag=",'''
fingerprint="2f9780f7c818d35ec2dcd3328c319f8b78c7cf88e5cd41e27c85396cb79b1b2f"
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
''')
env={}
exec(compile(text.rsplit("\nexec(z)",1)[0],f,"exec"),env)
old=env["s"]
s=old.replace("(8,10,3,0,5)","(7,0,7,3,5)").replace(
    "(41,32,3,0,5)","(194,110,18,3,5)")
z=env["z"]
assert z.count("s = "+repr(old))==1
z=z.replace("s = "+repr(old),"s = "+repr(s),1)
s0=s
z=cut(z,"    x,y=factors(*ab)\n    A,C=covectors()","    if cert16:",'''
    x,y=factors(*ab)
    assert x*y%p==0
    A=(10,7,3,1,6,6,1,4)+(0,)*10
    C=(8,4,3,9,8,8,5,8)+(0,)*10
    assert L==tuple((y*a+x*b)%p for a,b in zip(A,C))
    if not (x or y):assert c==0
''')
tag='            U1=plus(plus(U,substitute(V,l),1),Vz,-1)'
j0=z.rindex(tag)
z=z[:j0]+z[j0:].replace(tag,tag+
    '\n            assert all(c%p**8==0 for g in plus(U1,U,-1) for c in g.values())',1)

z=z.replace("    top16.append(",'''    Z=(0,)*18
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
        assert not any(J[28])
        ranks=(r.Frame(J,32).rank,
               r.Frame([row+(v//p**15,) for row,v in zip(J,ff)],33).rank)
        assert ranks==(27,27 if pos else 28)
        print("RAW16",pos,q,ab,v,r.digest(x),ranks,
              [(j,y//p**15) for j,y in enumerate(ff) if y],x)

    if c and (False,) not in ctr:
        record(Z,False)
        ctr.add((False,))
    if (any(L) or not c) and (True,not any(L)) not in ctr:
        t=Z
        if any(L):
            j=next(j for j,l in enumerate(L) if l)
            t=r.add(t,r.unit(18,j),-c*pow(L[j],-1,p)%p)
        t=r.add(t,E,-8*val(G,t,5)[0]%p)
        assert not any(val(G,t,5))
        record(t,True)
        ctr.add((True,not any(L)))

    if not (x or y):
        terms=dict(zip(ev.__code__.co_freevars,
                       (c.cell_contents for c in ev.__closure__)))["terms"]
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
        print("QUINTIC",ab,out,flush=True)
    print("GATE16",q,ab,(x,y),c,L,flush=True)
    top16.append(''')

z=cut(z,"def check16(a,raw,F):","\nexec(s)",'''
def check16(a,raw,F):
    assert len(top16)==len({row[1] for row in top16})==21
    M=[(q,ab,c,L,n) for q,ab,_,c,L,n in top16]
    assert len(old14)==len(new15)==121 and len({ab for _,_,ab in new15})==121
    assert r.digest(sorted((q,ab,c) for q,c,ab in new15))=="e51fc12edcf6bb9bdff06a2705481d34c2eb26309dd7106bbd23ebfea4fffb3b"
    assert ctr=={(False,),(True,False),(True,True)}
    assert sum(n for *_,n in M)*p**23==31*p**39
    assert r.digest(top16)=="ed55b7681ea9d77b7bb52c6ef759e9590089718852b42a144599caefaa13a37a"
    assert r.digest(M)=="868caf08e82ae93bcb4f362ec542ba2fcccc41bfc8cb2bc2e40725a16fed6b10"
    print("COVER16",len(M),sum(n for *_,n in M)*p**23,
          r.digest(top16),r.digest(M),flush=True)
    raise SystemExit(0)
''')
sig='def visit(Q,B,v,raw,F,a,ctl,H2,units,checked8):'
assert s.count(sig)==1 and z.count("s = "+repr(s0))==1
s=s.replace(sig,sig+'\n    rawbox[:]=[a,raw,F]',1)
z=z.replace("s = "+repr(s0),"s = "+repr(s),1)
env.update(original=oracle["original"],rawbox=[],ctr=set())
exec(compile(z,"<K57 p16>","exec"),env)
