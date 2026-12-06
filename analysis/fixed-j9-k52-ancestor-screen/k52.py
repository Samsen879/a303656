# k52.py
from pathlib import Path
import sys

prior = sys.argv[1]
src = Path(prior).read_text()
for a,b in [
    ("(551,292,53,10,5)", "(398,214,38,7,5)"),
    ("(44,22,55,55,33,2)", "(44,66,22,44,33,2)"),
    ("(4,2,5,15,3,2)", "(4,6,2,14,3,2)"),
    ('print("K51"', 'print("K52"'),
    ('env={"GROUP":g}', 'env={"GROUP":g,"chart_screens":[]}'),
]:
    assert a in src, a
    src=src.replace(a,b)
src=src.replace(
    "88412b15ec84c54fba1af2cd5cb30bbfd5743be353d748fd62a553f60a2f3f28",
    "891ada650fd24a5f305f1d38629a71d284253d7709df37e2f0ead0d71d01c710")

pre=r'''
    directions={tuple(N) for _,N,*_ in parts}
    (span0,)=directions
    normal=r.Frame(span0,d).right
    assert len({tuple(r.matvec(normal,q)) for q,*_ in parts})==len(parts)
    prepass={}
    if group<4:
        M=p**10
        assert tuple(map(tuple,B.left))==tuple(r.unit(6,j) for j in range(6))
        assert len(D.ops)==1
        pivot=proj(tail,D.ops,p**9)[0]
        direct=project(tail,M)[1]
        moved=divide(project(dirs[0],M),p**9)[1]
        def at0(P,q,m):
            return sum(c*prod(pow(t,(e>>(6*j))&63,m) for j,t in enumerate(q))
                       for e,c in P.items() if not e>>(6*d))%m
        T0=r.constant_translation(P,d,5,degrees_from=2)
        assert T0.rank==2
        W=r.Frame(T0.right,d).right
        assert len(W)==2
        lab={}
        for q,*_ in parts:
            r8=at0(pivot,q,p**9)
            c9=at0(direct,q,M)
            assert r8%p**8==c9%p**9==0
            c=(c9//p**9-(r8//p**8)*at0(moved,q,p))%p
            lam=tuple(r.matvec(W,q))
            assert q not in prepass and lam not in lab
            lab[lam]=prepass[q]=c
        assert len(lab)==p*p
        c0=lab[(0,0)]
        L=((lab[(1,0)]-c0)%p,(lab[(0,1)]-c0)%p)
        assert all(c==(c0+r.dot(L,l))%p for l,c in lab.items())
        cov=tuple(r.dot(L,col)%p for col in zip(*W))
        chart_screens.append((anc,q0,W,L,cov,c0))
'''
a=src.index("    if group<4:",src.index("receipt=r'''"))
b=src.index("    elif group==4:",a)
src=src[:a]+'''    if group<4:
        hist=Counter(prepass.values())
        target={("constant",(2,0,-1,-1,-1),j,0):n
                for j,n in hist.items() if j}
        if hist[0]:
            target[("radical",(2,-1,-1,-1,-1),0,p**11)]=hist[0]
'''+src[b:]

i=src.index('span("    row=(q0,h"')
src=src[:i]+"pre="+repr(pre)+r'''
patch("    tab=[]\n    bundle=[]",pre+"    tab=[]\n    bundle=[]")
patch("        f=val(G,z,5)","        f=val(G,z,5)\n"
      "        if group<4:assert deg[1]<=0 and f[1]==prepass[q]")
'''+src[i:]
src+=r'''
data=json.dumps(sorted(env["chart_screens"]),separators=(',',':')).encode()
print("SCREENS64",base64.b64encode(zlib.compress(data)).decode())
'''
sys.argv=sys.argv[1:]
exec(compile(src,"<K5(2)>","exec"),{})
