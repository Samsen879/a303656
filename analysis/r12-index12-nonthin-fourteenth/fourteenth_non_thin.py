from functools import lru_cache
from itertools import product
from math import comb, factorial, prod

@lru_cache(maxsize=128)
def top4_digit(Q, X):
    vals = {a: Q(r.add(X,a,p)) for a in r.indices(5,4)}
    ans = []
    for a in vals:
        if sum(a) != 4:
            continue
        inv = pow(prod(factorial(e) for e in a),-1,p**10)
        c = [0]*6
        for b in product(*(range(e+1) for e in a)):
            w = (-1)**(4-sum(b))*prod(comb(x,y) for x,y in zip(a,b))
            for i,t in enumerate(vals[b]):
                c[i] += w*t
        ans.append((a,tuple((inv*t % p**10)//p**9 for t in c)))
    return ans

def count_deleted(Q,X,U,P,B,D,H,d):
    R = tuple({} for _ in range(6))
    for a,cs in top4_digit(Q,X):
        v = {0:1}
        for i,k in enumerate(a):
            for _ in range(k):
                g = {}
                for e,c in v.items():
                    for f,t in U[i].items():
                        g[e+f] = (g.get(e+f,0)+c*t)%p
                v = {e:c for e,c in g.items() if c}
        for g,t in zip(R,cs):
            for e,c in v.items():
                g[e] = (g.get(e,0)+c*t)%p

    m = len(H.left)
    M = unpack(proj(proj(proj(R,B.left,p),D.left,p),H.left,p),d)
    M = {a:v for a,v in M.items() if any(v)}
    S = [i for i in range(d) if any(a[i] for a in M)]
    assert len(S)<=2
    J = r.jacobian(P,(0,)*d,m)
    free = [i for i in range(d) if i not in S]
    K = r.Frame([[row[i] for i in free] for row in J],len(free))
    assert K.rank==2
    n = 0
    for w in product(range(p),repeat=len(S)):
        z = [0]*d
        for i,t in zip(S,w):
            z[i] = t
        c = tuple((a-b)%p for a,b in zip(val(P,z,m),val(M,z,m)))
        n += K.solve(r.negative(c)) is not None
    return n*p**(len(free)-K.rank)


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
    n = sum(p**len(K) for _,K,*_ in blocks(lambda q:val(P,q,m),d,P,m))
    cuts=ctl.setdefault('deleted14',{})
    cuts[a]=cuts.get(a,0)+p**23*count_deleted(Q,X,U,P,B,D,H,d)

    # 每个终端块都用原图检验一个独立取值。
    z = (10,)*d
    v = r.add(X,evalvec(U,z),p)
    f,x = raw(a,v,14)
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
exec(s)
assert len(last)==len({row[0] for row in last})==11
assert all(row[1:]==(2*p**34,2*p**35,2*p**36) for row in last)
assert r.digest(sorted(last)) == "7ff184517d361b7f32fcbfc8ec36366320c9cde301335dd39dd7ab3a4476a136"
assert [ctl["deleted14"][(8,2+2*j,j,7)]//p**34 for j in range(p)] == [0,2,4,0,0,0,0,1,3,1,4]
Path('index12_p14_non_thin_ledger.txt').write_text(repr(last)+'\n')
print("non-thin",sum(row[3] for row in last),r.digest(sorted(last)))
