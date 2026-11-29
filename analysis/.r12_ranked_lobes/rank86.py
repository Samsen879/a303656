from collections import Counter, defaultdict
from itertools import product
from math import isqrt, prod


def partition(row, w):
    assert None in row and not row[None]
    owner, mass = {}, {}
    for lab, mask in row.items():
        mass[lab] = sum(w[i] for i in mask)
        for i in mask:
            assert 0 <= i < len(w) and i not in owner
            owner[i] = lab
    return owner, mass


def rank_join(A, B, lobes, w):
    assert all(isinstance(t, int) and t >= 0 for t in w)
    oa, ua = partition(A, w)
    ob, ub = partition(B, w)
    unary_a, unary_b = Counter(ua), Counter(ub)
    menus, info, occupied = [], [], set()
    fixed = 0
    for C in lobes:
        oc, weight = partition(C, w)
        assert not (oc.keys() & occupied)
        occupied.update(oc)
        loss = (defaultdict(Counter), defaultdict(Counter))
        for j, own in enumerate((oa, ob)):
            for i in own.keys() & oc.keys():
                if w[i]:
                    loss[j][oc[i]][own[i]] += w[i]
        order = sorted(C, key=weight.get, reverse=True)
        peak = weight[order[0]]
        if not all(loss):
            # This lobe contributes a constant or a correction on one side.
            j = int(bool(loss[1]))
            by_label = defaultdict(dict)
            for c, charges in loss[j].items():
                for a, t in charges.items():
                    by_label[a][c] = t
            fixed += peak
            for a,L in by_label.items():
                first_free = next(weight[c] for c in order if c not in L)
                best = max(first_free, max(weight[c]-t for c,t in L.items()))
                (unary_a, unary_b)[j][a] += best-peak
            info.append(('unary',len(C),len(by_label)))
            continue
        count = Counter(),Counter()
        maxima = [0,0]
        for k,c in enumerate(order,1):
            for j in range(2):
                for a in loss[j].get(c, ()):
                    count[j][a] += 1
                    maxima[j] = max(maxima[j], count[j][a])
            if k > sum(maxima):
                break
        # If the untouched test never holds, keep the full menu.
        menu = tuple(order[:k])
        info.append(('rank',len(C),k,tuple(maxima),menu))
        menus.append(tuple((C[c],weight[c]) for c in menu))

    def pair(U):
        u, v = unary_a.copy(), unary_b.copy()
        for i in U:
            if i in oa:
                u[oa[i]] -= w[i]
            if i in ob:
                v[ob[i]] -= w[i]
        hit = defaultdict(Counter)
        for i,a in overlap:
            if i not in U:
                hit[a][ob[i]] += w[i]
        ordered = sorted(B,key=v.get,reverse=True)
        best, probes = -1, 0
        for a in A:
            H = hit.get(a,{})
            for b in ordered:
                probes += 1
                if b not in H:
                    best = max(best,u[a]+v[b])
                    break
            for b,t in H.items():
                probes += 1
                best = max(best,u[a]+v[b]-t)
        return best,probes

    overlap = [(i,oa[i]) for i in oa.keys() & ob.keys() if w[i]]
    base, probes = pair(set())
    if not menus:
        return base+fixed,info,(1,0,probes)
    h = len(menus)
    ceiling, leaves = [0]*(h+1), [1]*(h+1)
    for j in range(h-1,-1,-1):
        ceiling[j] = ceiling[j+1]+menus[j][0][1]
        leaves[j] = leaves[j+1]*len(menus[j])
    best, visits, skipped = -1, 0, 0
    chosen = set()

    def search(j, mass):
        nonlocal best, visits, skipped, probes
        if base+fixed+mass+ceiling[j] <= best:
            skipped += leaves[j]
        elif j==h:
            z,k = pair(chosen)
            best = max(best,z+fixed+mass)
            visits += 1
            probes += k
        else:
            for mask,t in menus[j]:
                chosen.update(mask)
                search(j+1,mass+t)
                chosen.difference_update(mask)

    search(0,0)
    return best,info,(visits,skipped,probes)


def oracle(A, B, lobes, w):
    other = [set().union(*t) for t in product(*(Q.values() for Q in lobes))]
    return {(a,b):max(sum(w[i] for i in U|S|T) for T in other)
            for a,U in A.items() for b,S in B.items()}


def distinct(A,B,lobes,w):
    def count(row):
        return len({tuple(sum(w[i] for i in S&T)
                          for Q in lobes for T in Q.values())
                    for S in row.values()})
    return count(A),count(B)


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


def check(A,B,lobes,w):
    cap,info,stat = rank_join(A,B,lobes,w)
    T = oracle(A,B,lobes,w)
    selected = [{c:Q[c] for c in spec[-1]} if spec[0]=='rank' else Q
                for Q,spec in zip(lobes,info)]
    assert oracle(A,B,selected,w)==T
    assert cap==max(T.values())
    return cap,info,stat,T


