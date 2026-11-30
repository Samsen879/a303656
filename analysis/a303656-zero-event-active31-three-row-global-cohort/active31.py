from collections import defaultdict
from math import gcd
from pathlib import Path
import sys

from hashlib import sha256 as source_sha256
path = Path(sys.argv[1])
assert source_sha256(path.read_bytes()).hexdigest() == "b6e962a09ca4ade407022366be640a65e44b8389d91897cacb584745e9324382"
raw = path.read_text()
marker = "old,new = {},{}"
assert raw.count(marker) == 1
sys.argv = sys.argv[1:]
exec(compile(raw.split(marker,1)[0],str(path),"exec"),globals())

tag = ns["label"]
selected = (43,127,271)
left = {}
for i,phi in enumerate(PH):
    h7 = {tag(phi,u,0,7) for u in range(3)}
    h19 = {tag(phi,u,0,19) for u in range(9)}
    left[i] = np.array([a not in h7 and b not in h19 for a,b in LL])
    assert int(left[i].sum())==40

wins = {}
ever = np.zeros((36,ng),dtype=bool)
for J in dict.fromkeys(groups):
    who = np.full(values[0].shape,J[0],dtype=np.int16)
    best = values[J[0]].copy()
    for i in J[1:]:
        sw = values[i]>best
        who[sw] = i
        best[sw] = values[i][sw]
    wins[J] = {}
    for i in J:
        n = np.count_nonzero(who[left[i],:]==i,axis=0)
        assert int(n.max())<=40
        wins[J][i] = n.astype(np.uint8)
        ever[i] |= n>0

baseline,cohort = {},{}
cost,passes = [0,0],[0,0]
Jw = tuple(eligible(23))
native = None
uv = tuple(product(range(35),range(5)))
grid = np.array(list(product(range(11),range(71))))

for i,phi in enumerate(PH):
    cap = caps(phi)+joint_caps(phi)
    hit31 = {tag(phi,u,0,31):u for u in range(15)}
    assert len(hit31)==15
    L11 = np.array([tag(phi,u,v,11) for u,v in uv])
    L71 = np.array([tag(phi,u,v,71) for u,v in uv])
    live = (grid[:,0,None]!=L11)&(grid[:,1,None]!=L71)
    N = live.reshape(-1,35,5).sum(axis=2,dtype=np.int64)
    read31 = np.array([hit31.get(a,-1) for a,_,_ in RR])
    enabled = np.flatnonzero(ever[i,inv])

    lookup = []
    for p in selected:
        j = P.index(p)
        a,b = axes[j]
        s = gcd(a,315)
        assert gcd(b,5)==1
        mat = np.zeros((s,p),dtype=np.int64)
        for u,v in product(range(a),range(b)):
            mat[u%s,tag(phi,u,v,p)] += 1
        lookup.append((j,a,b,s,mat))

    old = {}
    for z in types:
        owner,k = divmod(z,1576)
        if owner==i:
            ell,_,v,en = contract(cap,k)
            old[k] = ell,v,en
            baseline[z] = project(k,ell,v)

    cache = [{},{}]
    sums = defaultdict(lambda:[0]*6)
    done = np.flatnonzero(left[i])
    lead = int(done[0])
    assert np.all(values[i][done]==values[i][lead])
    for residue in range(-1,15):
        branch = int(residue>=0)
        ix = enabled[read31[enabled]==residue]
        if not len(ix):
            continue
        right = [RR[int(x)] for x in ix]
        digits = [b*71+c for _,b,c in right]
        keep = [u for u in range(315) if u%15!=residue]
        mass = N[:,[u%35 for u in keep]].sum(axis=1)
        assert np.array_equal(values[i][lead,inv[ix]],mass[digits])

        exact = []
        for j,a,b,s,mat in lookup:
            Q = np.zeros((35,s),dtype=np.int64)
            for u in keep:
                Q[u%35,u%s] += 1
            H = (N@Q)@mat
            n = H.sum(axis=1)
            assert np.array_equal(n,mass*(a//s)*b)
            assert int(n.max())**2<2**63
            exact.append((j,[tuple(map(int,t)) for t in zip(
                (H*H).sum(axis=1),H.max(axis=1),n)]))

        for address,g,row in zip(right,inv[ix],digits):
            k = int(mass[row])
            ell,vold,en = old[k]
            key = k,tuple(data[row] for _,data in exact)
            if key not in cache[branch]:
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
                accept = pot>0 and 10*dec>=9*pot
                cost[branch] += 1
                passes[branch] += accept
                cache[branch][key] = (dec,pot) if accept else (0,0)

            dec,pot = cache[branch][key]
            if not dec:
                continue
            z = sums[int(g)]
            off = 3*branch
            z[off] += dec
            z[off+1] += pot
            z[off+2] += 1

            if (branch and native is None and i in wins[Jw]
                    and wins[Jw][i][g]):
                l = next(l for l in done if i==max(
                    Jw,key=lambda j:(int(values[j][l,g]),-j)))
                addr = LL[int(l)]+address
                W = [(u,v) for u,v in product(range(315),range(5))
                     if all(tag(phi,u,v,p)!=t for p,t in zip(B,addr))]
                assert len(W)==k and hit31[addr[2]]==residue
                for (j,_),(sq,m,n) in zip(exact,key[1]):
                    p = P[j]
                    a,b = axes[j]
                    H = Counter(tag(phi,u+315*x,v+5*y,p) for u,v in W
                                for x,y in product(range(a//gcd(a,315)),
                                                   range(b//gcd(b,5))))
                    N0 = sum(H.values())
                    assert F(sum(w*w for w in H.values()),N0*N0)==F(sq,n*n)
                    assert F(max(H.values()),N0)==F(m,n)
                native = phi,addr,residue,k,dec,pot
    cohort[i] = sums

assert native==((0,0),(0,0,2,0,0),0,1470,2222601674310,2434390141807)
assert (cost,passes)==([7186,110451],[5756,103692])
print("native",native)
print("budgets",cost,passes)

res = {}
for J,D in wins.items():
    base = sum(w*baseline[z] for z,w in hist[J].items())
    t = [0]*6
    for i in J:
        for g,m in cohort[i].items():
            w = int(D[i][g])
            for j in range(6):
                t[j] += w*m[j]
    for dec,pot,n in (t[:3],t[3:]):
        assert 10*dec>=9*pot and dec<=pot and n<=M
    assert t[2]+t[5]<=M
    res[J] = (base,*t)

old,g0,p0,n0,g1,p1,n1 = zip(*(res[J] for J in groups))
prev = [x-y for x,y in zip(old,g0)]
assert (sum(prev),max(prev))==(
    15595071192610694971827036,73065889860241287529932)
assert (sum(g0),sum(p0),sum(n0))==(
    1658207220448532392426,1806262348510123311605,438233290)
branch = sum(g1),sum(p1),sum(n1),sum(x>0 for x in g1)
assert branch==(666609413930481337871,718376541857050991055,111310589,216)
print("branch",*branch)

for r in (23,131):
    assert (g1[r],p1[r],n1[r])==(
        5252332395047339513,5643365231363127385,903370)
    print("worst coverage",r,g1[r],p1[r],n1[r])

new = [x-y for x,y in zip(prev,g1)]
worst = [r for r,v in enumerate(new) if v==max(new)]
assert (sum(new),max(new),worst)==(
    15594404583196764490489165,73060637527846240190419,[23,131])
bounds = up(F(sum(new),216*100*M)),up(F(max(new),100*M))
assert bounds==(224207779521084,226891950647694)
print("new totals",sum(new),max(new),worst)
print("bounds",*bounds)
