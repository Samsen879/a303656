from pathlib import Path
from hashlib import sha256 as root_sha256
import sys

path = Path(sys.argv[1])
assert root_sha256(path.read_bytes()).hexdigest() == 'b6e962a09ca4ade407022366be640a65e44b8389d91897cacb584745e9324382'
raw = path.read_text()
marker = "old,new = {},{}"
assert raw.count(marker) == 1
sys.argv = sys.argv[1:]
exec(compile(raw.split(marker,1)[0],str(path),"exec"),globals())
assert np.finfo(np.float64).nmant == 52

Q = 10**15
selected = (43,127,271)
tag = ns["label"]
uv = tuple(product(range(35),range(5)))
bc = np.array(list(product(range(11),range(71))))
bi = np.array([b*71+c for _,b,c in RR])
r31 = np.array([a for a,_,_ in RR])

def hi(x):
    return np.nextafter(x,np.inf)

def lo(x):
    return np.nextafter(x,-np.inf)

def fl(x):
    return lo(float(x))

def fh(x):
    return hi(float(x))

def add(x,y):
    return hi(x+y)

def mul(x,y):
    return hi(x*y)

def div(x,y):
    return hi(x/y)

coef = [(ids,fh(F(w,pd))) for _,ids,w in terms]

def upper_ticks(k,e,peak):
    acc = np.zeros(len(k))
    for ids,w in coef:
        acc = add(acc,mul(np.min(e[:,ids],axis=1),w))
    v = hi(mul(fh(A0),add(1.,acc))-1.)
    h = np.zeros(len(k))
    for j in range(7):
        h = add(h,peak[:,j])
    ell = lo(fl(U)*lo(1.-h))
    assert np.all(v>=0.) and np.all((0.<ell)&(ell<1.))

    # Evaluate the inverse bound at upper V and lower ell.
    z = 1.-ell
    a = mul(fh(K7),add(1.,div(mul(v,hi(z)),lo(ell*lo(lo(z)+v)))))
    t = lo(0.75/hi(mul(1.75,a)-1.))
    assert np.all(t>0.)
    m_unit = F(1,1575)/d0
    ml = lo(k*fl(m_unit))
    mh = mul(k,fh(m_unit))
    rl = lo(fl(beta)/hi(fh(A)*mh))
    rh = div(fh(beta),lo(fl(A)*ml))
    f = add(fh(E),mul(div(rh,lo(fl(A)*lo(rl+1.75))),
                         add(1.,div(0.75,lo(rl+t)))))
    return np.ceil(mul(f,Q)).astype(np.int64)

