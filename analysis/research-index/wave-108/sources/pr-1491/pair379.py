from itertools import combinations
from math import lcm
from pathlib import Path
import sys

from hashlib import sha256 as source_sha256
source = Path(sys.argv[1])
assert source_sha256(source.read_bytes()).hexdigest() == "fa6920e7a11d98877c858f2c54823e4754c6369e8291fae9f056e92ef1058aec"
marker = "capacity = [caps(phi) for phi in PH]"
raw = source.read_text()
assert raw.count(marker) == 1
sys.argv = sys.argv[1:]
exec(compile(raw.split(marker,1)[0],str(source),"exec"),globals())

groups = [tuple(eligible(r)) for r in range(216)]
hist = {}
for J in dict.fromkeys(groups):
    who = np.full(values[0].shape,J[0],dtype=np.int32)
    k = values[J[0]].copy()
    for i in J[1:]:
        swap = values[i]>k
        k[swap] = values[i][swap]
        who[swap] = i
    assert 1095<=k.min()<=k.max()<=1575
    H = np.zeros(36*1576,dtype=np.int64)
    np.add.at(H,(who*1576+k).ravel(),weight)
    assert int(H.sum())==M
    hist[J] = {int(i):int(H[i]) for i in np.flatnonzero(H)}

types = sorted(set().union(*(H.keys() for H in hist.values())))
assert (len(hist),len(types))==(114,4232)
digest = sha256()
for J in groups:
    for i,w in hist[J].items():
        digest.update(f"{i}:{w};".encode())
    digest.update(b"\n")
assert digest.hexdigest()==(
    "265555016f9e1546241563f1307c0c388a9a5d33f17f37914730942151e167f0")
print("hist",digest.hexdigest(),flush=True)

axes = [(order(9,p),order(pow(5,18,p),p)) for p in P]
pairs = list(combinations(range(7),2))
edge_id = {e:i+7 for i,e in enumerate(pairs)}

def joint_caps(phi):
    c,d = phi
    x = [np.array([pow(3,c+2*u,p) for u in range(a)],dtype=np.int32)
         for p,(a,b) in zip(P,axes)]
    y = [np.array([pow(5,d+18*v,p) for v in range(b)],dtype=np.int32)
         for p,(a,b) in zip(P,axes)]
    out = []
    for i,j in pairs:
        a = lcm(axes[i][0],axes[j][0])
        b = lcm(axes[i][1],axes[j][1])
        u,v = np.arange(a),np.arange(b)

        def labels(t):
            ax,bx = axes[t]
            return (x[t][u%ax,None]+y[t][None,v%bx])%P[t]

        keys = (labels(i)*P[j]+labels(j)).ravel()
        counts = np.unique(keys,return_counts=True)[1]
        h = sorted(map(int,counts),reverse=True)
        assert sum(h)==a*b
        out.append((a*b,h,list(accumulate(h,initial=0)),
                    list(accumulate((w*w for w in h),initial=0))))
    return out

pd = prod(p-2 for p in P)
terms = []
for r in range(1,8):
    for I in combinations(range(7),r):
        ids = list(I)+[edge_id[e] for e in combinations(I,2)]
        w = prod(P[j]-2 for j in range(7) if j not in I)
        terms.append((I,ids,w))

scale = 10**18

def contract(cap,k):
    rho = F(k,1575)
    peak,energy = [],[]
    for den,h,S,T in cap:
        target = den*rho
        z = bisect_left(S,target)-1
        peak.append(h[0]/target)
        energy.append((T[z]+(target-S[z])**2)/target**2)
    ell = U*(1-sum(peak[:7]))
    ep = [up(scale*x) for x in energy]
    v0 = A0*(1+sum(w*min(energy[i] for i in I)
                     for I,_,w in terms)/pd)-1
    v1 = A0*(1+F(sum(w*min(ep[i] for i in ids)
                      for _,ids,w in terms),scale*pd))-1
    v1 = min(v0,v1)
    assert v0>=v1>=0 and 0<ell<1
    return ell,v0,v1,energy

def project(k,ell,v):
    a = K7*(1+v/(ell*(1+v/(1-ell))))
    return up(10**20*envelope(k,a))

old,new = {},{}
for i,phi in enumerate(PH):
    cap = caps(phi)+joint_caps(phi)
    for z in types:
        owner,k = divmod(z,1576)
        if owner==i:
            ell,v0,v1,_ = contract(cap,k)
            old[z],new[z] = project(k,ell,v0),project(k,ell,v1)
            assert new[z]<=old[z]
    if phi==(0,5):
        _,v0,v1,en = contract(cap,1341)
        literal = ns["label"]
        h = [Counter() for _ in range(3)]
        n = 0
        for u,v in product(range(315),range(5)):
            if any(literal(phi,u,v,p)==566731091%p for p in B):
                continue
            for j in range(7):
                a,b = (literal(phi,u,v+5*j,p) for p in (43,127))
                h[0][a] += 1
                h[1][b] += 1
                h[2][a,b] += 1
                n += 1
        e0,e1,e01 = (F(sum(w*w for w in C.values()),n*n) for C in h)
        assert (n,e0,e1,e01,en[7])==(
            9387,F(84295,3263547),F(262319,29371923),
            F(23641,9790641),F(250769,88115769))
        assert e0*e1<e01<=en[7]<min(en[:2])
        assert (up(scale*v0),up(scale*v1))==(
            392539760464490,386413895743302)
        print("native",n,e0,e1,e01,en[7],up(scale*v0),up(scale*v1))

strict = sum(new[z]<old[z] for z in types)
assert strict==4232
print("strict types",strict)
expected = [
    (15596827041007300902755599,73073037622202495818133,
     224242608288273,226930459504061),
    (15596729399831143504219462,73072578252653946490432,
     224241204457099,226929032918468),
]
for table,ref in zip((old,new),expected):
    by = {J:sum(w*table[z] for z,w in H.items()) for J,H in hist.items()}
    totals = [by[J] for J in groups]
    s,m = sum(totals),max(totals)
    worst = [r for r,v in enumerate(totals) if v==m]
    result = s,m,up(F(s,216*100*M)),up(F(m,100*M))
    assert worst==[23,131] and result==ref
    print("totals",s,m,worst,*result[2:])
