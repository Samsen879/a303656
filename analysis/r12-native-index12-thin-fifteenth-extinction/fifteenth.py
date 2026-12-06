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
    assert max(map(sum,P),default=-1)==1
    z = (10,)*d
    f,x = raw(a,r.add(X,evalvec(U,z),p),15)
    assert not any(t%p**14 for t in F(x,p**15))
    carry = r.matvec(H.left,r.matvec(D.left,r.matvec(B.left,r.divide(f,p**14))))
    assert carry == val(P,z,m)

    J = r.Frame(r.jacobian(P,(0,)*d,m),d)
    b = val(P,(0,)*d,m)
    assert J.solve(r.negative(b)) is None
    cert = next(w for w in J.left if r.dot(w,b)%p)
    ctl["p15cert"].append((q0,tuple(sorted(P.items())),cert))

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
s = s.replace('else range(p)):', 'else (0,1,6)):',1)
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
              '        assert len(ctl["p15cert"])==44\n'
              '        print(j,r.digest(ctl["p15cert"]),flush=True)\n'
              '        if ctl["n12"]:')
# exec(s) 后，先保留上轮的 last 校验，再核对本轮：
# assert r.digest(sorted((*row,0) for row in last)) == (
#     "f5e922fe7e8fe4b05fbf1602084dc85df94acc958b7bfabc235bb39db683132c"
# )

exec(s)
assert len(last)==len({x for x,*_ in last})==3
assert all(t[1:]==(p**28,12*p**28,4*p**29) for t in last)
assert r.digest(sorted(t[:3] for t in last)) == (
    "e00aa13676451e2b5bd5f91802cdb7aab7a323f0421da9d21ec53aafd5171880"
)
assert r.digest(sorted(last)) == (
    "299690cf03c56b897666ab9873fdcdc6baa708efa9f59603df4f3645795be2b5"
)
print(sum(t[3] for t in last),r.digest(sorted(last)))
assert r.digest(sorted((*row,0) for row in last)) == "f5e922fe7e8fe4b05fbf1602084dc85df94acc958b7bfabc235bb39db683132c"
print("p15 extinction",r.digest(sorted((*row,0) for row in last)))
