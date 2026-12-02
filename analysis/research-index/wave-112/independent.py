from pathlib import Path
wave111=Path("inputs/wave111-independent.py").read_text()
marker="rr=np.array(RR)"
assert wave111.count(marker)==1
exec(compile(wave111.split(marker)[0],"inputs/wave111-independent.py","exec"))

def compatible_count(s,r):
    # Generalized CRT: pairwise agreement is sufficient for the three congruences.
    g=gcd(35,s)
    last_common=gcd(s,15)
    t=np.arange(35)[:,None]
    j=np.arange(s)[None,:]
    agrees=(t-j)%g==0
    before=agrees*(315//lcm(35,s))
    conflict=agrees & ((t-r)%5==0) & ((j-r)%last_common==0)
    return before-conflict*(315//lcm(35,s,15))

rr=np.array(RR)
lefts=np.array(LL)
allowed={}
boards={}
seen=np.zeros((36,len(R)),dtype=bool)
for i,phi in enumerate(PH):
    good=np.ones(len(LL),dtype=bool)
    for j,(p,h) in enumerate(((7,3),(19,9))):
        good &= ~np.isin(lefts[:,j],[tag(phi,u,0,p) for u in range(h)])
    allowed[i]=np.flatnonzero(good)
    assert len(allowed[i])==40

for J in dict.fromkeys(groups):
    winners=np.asarray(J)[np.argmax(values[list(J)],axis=0)]
    boards[J]={i:np.count_nonzero(winners[allowed[i],:]==i,axis=0) for i in J}
    for i,n in boards[J].items():
        seen[i] |= n>0

templates={}
for j in selected:
    a,b=axes[j]
    s=gcd(a,315)
    assert gcd(b,5)==1
    templates[j]=(a,b,s,[compatible_count(s,r) for r in range(15)])
cohort={}
scored=passed=0
targets11=np.repeat(np.arange(11),71)
targets71=np.tile(np.arange(71),11)
target_index=rr[:,1]*71+rr[:,2]
for i,phi in enumerate(PH):
    image=[tag(phi,u,0,31) for u in range(15)]
    assert len(set(image))==15
    residues=np.full(31,-1,dtype=int)
    residues[image]=np.arange(15)
    active=residues[rr[:,0]]
    assert np.count_nonzero(active>=0)==15*781
    assert np.count_nonzero(active<0)==16*781
    # Exact disjointness from the prior branch for every physical right target;
    # the winner phase is held fixed before either branch predicate is applied.
    eligible_right=seen[i,inv] & (active>=0)
    old_right=seen[i,inv] & (active<0)
    assert not np.any(old_right & eligible_right)
    if not eligible_right.any():
        cohort[i]=np.empty(0,dtype=int),np.empty((0,3),dtype=object)
        continue
    grid=list(product(range(35),range(5)))
    rows11=np.array([tag(phi,u,v,11) for u,v in grid])
    rows71=np.array([tag(phi,u,v,71) for u,v in grid])
    N=((targets11[:,None]!=rows11)&(targets71[:,None]!=rows71)).reshape(781,35,5).sum(axis=2)
    row_mats={}
    for j,(a,b,s,_) in templates.items():
        p=P[j]
        mat=np.zeros((s,p),dtype=np.int64)
        for u in range(a):
            mat[u%s]+=np.bincount([tag(phi,u,v,p) for v in range(b)],minlength=p)
        row_mats[j]=mat
    cap=table(phi)
    by_k={}
    by_profile={}
    chosen=[]
    chosen_values=[]
    for r in range(15):
        indices=np.flatnonzero(eligible_right & (active==r))
        if not len(indices):
            continue
        loc=target_index[indices]
        Nr=N[loc]
        masses=Nr@(9-3*(np.arange(35)%5==r%5))
        assert np.all(values[i][np.ix_(allowed[i],inv[indices])]==masses[None,:])
        stats_per=[]
        for j,(a,b,s,q) in templates.items():
            H=(Nr@q[r])@row_mats[j]
            assert np.all(H.sum(axis=1)==masses*(a//s)*b)
            stats_per.append(list(map(row_stats,H)))
        for ix,k,stats in zip(indices,masses,zip(*stats_per)):
            k=int(k)
            key=k,stats
            if key not in by_profile:
                if k not in by_k:
                    by_k[k]=prices(k,cap)
                previous=by_k[k][0]
                exact=dict(zip(selected,stats))
                upper=read_score(k,by_k[k],exact)
                lower=read_score(k,by_k[k],exact,optimistic=True)
                assert 0<=lower<=upper<=previous
                gain,room=previous-upper,previous-lower
                accept=room>0 and 10*gain>=9*room
                by_profile[key]=(gain,room) if accept else None
                scored+=1
                passed+=int(accept)
            score=by_profile[key]
            if score is not None:
                chosen.append(ix)
                chosen_values.append((*score,1))
            if i==0 and tuple(rr[ix])==(2,0,0):
                addr=(0,0,2,0,0)
                g=inv[ix]
                row=LL.index(addr[:2])
                assert min(eligible(23),key=lambda i:(-values[i,row,g],i))==0
                sites=literal_sites(phi,addr)
                assert (r,k,len(sites))==(0,1470,1470)
                assert tuple(row_stats(full_row(phi,j,sites)) for j in selected)==stats
                assert score==(2222601674310,2434390141807)
                print("LITERAL",addr,r,k,*score,flush=True)
    cohort[i]=inv[chosen],np.asarray(chosen_values,dtype=object).reshape(-1,3)

assert (scored,passed)==(110451,103692)
print("SIGNATURES",scored,passed,flush=True)
from json import loads
prior_file=Path("inputs/wave111-slice-totals.json").read_bytes()
assert sha256(prior_file).hexdigest()==Path("inputs/wave111-slice-totals.sha256").read_text().strip()
prior=loads(prior_file)
assert len(prior)==216
totals={}
for J,wins in boards.items():
    result=[0,0,0]
    for i,n in wins.items():
        full_index,scoring=cohort[i]
        w=n[full_index].astype(object)
        for j,delta in enumerate(w@scoring):
            result[j]+=int(delta)
    totals[J]=result
new=[]
for r,J in enumerate(groups):
    prev=prior[r]
    old=int(prev["new"])
    gain,room,count=totals[J]
    assert prev["slice"]==r and 0<gain<=room and 10*gain>=9*room
    assert prev["updated"]+count<=M
    new.append((old,gain,room,count,old-gain,prev["updated"]+count))

expected=(15595071192610694971827036,666609413930481337871,
          718376541857050991055,111310589,15594404583196764490489165,549543879)
assert tuple(map(sum,zip(*new)))==expected
peak=max(row[4] for row in new)
worst=[r for r,row in enumerate(new) if row[4]==peak]
assert (peak,worst)==(73060637527846240190419,[23,131])
assert all(new[r][1:4]==(5252332395047339513,5643365231363127385,903370) for r in worst)
top=(ceil(F(sum(row[4] for row in new),216*100*M)),ceil(F(peak,100*M)))
assert top==(224207779521084,226891950647694)
print("TOTALS",*expected)
print("BOUNDS",*top,worst)
for r,row in enumerate(new):
    print("SLICE",r,*row)
