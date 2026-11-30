from math import gcd
from pathlib import Path
import sys

from hashlib import sha256 as source_sha256
path = Path(sys.argv[1])
assert source_sha256(path.read_bytes()).hexdigest() == "3bee7f2467ed3620bc6a20440883cd4faaa20fadbbb7f637268042629747eed8"
raw = path.read_text()
marker = "\ncheck_winner(target)\n"
assert raw.count(marker) == 1
sys.argv = sys.argv[1:]
exec(compile(raw.split(marker,1)[0],str(path),"exec"),globals())

addresses = []
for l,r in np.argwhere((who==i)&(best==k)):
    addresses.extend(LL[int(l)]+RR[int(j)] for j in np.flatnonzero(inv==r))
assert len(set(addresses)) == len(addresses) == hist[J][z] == 120

def row_data(p,a,b):
    s,t = gcd(315,a),gcd(5,b)
    X = {pow(9,u,p):u for u in range(a)}
    Y = {pow(5,18*v,p):v for v in range(b)}
    shifts = sorted({(X[h]%s,Y[h]%t) for h in X.keys()&Y.keys()})
    perms = [tuple(((u+x)%s)*t+(v+y)%t
                   for u,v in product(range(s),range(t))) for x,y in shifts]
    labels = [((u%s)*t+v%t,tag(phi,u,v,p))
              for u,v in product(range(a),range(b))]
    return s,t,perms,labels

def read_row(c,labels):
    H = Counter()
    for j,t in labels:
        H[t] += c[j]
    n = sum(H.values())
    return F(sum(w*w for w in H.values()),n*n),F(max(H.values()),n)

data = [row_data(p,*ab) for p,ab in zip(P,axes)]
cache = [{} for _ in P]
raw_keys = [set() for _ in P]
joint_keys,partial_keys = set(),set()

ell,_,vold,en = contract(cache_by_phase[i],k)
start = project(k,ell,vold)
pair_terms = [up(scale*x) for x in en]
old_peaks = [F(h[0]*1575,k*den)
             for den,h,*_ in cache_by_phase[i][:7]]
two = {P.index(p) for p in (43,271)}
three = {P.index(p) for p in (43,127,271)}

def score_with(which,result,optimistic=False):
    ep = pair_terms.copy()
    peak = old_peaks.copy()
    for r,p in enumerate(P):
        if r in which:
            e,peak[r] = result[r]
            ep[r] = up(scale*e)
        elif optimistic:
            peak[r] = F(1,p)
            ep[r] = up(F(scale,p))
    v = A0*(1+F(sum(w*min(ep[j] for j in ids)
                     for _,ids,w in terms),scale*pd))-1
    return project(k,U*(1-sum(peak)),min(vold,v))

g2 = g3 = gall = gmax = 0
least = F(1)
for address in addresses:
    W = live(phi,address)
    assert len(W)==k
    sig,result = [],[]
    for j,(s,t,perms,labels) in enumerate(data):
        c = [0]*(s*t)
        for u,v in W:
            c[(u%s)*t+v%t] += 1
        c = tuple(c)
        raw_keys[j].add(c)
        key = min(tuple(c[h] for h in perm) for perm in perms)
        sig.append(key)
        if key not in cache[j]:
            cache[j][key] = read_row(key,labels)
        out = cache[j][key]
        assert out==read_row(c,labels)
        result.append(out)

    joint_keys.add(tuple(sig))
    partial_keys.add(tuple(sig[j] for j in sorted(three)))
    s2 = score_with(two,result)
    s3 = score_with(three,result)
    full = score_with(range(7),result)
    floor = score_with(three,result,True)
    assert start>=s2>=s3>=full>=floor
    g2 += start-s2
    g3 += start-s3
    gall += start-full
    gmax += start-floor
    least = min(least,F(start-s3,start-floor))

expected_raw = {43:6,127:9,211:80,631:120,883:9,271:80,379:9}
expected_cache = {43:4,127:6,211:80,631:120,883:6,271:80,379:6}
assert dict(zip(P,map(len,raw_keys))) == expected_raw
assert dict(zip(P,map(len,cache))) == expected_cache
assert len(joint_keys)==len(partial_keys)==120
assert (g2,g3,gall,gmax)==(
    1721275787295718,1879067635916420,
    1959565024328725,1988168287394861)
assert F(g3,gmax)>F(9451,10000)
assert least>F(9397,10000)

visits = [sum(len(cache[j])*prod(axes[j]) for j in I)
          for I in (two,three,range(7))]
assert visits==[4188,6834,1634418]
print("deductions",g2,g3,gall,gmax)
print("visits",*visits)
print("certified fractions",F(g3,gmax),least)
