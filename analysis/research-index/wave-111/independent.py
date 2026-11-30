from pathlib import Path

# Reuse the independently derived Wave 108 selector and pair capacity model.
# The pinned PR scripts are executed separately and are not inputs here.
prior = Path("inputs/wave108-independent.py").read_text()
marker = "tables=[{} for _ in range(4)]"
assert prior.count(marker) == 1
exec(compile(prior.split(marker)[0],"inputs/wave108-independent.py","exec"))

selected = tuple(P.index(p) for p in (43,127,271))
tworows = tuple(P.index(p) for p in (43,271))

def prices(k, prior_caps):
    ell, energies = capacity(prior_caps,k)
    _, v0 = variants(ell,energies)
    old_peaks = tuple(F(den_peak*1575,den*k) for den,den_peak,*_ in prior_caps[:7])
    top = envelope(k,K7*(1+excess(ell,v0)))
    ev = tuple(ceil(scale*x) for x in energies)
    return top, v0, old_peaks, ev

def read_score(k, data, stats, optimistic=False):
    top,v0,est_peaks,est_e = data
    peaks=list(est_peaks)
    e=list(est_e)
    for j,p in enumerate(P):
        if j in stats:
            energy,peak=stats[j]
            e[j]=ceil(scale*energy)
            peaks[j]=peak
        elif optimistic:
            e[j]=ceil(F(scale,p))
            peaks[j]=F(1,p)
    var=A0*(1+F(sum(w*min(e[j] for j in members) for _,members,w in terms),scale*pd))-1
    ell=U*(1-sum(peaks))
    assert 0<ell<1 and var>=0
    return envelope(k,K7*(1+excess(ell,min(var,v0))))

def row_stats(H):
    mass=sum(map(int,H))
    return F(sum(int(x)**2 for x in H),mass**2),F(int(max(H)),mass)