def sharp(t,p,q):
    L = 4114860750
    for m in GM.values():
        assert pow(9,L,m)==1
    assert L%99==0
    F = [(a+i*L,1) for a in (14,16,8) for i in range(t)]
    assert len(set(F))==3*t
    P = (p,q,23)
    assert len(set(P))==3 and not (set(P)&GM.keys())
    assert all(prime(p) and p%4==3 for p in P)
    M = prod(GM.values())*prod(P)
    mods = (*GM.values(),*P)
    r = [N0%m for m in GM.values()]+[label(14,1,m) for m in P]
    X = max(x for x,y in F)
    residue = sum(v*(M//m)*pow(M//m,-1,m) for v,m in zip(r,mods))%M
    d = 1+(residue-label(X,1,M)-1)%M
    # n=3**(1+2*X)+5**18+d, with all remainders strictly positive.
    assert 1<=d<=M
    assert [(label(X,1,m)+d)%m for m in mods]==r
    for x,y in F:
        assert x%9 in D and all(label(x,y,m)!=N0%m for m in GM.values())
    sizes = (1,1,t)
    A,B,Q = [labels(F,m,{1:k}) for m,k in zip(P,sizes)]
    for row,p,k in zip((A,B,Q),P,sizes):
        counts = Counter(label(x,y,p) for x,y in F)
        assert counts[label(14,1,p)]==k and max(counts.values())==k
        assert len(row)==len(counts)+1
    assert len(A)==len(B)==3*t+1 and len(Q)==4
    W = 5*t*t
    w = (*range(1,t),W,*range(1,t),W,5*t-1,*range(5*t+1,6*t))
    S = W+t*(t-1)//2
    assert sum(w)==3*S-1
    assert distinct(A,B,(Q,),w)==(3*t+1,3*t+1)
    cap,info,stats,T = check(A,B,(Q,),w)
    assert cap==S-1+2*W and info[0][2]==3
    top = info[0][-1][:2]
    bad = max(oracle(A,B,({c:Q[c] for c in top},),w).values())
    assert bad==S+W+6*t-1 and bad<cap
    print('sharp',t,'primes',P,'delta',d,'cells',len(T),'cap',cap,
          'top two',bad,'menu',info[0][-1],'work',stats)


def fixtures():
    n = 55511151231259980715145386295426937012
    F,rs,(A,B,Q),K,actual = arith(n,(211,67,199))
    w = tuple(range(1,len(F)+1))
    assert len(F)==24 and K==[(0,1,0),(0,2,0),(1,1,0)]
    assert distinct(A,B,(Q,),w)==(len(A),len(B))==(10,10)
    cap,info,stat,T = check(A,B,(Q,),w)
    assert cap==63 and info==[('rank',17,3,(1,1),(94,105,13))]
    assert T[143,52]==63 and sum(w[i] for i in A[143]|B[52]|Q[105])==63
    assert max(oracle(A,B,({94:Q[94]},),w).values())==62
    assert T[34,54]==49
    assert oracle(A,B,({c:Q[c] for c in (94,105)},),w)[34,54]==38
    assert rank_join(A,B,(),w)[0]==41 and stat[:2]==(2,1)
    assert len(actual)==5 and sum(w[i] for i in actual)==55
    assert F[23]==(25,3) and 23 not in actual and rs[23]==6628192**2+26141924**2
    assert F[2]==(16,1) and 2 not in actual and prime(523) and vp(rs[2],523)==1
    print('native1 cap 63 versus top one 62, rank stats',stat,'covered 55')

    n = 55511151231259980715146085842354531912
    F,rs,(A,B,*L),K,actual = arith(n,(71,5591,6299,23,53))
    w = tuple(range(1,len(F)+1))
    assert len(F)==23 and K==[(0,1,0),(1,0,0),(1,0,0),(0,0,3),(0,1,0)]
    assert distinct(A,B,L,w)==(len(A),len(B))==(8,8)
    cap,info,stat,T = check(A,B,L,w)
    assert cap==90 and stat==(1,0,8)
    assert info==[('unary',8,7),('unary',3,0),('unary',11,7)]
    assert sorted((F[i],vp(r,53),r%2809) for i,r in enumerate(rs) if r%53==0)==[
        ((8,2),1,583),((34,2),1,1908),((35,1),1,1802)]
    assert all(r%2809 for r in rs) and len(L[2])==11
    assert len(actual)==5 and sum(w[i] for i in actual)==72
    print('native2 cap 90, work',stat,'covered 72, literal square 53^2')


if __name__ == '__main__':
    sharp(4,167,179)
    sharp(64,971,1163)
    fixtures()
