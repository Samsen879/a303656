wide15={}

def fifteenth(Q,X,V,B,D,H,U,shift,q0,N,chi,raw,F,a,ctl,ev):
    d = len(N)+len(H.right)
    U = restrict(U,q0,N)

    def project(P,m):
        return proj(proj(P,B.left,m),D.left,m)

    eta = solve(divide(project(ev(U,p**10),p**10),p**9),H)
    for j,w in enumerate(H.right):
        e = 1 << (6*(len(N)+j))
        eta = tuple(add(f,{e:c}) if c else f for f,c in zip(eta,w))

    base = restrict(shift,q0,N)
    moved = base[:chi]+plus(base[chi:],eta,p**5)
    U = plus(plus(U,substitute(V,moved),1),substitute(V,base),-1)
    c = solve(divide(proj(ev(U,p**10),B.left,p**10),p**9),D)
    U = plus(U,proj(c,list(zip(*B.right))),p**7)
    U = plus(U,solve(divide(ev(U,p**10),p**9),B),p**8)

    P = unpack(proj(divide(project(ev(U,MOD),MOD),p**10),H.left,p),d)
    m = len(H.left)
    assert max(map(sum,P),default=-1)==2
    z = (10,)*d
    f,x = raw(a,r.add(X,evalvec(U,z),p),15)
    assert not any(t%p**14 for t in F(x,p**15))
    carry = r.matvec(H.left,r.matvec(D.left,r.matvec(B.left,r.divide(f,p**14))))
    assert carry == val(P,z,m)

    assert (B.rank,D.rank,H.rank)==(0,0,2)
    n=sum(p**len(K) for _,K,*_ in blocks(lambda z:val(P,z,m),d,P,m))
    assert n==p**13
    wide15[a]=wide15.get(a,0)+n*p**23
    ctl['p15cert'].append((q0,tuple(sorted(P.items())),n))

import sys
from pathlib import Path
from hashlib import sha256

def fourteenth(Q, X, V, B, D, H, U, shift, q0, N, chi, raw, F, a, ctl, ev):
    d = len(N) + len(H.right)
    U = restrict(U, q0, N)

    def project(P, m):
        return proj(proj(P, B.left, m), D.left, m)

    eta = solve(divide(project(ev(U,p**9),p**9),p**8),H)
    for j,w in enumerate(H.right):
        e = 1 << (6*(len(N)+j))
        eta = tuple(add(f,{e:c}) if c else f for f,c in zip(eta,w))
    base = restrict(shift,q0,N)
    moved = base[:chi] + plus(base[chi:],eta,p**4)
    U = plus(plus(U,substitute(V,moved),1),substitute(V,base),-1)

    c = solve(divide(proj(ev(U,p**9),B.left,p**9),p**8),D)
    U = plus(U,proj(c,list(zip(*B.right))),p**6)
    U = plus(U,solve(divide(ev(U,p**9),p**8),B),p**7)

    P = unpack(proj(divide(project(ev(U,MOD),MOD),p**9),H.left,p),d)
    m = len(H.left)
    assert max(map(sum,P),default=-1) < p
    n=0
    for q,K,*_ in blocks(lambda q:val(P,q,m),d,P,m):
        n+=p**len(K)
        fifteenth(Q,X,V,B,D,H,U,moved,q,K,chi,raw,F,a,ctl,ev)

    # 每个终端块都用原图检验一个独立取值。
    z = (10,)*d
    v = r.add(X,evalvec(U,z),p)
    f,x = raw(a,v,15)
    assert f == tuple(p**4*t for t in Q(v))
    assert not any(t%p**13 for t in F(x,p**14))
    carry = r.matvec(H.left,r.matvec(D.left,r.matvec(B.left,r.divide(f,p**13))))
    assert carry == val(P,z,m)
    ctl["n14"] += n*p**(25-3*B.rank-2*D.rank-H.rank)

