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

J = tuple(eligible(23))
assert J == tuple(eligible(131))
cache_by_phase = {}

def bound(z):
    i,k = divmod(z,1576)
    if i not in cache_by_phase:
        cache_by_phase[i] = caps(PH[i]) + joint_caps(PH[i])
    ell,_,V,_ = contract(cache_by_phase[i],k)
    return project(k,ell,V)

z = max(hist[J],key=lambda z:(bound(z),-z))
i,k = divmod(z,1576)
phi = PH[i]
assert (phi,k,hist[J][z],bound(z)) == (
    (0,0),1095,120,28425554969176768)

# Recover one literal address of this type in the fixed selector order.
who = np.full(values[0].shape,J[0],dtype=np.int32)
best = values[J[0]].copy()
for j in J[1:]:
    swap = values[j]>best
    best[swap] = values[j][swap]
    who[swap] = j
left,right_class = map(int,np.argwhere((who==i)&(best==k))[0])
right = int(np.flatnonzero(inv==right_class)[0])
target = LL[left]+RR[right]
assert target==(6,8,6,7,65)

tag = ns["label"]

def live(phase,address):
    return [(u,v) for u,v in product(range(315),range(5))
            if all(tag(phase,u,v,p)!=t for p,t in zip(B,address))]

def check_winner(address):
    counts = {j:len(live(PH[j],address)) for j in J}
    assert max(J,key=lambda j:(counts[j],-j))==i
    assert counts[i]==k

def row_projection(W,p,a,b):
    s,t = gcd(315,a),gcd(5,b)
    cells = Counter((u%s,v%t) for u,v in W)
    H = Counter()
    for u,v in product(range(a),range(b)):
        w = cells[u%s,v%t]
        if w:
            H[tag(phi,u,v,p)] += w
    direct = Counter(tag(phi,u+315*j,v+5*h,p) for u,v in W
                     for j,h in product(range(a//s),range(b//t)))
    assert H==direct and sum(H.values())==len(W)*(a//s)*(b//t)
    n = sum(H.values())
    return F(sum(w*w for w in H.values()),n*n),F(max(H.values()),n)

check_winner(target)
W = live(phi,target)
single = [row_projection(W,p,a,b) for p,(a,b) in zip(P,axes)]
energy,peaks = map(tuple,zip(*single))
assert energy[0]==F(1520831,58752225)

other = (6,8,6,7,10)
check_winner(other)
e_other,_ = row_projection(live(phi,other),43,*axes[0])
assert e_other==F(304111,11750445) and e_other!=energy[0]

ell,_,vold,en = contract(cache_by_phase[i],k)
assert all(x<=y for x,y in zip(energy,en))
ell2 = U*(1-sum(peaks))
ep = [up(scale*x) for x in energy+tuple(en[7:])]
vnew = A0*(1+F(sum(w*min(ep[j] for j in ids)
                   for _,ids,w in terms),scale*pd))-1
first_order = sum((p*e-1)/(p-1)**2 for p,e in zip(P,energy))
assert 0<first_order<=vnew<vold and 0<ell<=ell2

variance = tuple(up(10**24*v) for v in (vold,vnew,first_order))
scores = (project(k,ell,vold),project(k,ell,vnew),
          project(k,ell2,vnew),project(k,ell2,first_order))
assert variance==(
    701121093737981324236,180206488884037019667,179167968783697825390)
assert scores==(
    28425554969176768,28408995593862562,28408786164614541,28408754226004535)
assert up(10**24*(vnew-first_order))==1038520100339194278
print("winner",phi,k,target,hist[J][z])
print("same type, distinct 43 energies",energy[0],e_other)
print("variance",*variance)
print("scores",*scores)
