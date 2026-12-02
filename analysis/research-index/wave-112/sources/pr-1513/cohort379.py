from collections import defaultdict
from math import gcd
from pathlib import Path
import sys

from hashlib import sha256 as source_sha256
source = Path(sys.argv[1])
assert source_sha256(source.read_bytes()).hexdigest() == "b6e962a09ca4ade407022366be640a65e44b8389d91897cacb584745e9324382"
raw = source.read_text()
marker = "old,new = {},{}"
assert raw.count(marker) == 1
sys.argv = sys.argv[1:]
exec(compile(raw.split(marker,1)[0],str(source),"exec"),globals())

selected = (43,127,271)
literal = ns["label"]
cohort = {}
baseline = {}
scored = cleared = 0

for i,phi in enumerate(PH):
    cap = caps(phi)+joint_caps(phi)
    h7 = {literal(phi,u,0,7) for u in range(3)}
    h19 = {literal(phi,u,0,19) for u in range(9)}
    h31 = {literal(phi,u,0,31) for u in range(15)}
    left = np.array([a not in h7 and b not in h19 for a,b in LL])
    assert int(left.sum())==40 and len(h31)==15

    uv = tuple(product(range(35),range(5)))
    r11 = np.array([literal(phi,u,v,11) for u,v in uv])
    r71 = np.array([literal(phi,u,v,71) for u,v in uv])
    grid = np.array(list(product(range(11),range(71))))
    live = (grid[:,0,None]!=r11) & (grid[:,1,None]!=r71)
    N = live.reshape(-1,35,5).sum(axis=2,dtype=np.int64)
    K = 9*N.sum(axis=1)
    assert K.min()>=1095

    exact = []
    for p in selected:
        j = P.index(p)
        a,b = axes[j]
        g = gcd(a,35)
        assert gcd(b,5)==1
        L = np.zeros((g,p),dtype=np.int64)
        for u,v in product(range(a),range(b)):
            L[u%g,literal(phi,u,v,p)] += 1
        H = N.reshape(-1,35//g,g).sum(axis=1) @ L
        mass = H.sum(axis=1)
        assert np.array_equal(mass,(K//9)*(a//g)*b)
        assert int(mass.max())**2<2**63
        exact.append((j,[tuple(map(int,t)) for t in zip(
            (H*H).sum(axis=1),H.max(axis=1),mass)]))

    cache_old = {}
    for z in types:
        owner,k = divmod(z,1576)
        if owner==i:
            ell,_,v,en = contract(cap,k)
            cache_old[k] = ell,v,en
            baseline[z] = project(k,ell,v)

    cache = {}
    step = []
    for row,k in enumerate(K):
        k = int(k)
        key = k,tuple(H[row] for _,H in exact)
        if key not in cache:
            if k not in cache_old:
                ell,_,v,en = contract(cap,k)
                cache_old[k] = ell,v,en
            ell,vold,en = cache_old[k]
            ref = project(k,ell,vold)
            e = [up(scale*x) for x in en]
            peak = [F(h[0]*1575,k*den) for den,h,*_ in cap[:7]]
            for (j,_),(sq,m,n) in zip(exact,key[1]):
                e[j] = up(F(scale*sq,n*n))
                peak[j] = F(m,n)

            def score():
                v = A0*(1+F(sum(w*min(e[j] for j in ids)
                                for _,ids,w in terms),scale*pd))-1
                return project(k,U*(1-sum(peak)),min(vold,v))

            part = score()
            for j,p in enumerate(P):
                if p not in selected:
                    e[j] = up(F(scale,p))
                    peak[j] = F(1,p)
            floor = score()
            assert 0<=floor<=part<=ref
            dec,pot = ref-part,ref-floor
            ok = pot>0 and 10*dec>=9*pot
            cache[key] = (dec,pot) if ok else (0,0)
            scored += 1
            cleared += ok
        step.append(cache[key])

    allowed = [r for r,(a,b,c) in enumerate(RR) if a not in h31]
    assert len(allowed)==16*781
    done = np.flatnonzero(left)
    assert np.all(values[i][done]==values[i][done[0]])
    assert np.array_equal(values[i][done[0],inv[allowed]],
                          [K[RR[r][1]*71+RR[r][2]] for r in allowed])
    sums = defaultdict(lambda:[0,0,0])
    for r in allowed:
        _,b,c = RR[r]
        dec,pot = step[b*71+c]
        if dec:
            s = sums[int(inv[r])]
            s[0] += dec
            s[1] += pot
            s[2] += 1
    cohort[i] = left,sums

    if phi==(0,0):
        addr = (0,0,0,1,0)
        assert left[LL.index(addr[:2])] and addr[2] not in h31
        l,r = LL.index(addr[:2]),int(inv[RR.index(addr[2:])])
        assert i==max(eligible(23),key=lambda j:(int(values[j][l,r]),-j))
        W = [(u,v) for u,v in product(range(315),range(5))
             if all(literal(phi,u,v,p)!=t for p,t in zip(B,addr))]
        assert len(W)==K[71]==1449
        for j,H in exact:
            p = P[j]
            a,b = axes[j]
            raw = Counter(literal(phi,u+315*x,v+5*y,p) for u,v in W
                          for x,y in product(range(a//gcd(a,315)),
                                             range(b//gcd(b,5))))
            mass = sum(raw.values())
            sq,m,n = H[71]
            assert F(sum(w*w for w in raw.values()),mass*mass)==F(sq,n*n)
            assert F(max(raw.values()),mass)==F(m,n)
        assert step[71]==(2385279323153,2622908120859)
        print("literal",phi,addr,len(W),step[71])

assert (scored,cleared)==(7186,5756)
print("capacity budgets",scored,cleared)
totals = {}
for J in dict.fromkeys(groups):
    who = np.full(values[0].shape,J[0],dtype=np.int32)
    k = values[J[0]].copy()
    for i in J[1:]:
        swap = values[i]>k
        k[swap] = values[i][swap]
        who[swap] = i
    old = sum(w*baseline[z] for z,w in hist[J].items())
    gain = room = count = 0
    for i in J:
        left,sums = cohort[i]
        wins = np.count_nonzero(who[left,:]==i,axis=0)
        for j,(d,p,n) in sums.items():
            m = int(wins[j])
            gain += m*d
            room += m*p
            count += m*n
    assert 10*gain>=9*room and gain<=room and count<=M
    totals[J] = old,gain,room,count

old,gain,room,count = zip(*(totals[J] for J in groups))
assert (sum(old),max(old))==(
    15596729399831143504219462,73072578252653946490432)
assert (sum(gain),sum(room),sum(count),sum(x>0 for x in gain))==(
    1658207220448532392426,1806262348510123311605,438233290,216)
print("gain totals",sum(gain),sum(room),sum(count),sum(x>0 for x in gain))

for r in (23,131):
    assert (gain[r],room[r],count[r])==(
        6688392412658960500,7258843512510744404,1856872)
    print("worst coverage",r,gain[r],room[r],count[r])
new = [a-b for a,b in zip(old,gain)]
worst = [r for r,x in enumerate(new) if x==max(new)]
assert (sum(new),max(new),worst)==(
    15595071192610694971827036,73065889860241287529932,[23,131])
bounds = up(F(sum(new),216*100*M)),up(F(max(new),100*M))
assert bounds==(224217363664916,226908261919849)
print("new totals",sum(new),max(new),worst)
print("bounds",*bounds)
