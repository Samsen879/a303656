from functools import lru_cache
from hashlib import sha1
from itertools import product
from pathlib import Path
import sys

old, base = sys.argv[1:]
data = Path(old).read_bytes()
assert sha1(b"blob "+str(len(data)).encode()+b"\0"+data).hexdigest()==(
    "b0fddac5f1bcae14d9ed74ffa37da1752ea92b26")
pre = data.decode().split("\nrows7,ledger,witnesses,certificates =",1)[0]
left,rest = pre.split("\njet = {}\n",1)
marker = "\n@lru_cache(None)\ndef specialize(z):"
_,right = rest.split(marker,1)
P = {"__name__":"__main__", "__file__":old}
argv = sys.argv
try:
    sys.argv = [old,base]
    exec(compile(left+marker+right,old,"exec"),P)
finally:
    sys.argv = argv
for k in ("p","O","Z","r","F","digit","raw","nodes","ev","setup",
          "parents","comb","prod","quot"):
    globals()[k] = P[k]

Z2,Z3 = (0,)*2,(0,)*3
jet = {}
for u,a,b,*t in sorted(nodes((1,1,1)+(2,)*7,8),key=sum):
    f,_ = raw((u,a,b),t,9)
    key = (u,a,b,*t)
    jet[key] = tuple((x-y)%p**9 for x,y in zip(f,ev(jet,key,8)))
assert len(jet)==2783 and all(x%p**4==0 for c in jet.values() for x in c)

@lru_cache(None)
def spec(z):
    Q = {}
    for key,c in jet.items():
        v = prod(comb(x,i) for x,i in zip(z,key[:3]))
        if v:
            a = key[3:]
            Q[a] = tuple((x+v*y)%p**5 for x,y in
                         zip(Q.get(a,(0,)*8),r.divide(c,p**4)))
    return Q

def G(z,t):
    return tuple(x%p**5 for x in ev(spec(z),t,8))

P["G"] = G

def section8(z):
    J,t7,gate7,beta,cols = setup(z)
    Q,m = r.interpolate(lambda q:gate7(q,Z),4,6)
    assert m==5 and all(c[3:]==[0,0] for c in Q.values())
    W = []
    for i in range(4):
        V,_ = r.interpolate(lambda q:tuple((a-b)%p for a,b in
            zip(gate7(q,r.unit(4,i)),gate7(q,Z))),4,2)
        assert set(V)=={Z}
        W.append(tuple(V[Z]))
    assert W[2][1] and W[2][2:]==(0,0,0)
    assert W==[tuple(k*a%p for a in W[2]) for k in (2,2,1,1)]
    M = r.Frame(list(zip(*W)),4)
    assert M.rank==1 and tuple(M.left[1])==r.unit(5,2)
    P0 = {e:r.matvec(M.left,c) for e,c in Q.items()}
    b0 = P0.get(Z,(0,)*4)
    A = [P0.get(r.unit(4,i),(0,)*4)[0] for i in range(4)]
    B = [P0.get(r.unit(4,i),(0,)*4)[1] for i in range(4)]
    mu = P0.get((2,0,0,0),(0,)*4)[0]
    ell = (1,1,6,6)
    assert all(c[2:]==(0,0) for c in P0.values())
    for e in set(P0)|set(r.indices(4,2)):
        if sum(e)>=2:
            h = 0
            if sum(e)==2:
                i,j = [i for i in range(4) for _ in range(e[i])]
                h = mu*ell[i]*ell[j]*(1 if i==j else 2)%p
            assert P0.get(e,(0,)*4)==(h,0,0,0)
    N = r.Frame([A,B]+([ell] if mu else []),4)
    assert N.rank==(3 if mu else 2)

    @lru_cache(None)
    def lower(v):
        rhs = (-b0[0]-mu*v[0]**2,-b0[1],v[0]) if mu else (-b0[0],-b0[1])
        q = r.shift(N.solve(rhs),N.right,v[1:] if mu else v)
        s = M.solve(r.negative(gate7(q,Z)))
        assert s is not None
        return q,s

    @lru_cache(None)
    def section(v,w):
        q,s = lower(v)
        t = t7(q,r.shift(s,M.right,w))
        d = J.solve(r.negative(quot(z,t,3)))
        assert d is not None
        return t,d

    def t8(v,w,h):
        t,d = section(v,w)
        return r.add(t,r.shift(d,J.right,h),p**3)

    def gate9(v,w,h):
        return r.matvec(J.left,quot(z,t8(v,w,h),4))

    return J,M,t8,gate9,(z,mu,b0[:2],A,B,W[2]),(z,beta,cols)

