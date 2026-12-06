from collections import Counter, defaultdict
from itertools import product
from math import gcd, prod, isqrt
from random import Random


def bad(a, h, p, e):
    r = (a-h) % p**e
    if not r:
        return False
    j = 0
    while r % p == 0:
        r //= p
        j += 1
    return j % 2 == 1


def menu(S, H, p, e):
    P = [p**j for j in range(e+1)]
    out, span = [], {}

    def visit(j, a, occupied):
        start = len(out)
        if not occupied or j == e:
            out.append(a)
        else:
            groups = defaultdict(list)
            for h in occupied:
                groups[h//P[j] % p].append(h)
            if j % 2 and a == H % P[j]:
                digits = [H//P[j] % p]
            else:
                digits = sorted(groups)
                if len(digits) < p:
                    missing = next(b for b in range(len(digits)+1) if b not in groups)
                    digits = sorted(digits+[missing])
            for b in digits:
                visit(j+1, a+b*P[j], groups.get(b, ()))
        span[j,a] = start,len(out)

    visit(0,0,set(S)|{H})
    assert all(not bad(a,H,p,e) for a in out)

    def intervals(h):
        for j in range(1,e,2):
            a = h%P[j]
            if (j,a) not in span:
                break
            l,r = span[j,a]
            s,t = span.get((j+1,h%P[j+1]),(l,l))
            if l<s:
                yield l,s
            if t<r:
                yield t,r

    return out, {h:tuple(intervals(h)) for h in S}


class RangeMax:
    def __init__(self,n):
        self.n = n
        self.value = [0]*(4*n)
        self.lazy = [0]*(4*n)
        self.arg = [0]*(4*n)

        def build(v,l,r):
            self.arg[v] = l
            if r-l>1:
                m = (l+r)//2
                build(2*v,l,m)
                build(2*v+1,m,r)
        build(1,0,n)

    def add(self,l,r,d):
        def go(v,a,b):
            if l<=a and b<=r:
                self.value[v] += d
                self.lazy[v] += d
            else:
                m = (a+b)//2
                if l<m:
                    go(2*v,a,m)
                if m<r:
                    go(2*v+1,m,b)
                x,y = 2*v,2*v+1
                k = x if self.value[x]>=self.value[y] else y
                self.value[v] = self.lazy[v]+self.value[k]
                self.arg[v] = self.arg[k]
        go(1,0,self.n)


def joint(W,H,p,e,q,f):
    assert p!=q and all(w>=0 for w in W.values())
    A, X = menu(W,H,p,e)
    B, Y = menu(W,H,q,f)
    events = [[] for _ in range(len(A)+1)]
    tree = RangeMax(len(B))
    for h,w in W.items():
        for l,r in X[h]:
            events[l].append((h,w))
            events[r].append((h,-w))
        for l,r in Y[h]:
            tree.add(l,r,w)
    best = None
    covered = 0
    for i,a in enumerate(A):
        for h,w in events[i]:
            covered += w
            for l,r in Y[h]:
                tree.add(l,r,-w)
        pair = (covered+tree.value[1],a,B[tree.arg[1]])
        if best is None or pair[0]>best[0]:
            best = pair
    return best,(len(A),len(B))


def literal(W,H,p,e,q,f):
    def rows(p,e):
        return {a:sum(1<<j for j,h in enumerate(W) if bad(a,h,p,e))
                for a in range(p**e) if not bad(a,H,p,e)}

    A,B = rows(p,e),rows(q,f)
    weighted = tuple(W.values())
    from functools import lru_cache
    @lru_cache(None)
    def wt(mask):
        return sum(w for j,w in enumerate(weighted) if mask>>j&1)
    bestp = max(map(wt,A.values()))
    bestq = max(map(wt,B.values()))
    z = max((wt(x|y),a,b) for a,x in A.items() for b,y in B.items())
    u = max(wt(x|y) for x in A.values() if wt(x)==bestp for y in B.values())
    v = max(wt(x|y) for y in B.values() if wt(y)==bestq for x in A.values())
    return z,u,v


def powers(b,H):
    A = [1]
    while b*A[-1]<=H:
        A.append(b*A[-1])
    return A


def lower(H):
    return sorted({x+y for x in powers(3,H) for y in powers(5,H) if x+y<H})


def weights(H,S,P):
    return {h:prod(p*p-p+1-(p-1 if (H-h)%p else int((H-h)%(p*p)!=0))
                   for p in P) for h in S}


def cycle(b,m):
    out = [1]
    while out[-1]*b % m != 1:
        out.append(out[-1]*b % m)
    return out


def replay():
    rng = Random(94)
    for _ in range(100):
        H = rng.randrange(240)
        e,f = rng.randrange(1,5),rng.randrange(1,4)
        W = {rng.randrange(240):rng.randrange(12) for _ in range(12)}
        ((z,a,b),_) = joint(W,H,3,e,7,f)
        assert z == literal(W,H,3,e,7,f)[0][0]
        for p,d,r in ((3,e,a),(7,f,b)):
            assert not bad(r,H,p,d)
            A,I = menu(W,H,p,d)
            for h in W:
                assert {i for l,t in I[h] for i in range(l,t)} == {
                    i for i,s in enumerate(A) if bad(s,h,p,d)}
        assert z == sum(w for h,w in W.items() if bad(a,h,3,e) or bad(b,h,7,f))

    P = (11,19,23,31,43)
    H = 3**5+1
    S = lower(H)
    W = weights(H,S,P)
    z,size = joint(W,H,3,4,7,2)
    exact,u,v = literal(W,H,3,4,7,2)
    assert len(S)==19 and sum(W.values())==490402692462050
    assert z==(312085959959050,59,0) and size==(30,21) and exact[0]==z[0]
    assert (u,v)==(286768742375925,262547734213925)

    def gain(a,b):
        return sum(w for h,w in W.items() if bad(a,h,3,4) or bad(b,h,7,2))

    assert gain(56,48)==u
    A = [a for a in range(81) if not bad(a,H,3,4)]
    B = [b for b in range(49) if not bad(b,H,7,2)]
    assert max(gain(a,48) for a in A)==max(gain(56,b) for b in B)==u
    deep,size = joint(W,H,3,80,7,90)
    assert deep[0]==z[0] and size==(1132,1561)

    x,y = 121644776351551975306,132955234149503136294
    n = H+x*x+y*y
    R = {3:(4,59),7:(2,0),11:(2,7),19:(2,25),23:(2,6),
         31:(2,3),43:(2,47),47:(2,57)}
    assert n==32474545901368303662257107607292773848316
    for p,(e,a) in R.items():
        assert p%4==3 and all(p%d for d in range(2,isqrt(p)+1))
        assert n%p**e==a and not bad(n,H,p,e)
    assert [h for h in S if not any(bad(n,h,p,e)
                 for p,(e,a) in R.items() if p!=47)] == [10]
    assert bad(n,10,47,2)

    Hd = 3**4+5**3
    Wd = weights(Hd,lower(Hd),P)
    v0 = joint(Wd,Hd,3,4,7,2)[0][0]
    v1 = max(sum(w for h,w in Wd.items() if bad(a,h,3,4) or bad(b,h,7,2))
             for a,b in product(range(81),range(49)))
    assert literal(Wd,Hd,3,4,7,2)[0][0]==v0==256831142452625
    assert v1==280745383100000 and bad(59,Hd,3,4)
    assert sum(w for h,w in Wd.items() if bad(59,h,3,4) or bad(42,h,7,2))==v1

    for p,b in ((3,5),(7,3)):
        for e in range(1,5):
            Q = p**e
            U = len(cycle(b,Q))
            assert U == (p-1)*p**(e-1)
            # Check two unit anchors and the zero class.
            absolute = sum(p**(e-j)-p**(e-j-1) for j in range(1,e,2))
            for r in (0,1,Q-1):
                assert sum(bad(r,x,p,e) for x in cycle(b,Q)) == (
                    absolute if r%p else 0)

    X,Y = cycle(3,121),cycle(5,121)
    assert (len(X),len(Y))==(5,55)
    T = Counter((a+b)%121 for a,b in product(X,Y))
    L = Counter()
    for h,w in T.items():
        L[h%11] += w
    assert set(T)=={h for h in range(121) if h%11}
    low = {1,3,4,5,9}
    for h in T:
        m = 2 if h%11 in low else 3
        assert (L[h%11],T[h])==(11*m,m)
        assert (9*L[h%11]+T[h])*1111==4*m*101*len(X)*len(Y)
    for p,e in ((3,4),(7,3)):
        for b in (3,5):
            if gcd(p,b)==1:
                assert gcd(len(cycle(b,p**e)),55)==1
    print('PASS 100 literal pairs and legal compressed intervals')
    print('H=244 joint/greedy3/greedy7',312085959959050,u,v)
    print('H=206 legal/unguarded',v0,v1)
    print('deep menu sizes',size,'exact minimum 244 at n',n)
    print('mod-121 correction 8/1111 or 12/1111')


if __name__=='__main__':
    replay()
