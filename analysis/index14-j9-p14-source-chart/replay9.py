import sys
from pathlib import Path
from hashlib import sha256

base = Path(sys.argv[1]).resolve()
b = (base/"fourteenth.py").read_bytes()
assert sha256(b).hexdigest() == (
    "37a7a6eb0d6f22ca90677c4a603331df4236eda91382b90b7d312406211cf697"
)
sys.argv = ["fourteenth.py", *[str(base/f) for f in (
    "thirteenth.py twelfth.py rankzero_sixth.py rankzero_seventh.py "
    "eighth.py ninth.py tenth.py eleventh.py base205").split()]]
s = b.decode().split("\nassert len(last)==",1)[0]
gates = []

def replace(a,b):
    global s
    assert s.count(a)==1,a
    s = s.replace(a,b,1)

replace("exec(s)", """s=s.replace('else (0,1,6)):', 'else (9,)):')
s=s.replace('groups=(2,) if mode=="--probe14" else (1,) if mode=="--thin" else (1,0)',
            'groups=(2,)')
s=s.replace('                    zero8(Q,B,v1,raw,F,a,ctl,H2,units,checked8)',
            '                    visit(Q,B,v1,raw,F,a,ctl,H2,units,checked8)')
needle='    ctl["stats"][B.rank,D.rank,H.rank,d,deg,n]+=1'
assert s.count(needle)==1
s=s.replace(needle,needle+'\\n    if gates: finish(a,X,q0,n,p**(25-3*B.rank-2*D.rank-H.rank),raw,F)')
exec(s)""")

replace('    ctl["n14"] += n*p**(25-3*B.rank-2*D.rank-H.rank)', '''
    w=p**(25-3*B.rank-2*D.rank-H.rank)
    J=r.Frame(r.jacobian(P,(0,)*d,m),d)
    typ=(B.rank,D.rank,H.rank,d,max(map(sum,P)),J.rank,n,w)
    assert typ==(0,1,0,12,2,1,p**11,p**23)
    assert P[r.unit(12,11)]==(7,0,0,0,0)
    assert all(not any(c[1:]) for c in P.values())
    assert all(e[11]==0 or e==r.unit(12,11) for e in P)
    gates.append((typ,q0,tuple(sorted(P.items()))))
    ctl["n14"]+=n*w
''')

def visit(Q,B,v,raw,F,a,ctl,H2,units,checked8):
    if tuple(t%p for t in v)==(8,10,3,0,5):
        zero8(Q,B,v,raw,F,a,ctl,H2,units,checked8)

def finish(a,X,q,n,w,raw,F):
    import ramified as original
    assert (a,X,q)==((1,47,9,0),(41,32,3,0,5),(2,)+(0,)*8)
    assert len(gates)==121 and n*w==p**33
    assert sum(t[-2]*t[-1] for t,_,_ in gates)==p**36
    assert r.digest(gates[0])==(
        "826b9cbf8b97be21bbcb2666017abb9b2d453dda6cd6ad0ab38494f045911556"
    )
    h = r.digest(gates)
    assert h=="6258c51730aeea3c49cfc943b64cc992ceea19e0b6c906c37b1c21dc84e25851"
    for j in range(p):
        x=raw((1,2+5*j,j,0),(0,)*5,2)[1]
        assert not any(F(x,p**2))
        assert all(x[8*i+6]%p==x[8*i+7]%p**2==0 for i in range(4))

    def C(x,M):
        y=[[original.k[i]]+list(x[8*i:8*i+8]) for i in range(4)]
        return original.residual(y,M,twist=1,full=True)[1][2]

    M=p**14
    for v,e,c in [
        ((113434101800,98792422475,18494459558,3607226744,50565212),14,0),
        ((234935449691,679501085,127205268,24813624,346582),13,7),
    ]:
        x=raw(a,v,e)[1]
        assert tuple(t%p**3 for t in x)==raw(a,(8,10,3,0,5),3)[1]
        f=F(x,M)
        assert len(f)==33 and all(t%p**e==0 for t in f)
        assert f[15]==c*p**13
        for i,d in enumerate((4,10,8,7)):
            row=31-i
            z=r.add(x,r.unit(32,8),p**(9+i))
            assert (F(z,M)[row]-f[row])%M==d*p**13
            z=r.add(z,r.unit(32,16),3*p**(9+i))
            assert F(z,M)[row]==f[row]
            assert F(tuple(t%p**(10+i) for t in x),M)[row]==f[row]
            assert C(x,M)[16-i]//p**(4-i)%p==(2,5,4,9)[i]
        print("control",r.digest(x),e,c)
    print("j9",len(gates),n*w,p**36,h)
    raise SystemExit(0)

exec(s)
raise AssertionError("j=9 source chart missing")
