from collections import Counter, defaultdict
from itertools import product
from math import isqrt, prod


def owners(row, w):
    assert None in row and not row[None]
    out = {}
    for a, S in row.items():
        for i in S:
            assert 0 <= i < len(w) and i not in out
            out[i] = a
    return {i:a for i,a in out.items() if w[i]}


def mass(S, w):
    return sum(w[i] for i in S)


def menus(Q, left, right, w):
    result, used = [], set()
    for C in Q:
        owners(C, w)
        literal = set().union(*C.values())
        assert not (used & literal)
        used.update(literal)
        order = sorted(C,key=lambda c:mass(C[c],w),reverse=True)
        counts = Counter(),Counter()
        worst = [0,0]
        for k,c in enumerate(order,1):
            for j,side in enumerate((left,right)):
                for a in {side[i] for i in C[c] if i in side}:
                    counts[j][a] += 1
                    worst[j] = max(worst[j],counts[j][a])
            if k > sum(worst):
                break
        result.append(tuple(C[c] for c in order[:k]))
    return result


def fixed_side(F, B, owner, menu, w):
    # Return a score for every B label with F already selected.
    val = {b:mass(S-F,w) for b,S in B.items()}
    base = mass(F,w)
    for choices in menu:
        weight, down = [], defaultdict(Counter)
        for j,C in enumerate(choices):
            U = C-F
            weight.append(mass(U,w))
            for i in U:
                if i in owner:
                    down[owner[i]][j] += w[i]
        order = sorted(range(len(weight)),key=weight.__getitem__,reverse=True)
        peak = weight[order[0]]
        base += peak
        for b,L in down.items():
            untouched = next((weight[j] for j in order if j not in L),0)
            val[b] += max(untouched,max(weight[j]-v for j,v in L.items()))-peak
    return {b:v+base for b,v in val.items()}


def pair_cap(u, v, penalty, ca, cb):
    # Equal finite colors are delegated to the local blocks.
    order = sorted(v,key=v.get,reverse=True)
    jump = list(range(1,len(order)+1))
    for j in range(len(order)-2,-1,-1):
        if cb.get(order[j])==cb.get(order[j+1]):
            jump[j] = jump[j+1]
    best = -1
    for a,score in u.items():
        own = ca.get(a)
        H = penalty.get(a,{})
        j = 0
        while j < len(order):
            b = order[j]
            if own is not None and own==cb.get(b):
                j = jump[j]
            elif b in H:
                j += 1
            else:
                best = max(best,score+v[b])
                break
        for b,d in H.items():
            if b in v and (own is None or own!=cb.get(b)):
                best = max(best,score+v[b]-d)
    return best


def overlaps(oa, ob, U, w):
    cost = defaultdict(Counter)
    for i in (oa.keys() & ob.keys())-U:
        cost[oa[i]][ob[i]] += w[i]
    return cost


def join(A, B, Q, w, blocks=None):
    assert all(isinstance(t,int) and t>=0 for t in w)
    oa, ob = owners(A,w), owners(B,w)
    menu = menus(Q,oa,ob,w)
    p = [max(mass(C,w) for C in S) for S in menu]
    peak = sum(p)
    # Rank-certified support. Zero-weight memberships have no effect.
    def touches(side):
        out = defaultdict(set)
        for j,S in enumerate(menu):
            for C in S:
                for i in C:
                    if i in side:
                        out[side[i]].add(j)
        return out

    left,right = touches(oa),touches(ob)
    if blocks is None:
        # Merge lobe indices co-read by any single separator label.
        parent = list(range(len(Q)))

        def root(j):
            while parent[j]!=j:
                parent[j] = parent[parent[j]]
                j = parent[j]
            return j

        for T in (*left.values(),*right.values()):
            j = min(T)
            for k in T:
                parent[root(k)] = root(j)
        cc = defaultdict(list)
        for j in range(len(Q)):
            cc[root(j)].append(j)
        blocks = tuple(map(tuple,cc.values()))
    assert all(blocks) and sorted(j for C in blocks for j in C)==list(range(len(Q)))
    col = {j:k for k,C in enumerate(blocks) for j in C}

    def separate(side, reads):
        group, cut = {}, []
        for a in side:
            S = {col[j] for j in reads.get(a,())}
            if len(S)>1:
                cut.append(a)
            else:
                group[a] = next(iter(S),None)
        return group,cut

    ca, cut_a = separate(A,left)
    cb, cut_b = separate(B,right)
    u = fixed_side(set(),A,oa,menu,w)
    v = fixed_side(set(),B,ob,menu,w)
    penalty = overlaps(oa,ob,set(),w)
    # Both solo tables include the lobe peaks, so subtract them once.
    cross = pair_cap({a:u[a] for a in ca},{b:v[b] for b in cb},
                     penalty,ca,cb)-peak
    local, fixed = {}, {}
    LA, LB = defaultdict(dict), defaultdict(dict)
    for a,k in ca.items():
        if k is not None:
            LA[k][a] = A[a]
    for b,k in cb.items():
        if k is not None:
            LB[k][b] = B[b]
    visits = 0
    for k,C in enumerate(blocks):
        la,lb = LA[k],LB[k]
        if not la or not lb:
            continue
        la[None], lb[None] = set(),set()
        xa, xb = owners(la,w),owners(lb,w)
        outside = peak-sum(p[j] for j in C)
        best = -1
        for choice in product(*(menu[j] for j in C)):
            U = set().union(*choice)
            t = pair_cap({a:mass(S-U,w) for a,S in la.items()},
                         {b:mass(S-U,w) for b,S in lb.items()},
                         overlaps(xa,xb,U,w),{},{})
            best = max(best,outside+mass(U,w)+t)
            visits += 1
        local[k] = best
    for a in cut_a:
        fixed['A',a] = max(fixed_side(A[a],B,ob,menu,w).values())
    for b in cut_b:
        fixed['B',b] = max(fixed_side(B[b],A,oa,menu,w).values())
    cap = max([cross,*local.values(),*fixed.values()])
    return cap,(blocks,tuple(map(len,menu)),cross,local,fixed,visits),menu