def compatible_features(i,phi):
    h7 = {tag(phi,u,0,7) for u in range(3)}
    h31 = {tag(phi,u,0,31):u for u in range(15)}
    assert (len(h7),len(h31))==(3,15)
    keep = np.flatnonzero([a not in h7 for a,_ in LL])
    assert len(keep)==76
    left = np.array([[tag(phi,u,0,19)!=LL[l][1] for u in range(9)]
                     for l in keep],dtype=np.int64)
    Z9,lid = np.unique(left,axis=0,return_inverse=True)
    assert len(Z9)==10
    Z3 = np.stack([Z9[:,j::3].sum(axis=1) for j in range(3)],axis=1)
    rr = np.array([h31.get(int(a),-1)+1 for a in r31])
    N = ((bc[:,0,None]!=[tag(phi,u,v,11) for u,v in uv]) &
         (bc[:,1,None]!=[tag(phi,u,v,71) for u,v in uv]))
    N = N.reshape(-1,35,5).sum(axis=2,dtype=np.int64)
    T = np.stack([N[:,[(15*j+21*f)%35 for j in range(7)]]
                  for f in range(5)],axis=1)
    AJ,D = T.sum(axis=1),T.sum(axis=2)

    out = np.empty((10,16,781,7),dtype=np.int64)
    for j,p in enumerate(selected):
        a,b = axes[P.index(p)]
        mat = np.zeros((a,p),dtype=np.int64)
        for u,v in product(range(a),range(b)):
            mat[u,tag(phi,u,v,p)] += 1
        u = np.arange(a)
        for l in range(10):
            for ri in range(16):
                r = ri-1
                x,f = r%3,r%5
                if p==271:
                    C = Z3[l][None,:,None]*D[:,None,:]
                    if r>=0:
                        C[:,x,f] = 0
                    G = C[:,u%3,u%5]
                else:
                    Z = Z9[l] if p==127 else Z3[l]
                    m = len(Z)
                    C = Z[None,:,None]*AJ[:,None,:]
                    if r>=0:
                        C[:,x::3,:] -= Z[None,x::3,None]*T[:,None,f,:]
                    G = C[:,u%m,u%7]
                H = G@mat
                n = H.sum(axis=1)
                assert np.all(n%b==0) and int(n.max())**2<2**53
                if not j:
                    out[l,ri,:,0] = n//b
                else:
                    assert np.array_equal(out[l,ri,:,0],n//b)
                out[l,ri,:,1+2*j] = (H*H).sum(axis=1)
                out[l,ri,:,2+2*j] = H.max(axis=1)

    for j,l in enumerate(keep):
        assert np.array_equal(out[lid[j],rr,bi,0],values[i][l,inv])
    return out,keep,lid,rr

profiles = controls = 0
physical = {}
for i,phi in enumerate(PH):
    cap = caps(phi)+joint_caps(phi)
    feat,keep,lid,rr = compatible_features(i,phi)
    keys,back = np.unique(feat.reshape(-1,7),axis=0,return_inverse=True)
    ok = keys[:,0]>=1095
    z = keys[ok]
    k = z[:,0]
    profiles += len(k)

    et = np.zeros((1576,len(cap)))
    pt = np.zeros((1576,7))
    for kk in map(int,np.unique(k)):
        for j,(den,h,S,T) in enumerate(cap):
            mass = F(kk*den,1575)
            r = bisect_left(S,mass)-1
            e = (T[r]+(mass-S[r])**2)/mass**2
            et[kk,j] = fh(F(up(scale*e),scale))
            if j<7:
                pt[kk,j] = fh(F(h[0])/mass)
    energy,peak = et[k],pt[k]
    for j,p in enumerate(selected):
        row = P.index(p)
        n = k*axes[row][1]
        energy[:,row] = div(z[:,1+2*j],n*n)
        peak[:,row] = div(z[:,2+2*j],n)

    ticks = upper_ticks(k,energy,peak)
    assert 0<int(ticks.min())<=int(ticks.max())<Q
    assert int(ticks.max())*M<2**63

    for j in sorted({0,len(k)//2,len(k)-1}):
        kk = int(k[j])
        _,_,_,en = contract(cap,kk)
        e = [F(up(scale*x),scale) for x in en]
        p0 = [F(h[0]*1575,kk*den) for den,h,*_ in cap[:7]]
        for jj,p in enumerate(selected):
            row = P.index(p)
            n = kk*axes[row][1]
            e[row] = F(int(z[j,1+2*jj]),n*n)
            p0[row] = F(int(z[j,2+2*jj]),n)
        v = A0*(1+sum(F(w,pd)*min(e[x] for x in ids)
                      for _,ids,w in terms))-1
        ell = U*(1-sum(p0))
        exact = envelope(kk,K7*(1+v/(ell*(1+v/(1-ell)))))
        assert F(int(ticks[j])-2,Q)<exact<=F(int(ticks[j]),Q)
        controls += 1

    ks = np.zeros(len(keys),dtype=np.int64)
    ks[ok] = ticks
    score = ks[back.reshape(10,16,781)]
    packet = np.zeros((10,ng),dtype=np.int64)
    count = np.zeros_like(packet)
    for l in range(10):
        s = score[l,rr,bi]
        np.add.at(packet[l],inv,s)
        np.add.at(count[l],inv,(s>0).astype(np.int64))
    physical[i] = keep,lid,packet,count

assert (profiles,controls)==(1337344,108)
print("profiles controls",profiles,controls)
by = {}
for J in dict.fromkeys(groups):
    who = np.full(values[0].shape,J[0],dtype=np.int16)
    best = values[J[0]].copy()
    for i in J[1:]:
        sw = values[i]>best
        who[sw] = i
        best[sw] = values[i][sw]
    assert best.min()>=1095
    total = mass = 0
    for i in J:
        keep,lid,packet,count = physical[i]
        excluded = np.setdiff1d(np.arange(len(LL)),keep)
        assert not np.any(who[excluded,:]==i)
        w = who[keep,:]==i
        total += int((packet[lid]*w).sum())
        mass += int((count[lid]*w).sum())
    assert mass==M and 0<total<2**63
    by[J] = total

totals = [by[J] for J in groups]
s,m = sum(totals),max(totals)
worst = [r for r,v in enumerate(totals) if v==m]
assert (s,m,worst)==(155940044968311763172,730590323972772871,[71,179])
bounds = up(F(1000*s,216*M)),up(F(1000*m,M))
assert bounds==(224202027299178,226886965867679)
print("totals",s,m,worst)
print("bounds",*bounds)
