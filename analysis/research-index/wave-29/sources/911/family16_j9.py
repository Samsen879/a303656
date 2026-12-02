import sys
from hashlib import sha256
from pathlib import Path

if len(sys.argv) not in (4,5):
    raise SystemExit("usage: family16.py replay9_p16.py replay9_p15.py evidence771 [s]")
selected=set(range(11)) if len(sys.argv)==4 else {int(sys.argv.pop())}
assert selected <= set(range(11))
b=Path(sys.argv.pop(1)).read_bytes()
assert sha256(b).hexdigest()=="da53c4567ef892a5ebc60900695c69b80ac405b01d8377c5f8c049d6f23f8158"
b15=Path(sys.argv[1]).read_bytes()
assert sha256(b15).hexdigest()=="3185bc88d1d852e8daa880a48f6e56a2c58be12055be41ca49b244a608aa06a5"
sys.argv.append("--cert")
z=b.decode()
s=b15.decode()
fingerprints=("af92d55e63fec5149f9273af20d952a55438effeea04b65d37ce9d8883340ea1",
              "8f1395c58b6703dc5a82c5271ea54a15b4d16d1b8cfbe71b143b27883131e194",
              "f1ea9a77c6f621e6defcf10b22ce200e84009b9a1016e1a383d4e4900adf0243",
              "46045e674262adb2328fcb3ed543c15c24606372b5e604b57c41fed045d5782e",
              "d641940f35fcd770423dae7e8a453b8fe38aede284c64d1a2d90df582c94f988",
              "ee07fbfc1ce552ce39d6c5ebd5a958c70476521655c93edd92055deffb559a83",
              "1a99749cec7277fb95a3652faeed54e3ee8318e410f30ddbca5f8867f4e2d0b0",
              "d6dff6804fc7675ce440eabda5ced9fbd22dcb6dfcfae7cdf0ad1329aa3f49d0",
              "ffcf530f3a4e47f78992af378ee71c87d7eb075c7bfdece20eede0256696c88d",
              "5f5e23e794f53f56bd04553c3bac575cfbb1a1c45720b59087cb00971d8acb45",
              "50ed589f7ff3c3c424bc31ac3262cb587f7692074f655b846a780faa7103c5e6")
active=-1
done=[]
def begin(origin,P):
    global active
    h=r.digest(tuple(sorted(P.items())))
    if h not in fingerprints:
        return False
    active=fingerprints.index(h)
    s=active
    assert origin==((9*s*s+4*s+2)%11,s)+(0,)*7
    return s in selected

def labels(q):
    if active==4:
        u,v=q[0]-2*q[3],q[1]
        return ((u+3*v+9)%11,(9*v+3)%11)
    return ((q[0]+4*q[1])%11,(q[2]+2*q[1])%11)

def factors(a,b):
    s=active
    return ((a+b+3+8*s*(s+1))%11,(a+4*b+8+s*s+2*s)%11)

def covectors():
    w0=(7,5,1,0,None,4,3,10,8,9,6)[active]
    if w0 is None:
        return (1,1,1,9,9,9,7,8),(3,1,0,5,9,9,7,10)
    return ((w0,w0+1,w0-1,4*w0+10,9,9,7,2*w0+1),
            (4*w0+3,4*w0+4,4*w0,5*w0+8,9,9,7,8*w0))

tag="        fourteenth(Q,X,V,B,D,H,A,shifted,q,N1,chi,raw,F,a,ctl,ev)"
guard="        if begin(q0,P): "+tag.strip()
def repl(s,a,b):
    assert s.count(a)==1,a
    return s.replace(a,b)
s=repl(s,'cert = "--cert" in sys.argv','cert = True')
s=repl(s,"        for i in range(5):\n            assert not delta(plus(U,basis(5,i),p**7))[2]\n","")
s=repl(s,"            assert not any(W(delta(U1)))","            assert not any(W(delta(U1))) and not delta(U1)[2]")
s=repl(s,"            assert not any(W(f))","            assert not any(W(f)) and not f[2]")
s=repl(s,"return plus(ev(U1,MOD),tail,-1)",
        "return tuple(add(f,g,-1,p**11) for f,g in zip(ev(U1,p**11),tail))")
s=repl(s,"return proj(proj(f,B.left,MOD),D.left,MOD)",
        "return proj(proj(f,B.left,p**11),D.left,p**11)")