b = Path(sys.argv.pop(1)).read_bytes()
assert sha256(b).hexdigest() == (
    "f80d1282da8164e0d910abbdc9f848d76318236eef9ae2f8edab30407a6e8916"
)
sys.argv.insert(1,"--thin")
s = b.decode()
for old,new in [
    ('"MOD = p**9"', '"MOD = p**10"'),
    ('nodes((1,)+(2,)*5,12)', 'nodes((1,)+(2,)*5,13)'),
    ('raw(line(e[0]),e[1:],13)', 'raw(line(e[0]),e[1:],14)'),
    ('t%p**13 for t in h', 't%p**14 for t in h'),
    ('len(C)==1386', 'len(C)==1848'),
    ('t%p**9 for t in c', 't%p**10 for t in c'),
    ('t%p**9 for t in f', 't%p**10 for t in f'),
    ('items())%p**8', 'items())%p**9'),
    ('"%p**8 for j"', '"%p**9 for j"'),
    ('raw(a,y,13)[0]', 'raw(a,y,14)[0]'),
]:
    assert old in s
    s = s.replace(old,new)
anchor = '        n+=p**len(N1)\n        if "+" not in ctl:'
assert s.count(anchor)==1
s = s.replace(anchor,
    '        n+=p**len(N1)\n'
    '        fourteenth(Q,X,V,B,D,H,A,shifted,q,N1,chi,raw,F,a,ctl,ev)\n'
    '        if "+" not in ctl:')
s = s.split('\nh12,h13=',1)[0]
s = s.replace('else (1,0)','else (0,)').replace('if mode=="--thin" else (0,)','if False else (0,)')
s = s.replace('ctl.update(n9=0,n10=0,n11=0,n12=0,n13=0)',
              'ctl.update(n9=0,n10=0,n11=0,n12=0,n13=0,n14=0)')
s = s.replace('old,new=[],[]','old,new,last=[],[],[]')
s = s.replace('\n        if ctl["n12"]:',
              '\n        last.append((x,ctl["n12"],ctl["n13"],ctl["n14"]))'
              '\n        if ctl["n12"]:')
for old,new in [
    ('"MOD = p**10"', '"MOD = p**11"'),
    ('nodes((1,)+(2,)*5,13)', 'nodes((1,)+(2,)*5,14)'),
    ('raw(line(e[0]),e[1:],14)', 'raw(line(e[0]),e[1:],15)'),
    ('t%p**14 for t in h', 't%p**15 for t in h'),
    ('len(C)==1848', 'len(C)==2640'),
    ('"range(1,7)"', '"range(1,8)"'),
    ('t%p**10 for t in c', 't%p**11 for t in c'),
    ('t%p**10 for t in f', 't%p**11 for t in f'),
    ('items())%p**9', 'items())%p**10'),
    ('"%p**9 for j"', '"%p**10 for j"'),
    ('raw(a,y,14)[0]', 'raw(a,y,15)[0]'),
]:
    assert old in s
    s = s.replace(old,new)
s = s.replace("n14=0)", "n14=0,p15cert=[])")
s = s.replace('        if ctl["n12"]:',
              '        assert len(ctl["p15cert"])==22\n'
              '        print(j,r.digest(ctl["p15cert"]),flush=True)\n'
              '        if ctl["n12"]:')
# exec(s) 后，先保留上轮的 last 校验，再核对本轮：
# assert r.digest(sorted((*row,0) for row in last)) == (
#     "f5e922fe7e8fe4b05fbf1602084dc85df94acc958b7bfabc235bb39db683132c"
# )

exec(s)
assert len(last)==len({t[0] for t in last})==11
assert all(t[1:]==(2*p**34,2*p**35,2*p**36) for t in last)
assert r.digest(sorted(last))=="7ff184517d361b7f32fcbfc8ec36366320c9cde301335dd39dd7ab3a4476a136"
ledger=sorted((*t,wide15[(8,2+2*j,j,7)]) for j,t in enumerate(last))
assert all(t[-1]==2*p**37 for t in ledger)
assert r.digest(ledger)=="0a313b2e103a6a33e4b83a7583f29fac93edf3a86386a1231deb2fa4a6fe4d71"
Path("index12_p15_non_thin_ledger.txt").write_text(repr(ledger)+"\n")
print("p15 nonthin",sum(t[-1] for t in ledger),r.digest(ledger))
