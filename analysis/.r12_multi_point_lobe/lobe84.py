from collections import defaultdict
from itertools import product
from math import gcd, isqrt, lcm, prod

from adhesion83 import oracle, owners
from frontier80 import N3, supports
from jointcap79 import guard, legal_labels, mass, remainder
from multiy78 import label
from window77 import D, GUARDS, frozen, panel, valuation

N84 = 55511151231259980715144684477243083687

def maximum(L,R,C):
    order = sorted(R,key=R.get,reverse=True)
    rows = defaultdict(dict)
    for (a,b),v in C.items():
        if v:
            rows[a][b] = v
    best = None
    visits = 0
    missing = object()
    for a,v in L.items():
        touched = rows[a]
        opts = list(touched.items())
        z = next((b for b in order if b not in touched),missing)
        if z is not missing:
            opts.append((z,0))
        for b,q in opts:
            visits += 1
            t = v+R[b]+q
            if best is None or t>best[0]:
                best = (t,a,b)
    return best,visits

def lobe(A,B,Q,w):
    assert None in Q and Q[None]==0
    oa,ob,oc = map(owners,(A,B,Q))
    wa = {c:mass(C,w) for c,C in Q.items()}
    order = sorted(wa,key=wa.get,reverse=True)
    top = order[0]
    La,Lb,Tr = (defaultdict(lambda:defaultdict(int)) for _ in range(3))
    seenA,seenB = defaultdict(set),defaultdict(set)
    for x,c in oc.items():
        q = w[x]
        if not q:
            continue
        a,b = oa.get(x),ob.get(x)
        if a is not None:
            La[a][c] += q
            seenA[c].add(a)
        if b is not None:
            Lb[b][c] += q
            seenB[c].add(b)
        if a is not None and b is not None:
            Tr[a,b][c] += q

    def opt(loss):
        best = None
        for c,t in loss.items():
            v = wa[c]-t
            if best is None or best[0]<v:
                best = (v,c)
        for c in order:
            if c not in loss:
                v = wa[c]
                if best is None or best[0]<v:
                    best = (v,c)
                break
        return best

    ha = {a:opt(La[a]) for a in A}
    hb = {b:opt(Lb[b]) for b in B}
    SA,SB = seenA[top],seenB[top]
    pairs = set(product(SA,SB))
    for a in SA:
        pairs.update((a,b) for b in seenB[ha[a][1]]-SB)
    for b in SB:
        pairs.update((a,b) for a in seenA[hb[b][1]]-SA)
    k = max(C.bit_count() for C in Q.values())
    assert len(pairs)<=3*k*k

    delta = {}
    for a,b in pairs:
        loss = defaultdict(int,La[a])
        for c,q in Lb[b].items():
            loss[c] += q
        for c,q in Tr[a,b].items():
            loss[c] -= q
        q = opt(loss)[0]-ha[a][0]-hb[b][0]+wa[top]
        if q:
            delta[a,b] = q
    return wa[top],ha,hb,delta,(k,len(pairs),len(delta))

def join(A,B,lobes,w):
    assert all(t>=0 for t in w)
    seen = 0
    u = {a:mass(m,w) for a,m in A.items()}
    v = {b:mass(m,w) for b,m in B.items()}
    oa,ob = owners(A),owners(B)
    raw = defaultdict(int)
    for i in oa.keys()&ob.keys():
        raw[oa[i],ob[i]] -= w[i]
    delta = defaultdict(int,raw)
    base = 0
    stats = []
    for Q in lobes:
        S = supports((Q,))[0]
        assert not (seen&S)
        seen |= S
        z,ha,hb,T,stat = lobe(A,B,Q,w)
        stats.append(stat)
        base += z
        for a,(q,_) in ha.items():
            u[a] += q-z
        for b,(q,_) in hb.items():
            v[b] += q-z
        for key,q in T.items():
            delta[key] += q
    best,count = maximum(u,v,delta)
    return base+best[0],best[1:],(base,u,v,delta,raw,stats,count)

def table_value(T,a,b):
    base,u,v,C,*_ = T
    return base+u[a]+v[b]+C.get((a,b),0)