def oracle(A, B, Q, w, cartesian=False):
    if cartesian:
        tails = [set().union(*T) for T in product(*(C.values() for C in Q))]
    z = {}
    for a,b in product(A,B):
        U = A[a]|B[b]
        if cartesian:
            z[a,b] = max(mass(U|T,w) for T in tails)
        else:
            z[a,b] = mass(U,w)+sum(max(mass(S-U,w) for S in C.values()) for C in Q)
    return z


GM = {7:7,19:19,11:11,151:151,163:163,31:31,271:271,251:251,
      2251:2251,131:131,491:491,5:25,29:841}
N0 = 55511151231259980715144679934730566837
D = {5,7,8}


def label(x,y,m):
    return (3*pow(9,x,m)+pow(5,18*y,m))%m


def labels(F,m,K):
    row = {None:set()}
    for i,(x,y) in enumerate(F):
        row.setdefault(label(x,y,m),set()).add(i)
    return {a:S for a,S in row.items()
            if all(t <= K[y] for y,t in Counter(F[i][1] for i in S).items())}


def vp(n,p):
    assert n > 0
    e = 0
    while n%p == 0:
        n //= p
        e += 1
    return e


def prime(p):
    return p>=2 and all(p%d for d in range(2,isqrt(p)+1))


def arith(n, rows):
    assert (n%133,n%25,n%841)==(130,12,592)
    F = []
    for y,h in enumerate((39,39,25),1):
        s = 5**(18*y)
        assert 3**(1+2*h)+s < n <= 3**(3+2*h)+s
        F += [(x,y) for x in range(h+1) if x%9 in D
              and all(label(x,y,m)!=n%m for m in GM.values())]
    assert n < 3+5**72
    remainders = [n-3**(1+2*x)-5**(18*y) for x,y in F]
    T, K = [], []
    actual = set()
    for p in rows:
        assert prime(p)
        e = 1+(p%4==1)
        m = p**e
        k = {y:sum(vp(r,p) for (_,z),r in zip(F,remainders) if z==y)//e
             for y in (1,2,3)}
        Q = labels(F,m,k)
        removed = {i for i,r in enumerate(remainders) if r%m==0}
        assert Q.get(n%m,set()) == removed
        actual |= removed
        T.append(Q)
        K.append(tuple(k.values()))
    return F,remainders,T,K,actual