s=repl(s,"    J=r.Frame(r.jacobian(P,(0,)*d,m),d)",'''
    def W14(f):
        return proj(proj(f,B.left,p**10),D.left,p**10)
    hi14=ev(U,p**10)
    def delta14(Y):
        return tuple(add(f,g,-1,p**10) for f,g in zip(ev(Y,p**10),hi14))
    assert all(sum((e>>(6*j))&63 for j in range(chi,chi+4))<=1 for f in V for e in f)
    V0=substitute(V,moved)
    for j in range(4):
        moved1=moved[:chi]+plus(moved[chi:],basis(4,j),p**5)
        dy=plus(substitute(V,moved1),V0,-1)
        assert all(c%p**6==0 for f in dy for c in f.values())
        assert not any(W14(delta14(plus(U,dy,1))))
    for j in D.pivots:
        e=tuple({0:t} if t else {} for t in B.right[j])
        df=delta14(plus(U,e,p**7))
        assert proj(divide(proj(df,B.left,p**10),p**9),D.ops,p)==({0:1},)
        assert not any(W14(df))
    J=r.Frame(r.jacobian(P,(0,)*d,m),d)''')
s=repl(s,"needle='    ctl","s=s.replace("+repr(tag)+","+repr(guard)+")\nneedle='    ctl")
s=repl(s,"    a,b=(q0[0]+4*q0[1])%p,(q0[2]+2*q0[1])%p\n    assert q==(a+b+3)*(a+4*b-3)%p",
        "    a,b=labels(q0)\n    ell1,ell2=factors(a,b)\n    assert q==ell1*ell2%p")
s=repl(s,"    assert (a,X,origin)==((1,47,9,0),(41,32,3,0,5),(2,)+(0,)*8)",
        "    assert (a,X)==((1,47,9,0),(41,32,3,0,5))")
i=s.index("    assert r.digest(old14)==(")
j=s.index("    raise SystemExit(0)",i)
s=s[:i]+'''
    assert sum(c==0 for _,c,_ in new15)==21
    if active==1:
        assert r.digest([(q,c) for q,c,_ in new15])=="8dda8c48ce0285034b9b4cd8dc185bb88d1d678088063caac01f132910491b1f"
'''+s[j:]
z=repl(z,"s = file.read_text()","s = "+repr(s))
i=z.index("    if ab==(6,2):")
j=z.index("    if cert16:",i)
z=z[:i]+'''    x,y=factors(*ab)
    A,C=covectors()
    L0=tuple((y*u+x*v)%p for u,v in zip(A,C))+(0,)*10
    assert L==L0
    assert bool(any(L))==bool(x or y)
    if not any(L): assert not c
'''+z[j:]
z=repl(z,"\n            assert not any(W(delta(U1)))\n",
        "\n            assert not any(W(delta(U1))) and not delta(U1)[2]\n")
z=repl(z,"\n            assert not any(W(f))\n",
        "\n            assert not any(W(f)) and not f[2]\n")
z=repl(z,"p**(17-bool(any(L)))","p**16 if any(L) else p**17 if not c else 0")
z=repl(z,'+"check16(a,raw,F)\\n"+s[m.start():]',
         '+"check16(a,raw,F)\\n"+s[m.end():]')
i=z.index("def check16(")
j=z.index("\nexec(s)",i)
z=z[:i]+r'''
def check16(a,raw,F):
    assert len(top16)==len({row[1] for row in top16})==21
    M=[(q,ab,c,L,n) for q,ab,_,c,L,n in top16]
    n16=sum(row[-1]*p**23 for row in top16)
    assert n16==31*p**39
    join=next(ab for _,ab,c,L,n in M if not any(L))
    if active==4:
        C={q:c for q,c,_ in new15}
        q=(22,0,0,10)+(0,)*7
        v=(22,0,0,6)+(0,)*7
        assert C[q]==0 and C[v]==6
        assert (q[0]+4*q[1])%p==(v[0]+4*v[1])%p==0
        assert (q[2]+2*q[1])%p==(v[2]+2*v[1])%p==0
        print("LABEL-COLLISION",q,C[q],v,C[v])
    print("FAMILY16",active,join,r.digest(top16),r.digest(M),n16,flush=True)
    done.append((active,join,r.digest(top16),r.digest(M),n16))
    controls=[
        ((12988966694404,512550433,95951353,18717116,120727304),{14:5,15:10,28:2}),
        ((17509111791696,11715548393,2193193049,427790044,8397874237),{}),
        ((23277771707594,1941806305,363518653,70904053,1117075305),{}),
    ]
    for v,want in controls if active==1 else ():
        _,x=raw(a,v,16)
        f=F(x,p**16)
        assert len(f)==33 and not any(t%p**15 for t in f)
        assert {i:t//p**15 for i,t in enumerate(f) if t}==want
        for j in range(32):
            assert F(r.add(x,r.unit(32,j),p**15),p**16)[28]==f[28]
        print("RAW16",v,r.digest(x),want,x,flush=True)
    old14.clear()
    new15.clear()
    top16.clear()
    if {s for s,*_ in done}==selected:
        print("LEDGER16",r.digest(done),flush=True)
        raise SystemExit(0)
'''+z[j:]
exec(z)