def native(R):
    lim = ((1,39),(2,39),(3,25))
    assert N84<3+5**72
    for y,x in lim:
        assert remainder(N84,x,y)>0>=remainder(N84,x+1,y)
    F = tuple((x,y) for y,h in lim
              for x in sorted(frozen(0,h,N84,y,R,D,GUARDS)))
    guard(N84,F,R)
    assert len(F)==21 and F[:2]==((8,1),(14,1))
    V = prod(remainder(N84,*z) for z in F)
    rest = set(R)-set(GUARDS)
    g = gcd(V,prod(rest))
    pp = (331,44623,67,79)
    assert {p for p in rest if g%p==0}==set(pp)|{101}
    assert R[101][0]==101**2 and valuation(V,101)==1
    assert legal_labels(N84,F,101,101**2)[1]=={None:0}
    A,B,Q,S = (legal_labels(N84,F,p,R[p][0])[1] for p in pp)
    assert tuple(map(len,(A,B,Q,S)))==(11,8,8,8)

    w = (2,)+(1,)*20
    cap,ab,pkt = join(A,B,(Q,S),w)
    base,u,v,C,raw,stats,count = pkt
    assert cap==oracle((A,B,Q,S),w)==6
    assert (stats,count)==([(2,4,3),(1,0,0)],20)
    assert sum(bool(t) for t in C.values())==9
    assert prod(map(len,(A,B,Q,S)))==5632
    for a,b in product(A,B):
        assert table_value(pkt,a,b)==oracle(
            ({0:A[a]},{0:B[b]},Q,S),w)
    assert max(base+u[a]+v[b]+raw.get((a,b),0)
               for a,b in product(A,B))==7

    act = [i for i,z in enumerate(F)
           if all(remainder(N84,*z)%m for m,_,_ in R.values())]
    assert len(act)==16 and sum(w[i] for i in act)==17
    p = 10331
    assert p not in R and p%4==3 and all(p%k for k in range(2,isqrt(p)+1))
    assert 1 in act and valuation(remainder(N84,14,1),p)==1
    print("Native cap",cap,"winner",ab,"lobe stats",stats,"scores",count)

def lower_control(R):
    m = 2
    step = lcm(9,11,*(R[p][1] for p in GUARDS))
    xs = (tuple(14+i*step for i in range(2*m))
          +tuple(16+i*step for i in range(2*m))+(8,))
    assert len(set(xs))==4*m+1 and all(x%9 in D for x in xs)
    pp = (307,419,23)
    assert all(R[p][0]==p and p%4==3 for p in pp)
    mods = tuple(R[p][0] for p in GUARDS)+pp
    res = (tuple(N3%R[p][0] for p in GUARDS)
           +tuple(label(14,1,p) for p in pp))
    M = prod(mods)
    tau = sum(t*(M//p)*pow(M//p,-1,p) for p,t in zip(mods,res))%M

    # Exact unexpanded N = 3**(1+2*max(xs)) + 5**18 + delta.
    delta = 1+(tau-label(max(xs),1,M)-1)%M
    assert 1<=delta<=M
    def nmod(p):
        return (label(max(xs),1,p)+delta)%p

    assert tuple(map(nmod,mods))==res
    assert all(label(x,1,p)!=nmod(p) for x in xs for p in mods[:-3])
    def masks(p):
        T = {None:0}
        for i,x in enumerate(xs):
            t = label(x,1,p)
            T[t] = T.get(t,0)|(1<<i)
        K = T[nmod(p)].bit_count()
        assert all(t.bit_count()<=K for t in T.values())
        return T

    A,B,Q = map(masks,pp)
    assert len(A)==len(B)==len(xs)+1 and len(Q)==4
    w = (2,)*(2*m)+(1,)*(2*m)+(4*m-2,)
    _,_,T = join(A,B,(Q,),w)
    ai = tuple(label(xs[i],1,307) for i in range(4*m))
    bi = tuple(label(xs[i],1,419) for i in range(4*m))
    for i,j in product((*range(m),*range(2*m,3*m)),
                       (*range(m,2*m),*range(3*m,4*m))):
        assert not (A[ai[i]]&B[bi[j]])
        assert table_value(T,ai[i],bi[j])==max(
            mass(A[ai[i]]|B[bi[j]]|c,w) for c in Q.values())
    rectangles = 0
    for a0,a1,b0,b1 in product(range(m),range(2*m,3*m),
                               range(m,2*m),range(3*m,4*m)):
        c00,c01,c10,c11 = (table_value(T,ai[i],bi[j])
                           for i,j in ((a0,b0),(a0,b1),(a1,b0),(a1,b1)))
        assert c00+c11-c01-c10==2
        rectangles += 1
    assert rectangles==m**4==16
    print("Arithmetic lower control",step,delta,rectangles,"rectangles")

if __name__=="__main__":
    R = panel()
    native(R)
    lower_control(R)
    print("PASS")