def full_row(phi,j,sites):
    p=P[j]
    a,b=axes[j]
    s,t=gcd(a,315),gcd(b,5)
    u=np.asarray([u for u,_ in sites],dtype=np.int64)
    v=np.asarray([v for _,v in sites],dtype=np.int64)
    us=(u[:,None]+315*np.arange(a//s))%a
    vs=(v[:,None]+5*np.arange(b//t))%b
    X=np.asarray([pow(3,phi[0]+2*i,p) for i in range(a)])
    Y=np.asarray([pow(5,phi[1]+18*i,p) for i in range(b)])
    labels=(X[us][:,:,None]+Y[vs][:,None,:])%p
    return np.bincount(labels.ravel(),minlength=p)

def literal_sites(phi,address):
    return [(u,v) for u,v in product(range(315),range(5))
            if all(tag(phi,u,v,p)!=x for p,x in zip(B,address))]

from math import gcd
from collections import defaultdict

rr=np.array(RR)
old={}
queued={}
wins_by_group={}
types_by_phi=defaultdict(list)
for z in types:
    j,k=divmod(z,1576)
    types_by_phi[j].append(k)

right11=np.repeat(np.arange(11),71)
right71=np.tile(np.arange(71),11)
scored=cleared=0
for i,phi in enumerate(PH):
    cap=table(phi)
    data={}
    for k in types_by_phi[i]:
        data[k]=prices(k,cap)
        old[i*1576+k]=data[k][0]
    all_left=np.array([[a,b] for a,b in LL])
    left=np.flatnonzero(
        ~np.isin(all_left[:,0],[tag(phi,u,0,7) for u in range(3)])
        & ~np.isin(all_left[:,1],[tag(phi,u,0,19) for u in range(9)]))
    allowed=np.flatnonzero(~np.isin(rr[:,0],[tag(phi,u,0,31) for u in range(15)]))
    assert len(left)==40 and len(allowed)==16*781
    uv=list(product(range(35),range(5)))
    m11=np.array([tag(phi,u,v,11) for u,v in uv])
    m71=np.array([tag(phi,u,v,71) for u,v in uv])
    live=(right11[:,None]!=m11[None,:]) & (right71[:,None]!=m71[None,:])
    counts=live.reshape(781,35,5).sum(axis=2)
    k_by_target=9*counts.sum(axis=1)
    ids=rr[allowed,1]*71+rr[allowed,2]
    assert np.all(values[i][np.ix_(left,inv[allowed])]==k_by_target[ids][None,:])

    exact=[]
    for j in selected:
        p=P[j]
        a,b=axes[j]
        g=gcd(a,35)
        assert g==(5 if p==271 else 7) and gcd(b,5)==1
        matrices= np.zeros((g,p),dtype=np.int64)
        for u in range(a):
            row=np.bincount([tag(phi,u,v,p) for v in range(b)],minlength=p)
            matrices[u%g]+=row
        fibers=np.stack([counts[:,s::g].sum(axis=1) for s in range(g)],axis=1)
        h=fibers@matrices
        assert np.all(h.sum(axis=1) == (k_by_target//9)*(a//g)*b)
        exact.append([row_stats(row) for row in h])

    stats_by_target=list(zip(*exact))
    stats_cache={}
    selected_scores=[]
    for target,(k,stats) in enumerate(zip(k_by_target,stats_by_target)):
        k=int(k)
        key=k,stats
        if key not in stats_cache:
            if k not in data:
                data[k]=prices(k,cap)
            start=data[k][0]
            rows=dict(zip(selected,stats))
            upper=read_score(k,data[k],rows)
            lower=read_score(k,data[k],rows,optimistic=True)
            assert 0<=lower<=upper<=start
            gain,room=start-upper,start-lower
            ok=room>0 and 10*gain>=9*room
            scored+=1
            cleared+=int(ok)
            stats_cache[key]=(gain,room,int(ok)) if ok else (0,0,0)
        selected_scores.append(stats_cache[key])

    # Retain the literal right index through pricing, then weight each one by
    # the number of qualified left addresses that actually win on its full class.
    take=np.flatnonzero([selected_scores[q][2] for q in ids])
    physical=allowed[take]
    gains=np.array([selected_scores[ids[j]] for j in take],dtype=object)
    queued[i]=(left,inv[physical],gains)
    if phi==(0,0):
        addr=(0,0,0,1,0)
        row,rc=LL.index(addr[:2]),inv[RR.index(addr[2:])]
        assert min(eligible(23),key=lambda i:(-values[i,row,rc],i))==i
        sites=literal_sites(phi,addr)
        assert len(sites)==k_by_target[71]==1449
        assert tuple(row_stats(full_row(phi,j,sites)) for j in selected)==stats_by_target[71]
        assert selected_scores[71]==(2385279323153,2622908120859,1)
        print("LITERAL 1513",addr,1449,*selected_scores[71])

assert (scored,cleared)==(7186,5756)
print("SIGNATURES",scored,cleared,flush=True)
assert len(old)==4232
for J in dict.fromkeys(groups):
    i_max=np.argmax(values[list(J)],axis=0)
    best=np.asarray(J)[i_max]
    wins_by_group[J]=best

slice_rows=[]
for J in groups:
    if J not in hist:
        raise AssertionError(J)
totals={}
for J,best in wins_by_group.items():
    baseline=sum(old[z]*n for z,n in hist[J].items())
    gain,room,count=0,0,0
    for i in J:
        left,full_keys,table_i=queued[i]
        if not len(full_keys):
            continue
        w=np.count_nonzero(best[left,:]==i,axis=0)[full_keys].astype(object)
        delta=w@table_i
        gain+=int(delta[0])
        room+=int(delta[1])
        count+=int(delta[2])
    assert 0<=gain<=room and gain*10>=room*9 and count<=M
    totals[J]=(baseline,gain,room,count)
for r,J in enumerate(groups):
    prev,gain,room,count=totals[J]
    slice_rows.append((prev,gain,room,count,prev-gain))
assert tuple(sum(row[j] for row in slice_rows) for j in range(5))==(
    15596729399831143504219462,1658207220448532392426,
    1806262348510123311605,438233290,15595071192610694971827036)
assert all(row[1]>0 for row in slice_rows)
maxval=max(row[-1] for row in slice_rows)
worst=[i for i,row in enumerate(slice_rows) if row[-1]==maxval]
assert maxval==73065889860241287529932 and worst==[23,131]
assert all(slice_rows[i][1:4]==(6688392412658960500,7258843512510744404,1856872) for i in worst)
overall=ceil(F(sum(row[-1] for row in slice_rows),216*100*M))
fixed=ceil(F(maxval,100*M))
assert (overall,fixed)==(224217363664916,226908261919849)
print("BOUNDS",overall,fixed,worst,flush=True)
for r,record in enumerate(slice_rows):
    print("SLICE",r,*record)

# Independently locate all physical addresses of the largest old score type.
J=groups[23]
assert J==groups[131]
z=max(hist[J],key=lambda z:(old[z],-z))
indices,k=divmod(z,1576)
assert (indices,k,hist[J][z],old[z])==(0,1095,120,28425554969176768)
best=wins_by_group[J]
i,j=np.nonzero((best==indices)&(values[indices]==k))
addresses=[LL[a]+RR[b] for a,rc in zip(i,j) for b in np.flatnonzero(inv==rc)]
assert len(set(addresses))==len(addresses)==120
phi=PH[indices]
data=prices(k,table(phi))
raw_sig=[set() for _ in P]
canon_sig=[set() for _ in P]
joints=[set(),set()]
gain=[0,0,0,0]
min_frac=F(1)
shifts=[]
for p,(a,b) in zip(P,axes):
    s,t=gcd(315,a),gcd(5,b)
    x={pow(9,u,p):u for u in range(a)}
    match={(x[h]%s,v%t) for v in range(b) for h in [pow(5,18*v,p)] if h in x}
    shifts.append((s,t,match))

for address in sorted(addresses):
    literal_ranks = {j: len(literal_sites(PH[j],address)) for j in J}
    assert min(J,key=lambda j:(-literal_ranks[j],j))==indices and literal_ranks[indices]==k
    sites=literal_sites(phi,address)
    stats={}
    keys=[]
    for j,p in enumerate(P):
        s,t,translations=shifts[j]
        compatible=np.zeros((s,t),dtype=np.int64)
        u,v=zip(*sites)
        np.add.at(compatible,(np.asarray(u)%s,np.asarray(v)%t),1)
        raw_sig[j].add(tuple(compatible.ravel()))
        key=min(tuple(np.roll(compatible,(x,y),axis=(0,1)).ravel()) for x,y in translations)
        canon_sig[j].add(key)
        keys.append(key)
        stats[j]=row_stats(full_row(phi,j,sites))
    joints[0].add(tuple(keys[j] for j in selected))
    joints[1].add(tuple(keys))
    s2=read_score(k,data,{j:stats[j] for j in tworows})
    s3=read_score(k,data,{j:stats[j] for j in selected})
    s7=read_score(k,data,stats)
    low=read_score(k,data,{j:stats[j] for j in selected},optimistic=True)
    assert data[0]>=s2>=s3>=s7>=low
    for i,s in enumerate([s2,s3,s7,low]):
        gain[i]+=data[0]-s
    min_frac=min(min_frac,F(data[0]-s3,data[0]-low))

visits=[sum(len(canon_sig[j])*prod(axes[j]) for j in rows)
        for rows in (tworows,selected,range(7))]
assert [len(x) for x in joints]==[120,120]
assert dict(zip(P,map(len,raw_sig)))=={43:6,127:9,211:80,631:120,883:9,271:80,379:9}
assert dict(zip(P,map(len,canon_sig)))=={43:4,127:6,211:80,631:120,883:6,271:80,379:6}
assert gain==[1721275787295718,1879067635916420,1959565024328725,1988168287394861]
assert visits==[4188,6834,1634418] and min_frac==F(14600323579203,15536586962864)
raw_visits=120*sum(prod(pair) for pair in axes)
assert raw_visits==2051640
print("CONTROL120",*gain,*visits,raw_visits,str(min_frac),flush=True)
