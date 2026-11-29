from collections import Counter
from hashlib import sha256
from itertools import combinations, product
from heapq import nlargest
import base_226 as base

R = {p:base.R[p] for p in base.panel}
assert len(R)==746
raw=''.join('%d\t%d\t%d\t%d\n'%((p,)+R[p]) for p in sorted(R)).encode()
assert sha256(raw).hexdigest()=='023b2feb438d7046ea7ffcc765dce12ae00e8bf651412251fb79bb2f1f7f604f'
core={7:1,43:0,11:1,5:0,23:0,67:3}
S=2310
masks=[]
for r,s,k in product(range(1,3),range(1,5),range(1,6)):
    M=[int(x%3!=r and x%21!=0 and x%5!=s and x%10!=0 and x%11 not in (0,k))
       for x in range(S)]
    assert sum(M)==819
    masks.append(M)
L=2573
groups={}
for p,(_,a,b) in sorted(R.items()):
    if p not in core:
        groups.setdefault(a,[]).append(p)
small={a:len(v) for a,v in groups.items() if a<L}
single=sum(len(v) for a,v in groups.items() if a>=L)
assert single==718 and small[39]==2 and small[65]==1

def sliding(M,a,k):
    flags=M*3
    hist=[0]*a
    for x,d in enumerate(flags[:L]):hist[x%a]+=d
    freq=[0]*(L//a+2)
    for n in hist:freq[n]+=1
    for i in range(S):
        need=k;ans=0
        for v in range(len(freq)-1,0,-1):
            d=min(need,freq[v]);ans+=d*v;need-=d
            if not need:break
        yield ans
        for j,d in ((i,-flags[i]),(i+L,flags[i+L])):
            if d:
                b=j%a;freq[hist[b]]-=1;hist[b]+=d;freq[hist[b]]+=1

def caps(pts,dims):
    return {a:sum(nlargest(k,Counter(x%a for x in pts).values())) for a,k in dims.items()}

def could_without_65(pts,budget):
    # Need to kill at least budget of pts using one 65 class and all other unassigned rows.
    dims={a:k for a,k in small.items() if a not in (39,65)}
    H=Counter(x%65 for x in pts)
    prev=sum(caps(pts,dims).values())
    for s,v in H.items():
        if v+prev<budget:continue
        left=[x for x in pts if x%65!=s]
        if v+sum(caps(left,dims).values())>=budget:return True
    return False

hard=[]
for j,M in enumerate(masks):
    flags=M*3
    prefix=[0]
    for d in flags:prefix.append(prefix[-1]+d)
    lim=[single]*S
    for a,k in small.items():
        for i,value in enumerate(sliding(M,a,k)):lim[i]+=value
    for i,u in enumerate(lim):
        n=prefix[i+L]-prefix[i]
        if n<=u:hard.append((j,i,n,u))
assert len(hard)==1308
remaining=[]
dims={a:k for a,k in small.items() if a!=39}
for j,i,n,u in hard:
    pts=[x for x in range(i,i+L) if masks[j][x%S]]
    H=Counter(x%39 for x in pts)
    rem=caps(pts,dims);prev=sum(rem.values())
    kept=False
    for a,b in combinations(H,2):
        hit=H[a]+H[b]
        if hit+prev+single<n:continue
        left=[x for x in pts if x%39 not in (a,b)]
        if hit+sum(caps(left,dims).values())+single<n:continue
        kept=True
        assert not could_without_65(left,n-single-hit)
    if kept:remaining.append((j,i,n,u))
assert remaining==[(2,19,908,909),(9,1440,909,909),(34,1658,909,909),(37,349,908,909)]
print("hard states",len(hard),"after 39",len(remaining),"after 65",0,flush=True)

assign=core.copy()
short={
39:[20,8],65:[23],71:[53],136:[19],193:[146,89,86,4],406:[117],
438:[347],579:[435,395],965:[948,942,939],1331:[1248],1351:[1238],
1544:[1053],1737:[855],2123:[444],2328:[237]}
assert set(short)==set(small)
for a,r in short.items():
    assert len(r)==len(groups[a])
    assign.update(zip(groups[a],r))
window=list(range(40,2612))
uncovered=[x for x in window if all(x%R[p][1]!=j%R[p][1] for p,j in assign.items())]
rest=sorted(R.keys()-assign.keys())
assert len(rest)==len(uncovered)==718
assign.update(zip(rest,uncovered))
n,m=0,1
for p,j in sorted(assign.items()):
    q=R[p][0]; target=(pow(9,j,q)+pow(5,18,q))%q
    n+=m*((target-n)*pow(m,-1,q)%q)
    m*=q
height=9**window[-1]+5**18
if n<=height:n+=m*((height-n)//m+1)
assert n>height and m.bit_length()==15438
assert sha256(n.to_bytes((n.bit_length()+7)//8,'big')).hexdigest()=='cd97413b80f79942da63b42e1c30f76d8f15be5c58161bf62cef6725bf1236cb'
for x in window:
    p=next(p for p,j in assign.items() if x%R[p][1]==j%R[p][1])
    q=R[p][0];assert (n-pow(9,x,q)-pow(5,18,q))%q==0
print("PASS: sharp 2573; original CRT target covers 2572; target bits",n.bit_length())
