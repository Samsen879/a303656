# k53.py
from pathlib import Path
from hashlib import sha256
import sys

parent, prior, ancestor, stack, group = sys.argv[1:]

def get(name, sha):
    b = Path(name).read_bytes()
    assert sha256(b).hexdigest() == sha
    return b.decode()

s = get(parent, "e46a5075d5d6f7df10fcca7b5c946a2ff53f363441847e5bc8735220b6077d92")
get(prior, "70844bc8bf5c9526d11a9f5a2b41c5d774ed29bbfd33abbb21a01c296d7ca893")
for a,b in [
    ("(551,292,53,10,5)", "(245,136,23,4,5)"),
    ("88412b15ec84c54fba1af2cd5cb30bbfd5743be353d748fd62a553f60a2f3f28",
     "1ac2ef77fa2eee0648f6ee80ee7f0f70fc917a7ae49536524b8eaf2de9d31b61"),
    ("(77,(15,0,0,7,0,0,0))", "(55,(10,0,2,0,0,0,0))"),
    ("(44,22,55,55,33,2)", "(33,33,55,55,33,2)"),
    ("(4,2,5,15,3,2)", "(3,3,15,5,3,2)"),
]:
    assert a in s
    s = s.replace(a, b)

probe = r'''    prepass={}
    if group<4:
        M=p**10
        assert tuple(map(tuple,B.left))==tuple(r.unit(6,j) for j in range(6))
        assert len(D.ops)==1
        pivot=proj(tail,D.ops,p**9)[0]
        direct=project(tail,M)[1]
        moved=divide(project(dirs[0],M),p**9)[1]
        assert not moved
        def at0(P,q,m):
            return sum(c*prod(pow(t,(e>>(6*j))&63,m) for j,t in enumerate(q))
                       for e,c in P.items() if not e>>(6*d))%m
        def data(q):
            R,C=at0(pivot,q,p**9),at0(direct,q,M)
            J=at0(moved,q,p)
            assert R%p**8==C%p**9==0
            return R//p**8,C//p**9,J,(C//p**9-R//p**8*J)%p
        T0=r.constant_translation(P,d,5,degrees_from=2)
        W0=r.Frame(T0.right,d).right
        assert T0.rank==2 and len(W0)==2
        lab={}
        for q,*_ in parts:
            lam=tuple(r.matvec(W0,q))
            assert q not in prepass and lam not in lab
            lab[lam]=prepass[q]=data(q)[-1]
        assert len(lab)==p*p
        c0=lab[(0,0)]
        L=((lab[(1,0)]-c0)%p,(lab[(0,1)]-c0)%p)
        assert all(c==(c0+r.dot(L,lam))%p for lam,c in lab.items())
        cov=tuple(r.dot(L,col)%p for col in zip(*W0))
        chart_screens.append((anc,q0,W0,L,cov,c0))
        if anc not in EX:
            EX.add(anc)
            q,N,*_=next(qp for qp in parts if not any(L) or prepass[qp[0]])
            w=r.add(q,N[0],1)
            A1,B1,J1,c=data(q)
            assert data(w)[-1]==c
            e=tuple({0:b} if b else {} for b in B.right[D.pivots[0]])
            y=ev(plus(U,e,p**6),M)
            R=at0(proj(y,D.ops,p**9)[0],q,p**9)
            C=at0(project(y,M)[1],q,M)
            assert R%p**8==C%p**9==0
            assert (R//p**8,C//p**9)==((A1+1)%p,(B1+J1)%p)
            if (anc[2][0],anc[-1][0]) in ((30,10),(30,15)):
                k=-B1*pow(A1,-1,p)%p
                assert (B1+k*A1)%p==0 and (-A1*(J1+k))%p==c!=0
            W1=[tuple((a+3*b)%p for a,b in zip(*W0)),tuple(2*b%p for b in W0[1])]
            L1=(L[0],(L[1]-3*L[0])*pow(2,-1,p)%p)
            assert all((c0+r.dot(L1,r.matvec(W1,t)))%p==v
                       for t,v in prepass.items())
            print("COORD",anc,q0,q,w,data(q),data(w),L,L1,flush=True)
'''
needle = 'span("        def g(e,j):","        for positive in",gate)'
assert s.count(needle) == 1
s = s.replace(needle, needle + r'''
patch("def inspect13(", "EX=set()\nchart_screens=[]\ndef inspect13(")
patch("    tab=[]\n    bundle=[]", probe+"    tab=[]\n    bundle=[]")
patch("        J=r.jacobian(G,z,5)", "        if group<4:assert deg[1]<=0 and f[1]==prepass[q]\n        J=r.jacobian(G,z,5)")
''')
sys.argv = [parent, prior, ancestor, stack, group]
env = {"probe":probe}
exec(compile(s,parent,"exec"),env)
S = env["env"]["chart_screens"]
print("SCREENS64",env["base64"].b64encode(env["zlib"].compress(
      env["json"].dumps(sorted(S),separators=(",",":")).encode())).decode())