record,old_coeff,old_aff,proofs,cert = [],[],[],[],[]
for z,X in parents:
    J,M,t8,gate9,coeff,aff = section8(z)
    old_coeff.append(coeff)
    old_aff.append(aff)
    b = gate9(Z2,Z3,Z)
    W = coeff[-1]
    for i,k in enumerate((2,2,1,1)):
        assert tuple((x-y)%p for x,y in
                     zip(gate9(Z2,Z3,r.unit(4,i)),b))==tuple(k*x%p for x in W)

    slopes0,constants = None,[]
    for v in product(range(p),repeat=2):
        T,m = r.interpolate(lambda w:gate9(v,w,Z),3,2)
        assert m==5 and all(c[3:]==[0,0] for c in T.values())
        Q = {a:r.matvec(M.left,c) for a,c in T.items()}
        assert all(not any(c) for a,c in Q.items() if sum(a)>1)
        b0 = Q.get(Z3,(0,)*4)
        slopes = [Q.get(r.unit(3,j),(0,)*4) for j in range(3)]
        if slopes0 is None:
            slopes0 = slopes
        assert slopes==slopes0
        constants.append((v,b0))

    L = r.Frame(list(zip(*slopes0)),3)
    assert L.rank==2 and all(c[2:]==(0,0) for c in slopes0)
    assert all(c[2:]==(0,0) for v,c in constants)
    w = L.solve(r.negative(constants[0][1]))
    h = M.solve(r.negative(gate9(Z2,w,Z)))
    assert not any(gate9(Z2,w,h))
    t = t8(Z2,w,h)
    eta = J.solve(r.negative(quot(z,t,4)))
    f,x = raw(z,r.add(t,eta,p**4),9)
    assert not any(f) and len(F(x,p**9))==33 and not any(F(x,p**9))
    assert tuple(u%p**2 for u in x)==X
    record.append((z,X,p**24))
    proofs.append((z,x))
    cert.append((z,slopes0,constants))
    print("positive",z,x)

    if z in ((1,0,3),(1,1,6)):
        f,y = raw(z,t8(Z2,Z3,Z),8)
        assert not any(f) and not any(F(y,p**8))
        assert tuple(u%p**2 for u in y)==X
        f,cols = digit(y,p**8)
        c = r.divide(f,p**8)
        assert c[29]=={(1,0,3):10,(1,1,6):9}[z]
        assert all(v[29]==0 for v in cols)
        assert r.Frame(list(zip(*cols)),32).solve(r.negative(c)) is None
        print("negative",z,c[29],y)

assert r.digest(old_coeff)==(
    "758da5d018693b4d5136ce61e401fe6f2a3520518d7deccd9d03e5c0e1f3d4c7")
assert r.digest(old_aff)==(
    "c1b67e5ce910b69e41d7176cde6cb4c139ca0fd50fc080ccd47411629bcbdab3")
assert r.digest(record)==(
    "c38a02fd47ccd33696c7fc7689b6f1c62bc9028f7f10d7dcbb63725255258c33")
assert r.digest(proofs)==(
    "a47e63c6086a0fbdb43dc6779246ae4eed1113322e3a10ac610ca996cdae5eff")
assert r.digest(cert)==(
    "845523dd9f8240ea18971591becf3db14b47d7949fba14810d5d260659909f32")
print("N9",sum(row[-1] for row in record))