def crt(R, mod):
    M = prod(mod)
    return sum(r*(M//m)*pow(M//m,-1,m) for r,m in zip(R,mod,strict=True))%M


def family(J):
    pairs = ((19,2851),(23,47),(31,683),(43,431),(47,1223),(59,3187),
             (71,2131),(107,643),(127,5843),(131,263),(151,1511),(167,58451))
    lobe = pairs[:J]
    pairs = ((83,167),(103,619),*lobe)
    d = 4114860750
    assert 2<=J<=len(lobe) and 6*J<83
    P = [p for q,p in pairs]
    order = [q for q,p in pairs]
    assert len(P)==len(set(P)) and not (set(P)&GM.keys())
    for q,p in pairs:
        assert prime(q) and prime(p) and p%4==3 and d%q
        assert pow(9,q,p)==1 and 9%p!=1
    assert d%9==0 and all(pow(9,d,m)==1 for m in GM.values())
    F = []
    for i in range(6*J+1):
        u = (i+1,i+1) if i<6*J else (1,7)
        local = [i%6//2+1 if i//6==j else 0 for j in range(J)]
        F.append((14+d*crt((*u,*local),order),1))
    assert len(set(F))==len(F)
    # Prescribe two exact valuation-one hits on the chosen class for each row.
    mod = [*GM.values(),*(p*p for p in P)]
    residues = [N0%m for m in GM.values()]
    for p,i in zip(P,(0,6,*(6*j for j in range(J))),strict=True):
        r = label(*F[i],p)
        old = {label(*f,p*p) for f in F}
        residues.append(next(r+p*k for k in range(p) if r+p*k not in old))
    X = max(x for x,y in F)
    M = prod(mod)
    shift = 1+(crt(residues,mod)-label(X,1,M)-1)%M
    assert 1<=shift<=M
    # The actual target is 3**(1+2*X)+5**18+shift.
    assert [(label(X,1,m)+shift)%m for m in mod]==residues
    for x,y in F:
        assert x%9 in D and all(label(x,y,m)!=N0%m for m in GM.values())
    R = []
    for p,r in zip(P,residues[len(GM):],strict=True):
        assert sum(label(*f,p)==r%p for f in F)==2
        assert all(label(*f,p*p)!=r for f in F)
        R.append(labels(F,p,{1:2}))
    A,B,*Q = R
    assert len(A)==len(B)==6*J+1 and all(len(C)==4 for C in Q)
    assert all(set.union(*C.values())==set(range(6*j,6*j+6)) for j,C in enumerate(Q))
    w = (8,1,8,1,4,4)*J + (30,)
    cap,s,menu = join(A,B,Q,w)
    assert s[0]==tuple((j,) for j in range(J))
    assert s[1]==(3,)*J and s[4]=={} and s[5]==3*J
    truth = oracle(A,B,Q,w,J==2)
    assert oracle(A,B,[dict(enumerate(T)) for T in menu],w)==truth
    assert cap==max(truth.values())==9*J+46
    a,b = label(*F[0],P[0]),label(*F[6],P[1])
    assert A[a]&B[b]=={6*J} and truth[a,b]==cap
    ua = fixed_side(set(),A,owners(A,w),menu,w)
    ub = fixed_side(set(),B,owners(B,w),menu,w)
    assert ua[a]+ub[b]-9*J==cap+30
    for j,C in enumerate(Q):
        k = 6*j
        for l,h,win in ((2,4,0),(0,4,2),(0,2,4)):
            U = A[label(*F[k+l],P[0])]|B[label(*F[k+h],P[1])]
            best = max(C,key=lambda c:mass(C[c]-U,w))
            assert C[best]=={k+win,k+win+1}
            assert all(mass(C[best]-U,w)>mass(S-U,w) for c,S in C.items() if c!=best)
    print('family',J,'profiles',s[5],'of',3**J,'cap',cap,'uncorrected cross',cap+30)


def native():
    n = 55511151231259980715146697567373467712
    P = (23,43,199,179,53)
    F,rs,(A,B,*Q),K,actual = arith(n,P)
    assert len(F)==23 and K==[(0,1,1),(0,1,1),(0,1,0),(0,0,1),(0,0,0)]
    assert Q[2]=={None:set()} and sum(vp(r,53) for r in rs)==1
    w = (2,6,2,5,1,3,3,6,5,6,3,6,1,3,1,3,4,1,4,5,5,6,1)
    cap,s,menu = join(A,B,Q,w,((0,),(1,),(2,)))
    assert cap==max(oracle(A,B,Q,w,True).values())==29
    assert s==(((0,),(1,),(2,)),(3,3,1),23,{1:23},{('A',2):29},3)
    assert oracle(A,B,[dict(enumerate(T)) for T in menu],w)==oracle(A,B,Q,w)
    assert all(set().union(*T)&set().union(*Z.values()) for T in menu[:2] for Z in (A,B))
    assert len(actual)==4 and mass(actual,w)==11
    assert F[20]==(14,3) and 20 not in actual
    assert rs[20]==804029239302**2+1227693344200**2
    assert F[13]==(26,2) and 13 not in actual and prime(59) and vp(rs[13],59)==1
    auto = join(A,B,Q,w)
    assert auto[0]==29 and auto[1][0]==((0,1),(2,)) and auto[1][5]==9
    print('native cut',P,'cap',cap,'ordinary only',23,'certificate',s)

    n = 55511151231259980715153155506001589462
    P = (463,5531,23,67,571)
    F,rs,(A,B,*Q),K,actual = arith(n,P)
    w = tuple(range(1,len(F)+1))
    assert len(F)==23 and K==[(0,0,1),(0,0,1),(0,0,2),(1,0,1),(0,1,0)]
    cap,s,menu = join(A,B,Q,w)
    assert cap==max(oracle(A,B,Q,w,True).values())==130
    assert s==(((0,),(1,),(2,)),(2,3,1),110,{0:89,1:130},{},5)
    assert all(set().union(*T)&set().union(*Z.values()) for T in menu[:2] for Z in (A,B))
    assert Q[0][11]=={21,22} and Q[1][39]=={6,18}
    assert mass(actual,w)==102 and all(vp(r,3)==1 for r in rs)
    print('native auto',P,'cap',cap,'certificate',s)
    return F,rs,actual


if __name__ == '__main__':
    family(2)
    family(12)
    native()
