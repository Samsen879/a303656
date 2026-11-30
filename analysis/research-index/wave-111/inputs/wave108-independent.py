from bisect import bisect_left
from collections import Counter
from fractions import Fraction as F
from functools import cache
from hashlib import sha256
from itertools import accumulate, combinations, product
from math import ceil, isqrt, lcm, prod
from pathlib import Path
import gzip
import json
import numpy as np

B=(7,19,31,11,71)
P=(43,127,883,211,631,271,379)
LL=list(product(range(7),range(19)))
RR=list(product(range(31),range(11),range(71)))
PH=list(product(range(2),range(18)))
M=prod(B)
d0=prod(F(p-1,p) for p in B)
raw=Path("inputs/sf35803_extension_certificate.json.gz").read_bytes()
assert sha256(raw).hexdigest()=="3700141f7ecac7b7cc20e4e4f0a1e304e841a0b994e347ec8b8975cead04e540"
moves=list(reversed(json.loads(gzip.decompress(raw))["moves"]))
first=[]
for move in moves[:10]:
    assert "block" not in move
    first+= [(p,move["ell"]-i) for i,p in enumerate(sorted(move["rows"]))]
assert [p for p,q in first[:10]]==list(B)+[43,127,211,631,883]
assert first[18:22]==[(271,3),(2971,2),(379,3),(4159,2)]
def factor(p,q):
    return 1+F(p-q,p*p*(q-1))
K7=F(1134736,10**6)/prod(factor(p,q) for p,q in first[:10])/factor(271,3)/factor(379,3)
assert K7==F(5599846886281208898725427468173385767431556053,
             5417061162504744415522843213079608981933593750)
print("K7",K7,flush=True)

def tag(phi,u,v,p):
    c,d=phi
    return (pow(3,c+2*u,p)+pow(5,d+18*v,p))%p

def eligible(r):
    return tuple(i for i,(c,d) in enumerate(PH)
                 if (r-3**c-5**d)%8 in (0,1,2,4,5)
                 and ((r-5**d)%3!=0 or (r-5**d)%27 in (9,18)))

# Direct physical split of u modulo 9 and 105, glued by the common residue modulo 3.
# This reconstructs the packets without the frozen prepare(), packet() or score().
left,rights=[],[]
for phi in PH:
    l=np.array([[sum(tag(phi,x+3*j,0,7)!=a and tag(phi,x+3*j,0,19)!=b
                        for j in range(3)) for x in range(3)] for a,b in LL],
               dtype=np.int16)
    a=np.array([tag(phi,u,0,31) for u in range(105) for v in range(5)])
    b=np.array([tag(phi,u,v,11) for u in range(105) for v in range(5)])
    c=np.array([tag(phi,u,v,71) for u in range(105) for v in range(5)])
    right=np.empty((len(RR),3),dtype=np.int16)
    for j in range(3):
        cells=np.flatnonzero(np.tile(np.repeat(np.arange(3),5),35)==j)
        t31=np.arange(31)[:,None]!=a[cells][None,:]
        t11=np.repeat(np.arange(11),71)[:,None]!=b[cells][None,:]
        t71=np.tile(np.arange(71),11)[:,None]!=c[cells][None,:]
        right[:,j]=(t31.astype(np.int16)@(t11&t71).astype(np.int16).T).ravel()
    left.append(l)
    rights.append(right)
stack=np.stack(rights,axis=1)
R,inv=np.unique(stack.reshape(len(RR),108),axis=0,return_inverse=True)
R=R.reshape(len(R),36,3)
assert len(R)==7552
mult=np.bincount(inv)
values=np.asarray([l@R[:,i,:].T for i,l in enumerate(left)])
weights=np.tile(mult,len(LL))
groups=[eligible(r) for r in range(216)]
hist={}
ties={}
for J in dict.fromkeys(groups):
    scores=values[list(J)]
    ii=np.argmax(scores,axis=0)
    winner=np.asarray(J)[ii]
    k=np.take_along_axis(scores,ii[None,:,:],axis=0)[0]
    assert 1095<=k.min()<=k.max()<=1575
    assert np.all(scores[ii,np.arange(len(LL))[:,None],np.arange(len(R))[None,:]]==k)
    n=np.zeros(36*1576,dtype=np.int64)
    np.add.at(n,(winner*1576+k).ravel(),weights)
    assert int(n.sum())==M
    hist[J]={int(z):int(n[z]) for z in np.flatnonzero(n)}
    ties[J]=int(weights[(scores==k).sum(axis=0).ravel()>1].sum())
types=sorted(set().union(*(h.keys() for h in hist.values())))
total=sum(sum(hist[J].values()) for J in groups)
minimum=min(z%1576 for z in types)
floor_mass=sum(w for J in groups for z,w in hist[J].items() if z%1576==minimum)
assert (len(hist),total,minimum,floor_mass,len(types))==(114,695533608,1095,18861,4232)
target=(1,0,13,6,26)
winner=min(eligible(1),key=lambda i:(-sum(
    all(tag(PH[i],u,v,p)!=a for p,a in zip(B,target))
    for u,v in product(range(315),range(5))),i))
assert PH[winner]==(1,3)
assert sum(all(tag(PH[winner],u,v,p)!=a for p,a in zip(B,target))
           for u,v in product(range(315),range(5)))==1095
dg=sha256()
for J in groups:
    for z,w in sorted(hist[J].items()):
        dg.update(f"{z}:{w};".encode())
    dg.update(b"\n")
assert dg.hexdigest()=="265555016f9e1546241563f1307c0c388a9a5d33f17f37914730942151e167f0"
print("Independent literal-selector histogram",len(hist),total,minimum,floor_mass,len(types),
      dg.hexdigest(),"weighted ties",sum(ties[J] for J in groups),flush=True)

seed = 566731091
low_class = seed % 216
assert low_class == 11
literal_counts = {
    i: sum(all(tag(PH[i],u,v,p) != seed % p for p in B)
           for u,v in product(range(315),range(5)))
    for i in eligible(low_class)
}
native_winner = min(literal_counts, key=lambda i: (-literal_counts[i], i))
assert PH[native_winner] == (0,5) and literal_counts[native_winner] == 1341

def order(g,p):
    n=p-1
    for q in range(2,isqrt(n)+1):
        while n%q==0 and pow(g,n//q,p)==1:
            n//=q
    for q in (n,):
        if q>1 and g%p==1:
            n=1
    # Finish using the actual divisors of p-1; the first pass is only an optimization.
    assert pow(g,n,p)==1
    return next(k for k in range(1,n+1) if n%k==0 and pow(g,k,p)==1)

axes=[(order(9,p),order(pow(5,18,p),p)) for p in P]
pairs=list(combinations(range(7),2))
dims={q:7+i for i,q in enumerate(pairs)}
terms=[]
for r in range(1,8):
    for I in combinations(range(7),r):
        terms.append((I,tuple(I)+tuple(dims[j] for j in combinations(I,2)),
                      prod(P[j]-2 for j in range(7) if j not in I)))
pd=prod(p-2 for p in P)
scale=10**18
U=prod(F(p,p-1) for p in P)
A0=prod(F(p*(p-2),(p-1)**2) for p in P)
C,D,E=(F(x,10**24) for x in (
    271772074279126736580,759407019371064967,291803558458345998))
A=1/(1-E)
beta=(C-D)/(1-E)

def table(phi):
    grids=[np.array([[tag(phi,u,v,p) for v in range(b)] for u in range(a)],
                    dtype=np.int32) for p,(a,b) in zip(P,axes)]
    histograms=[np.bincount(a.ravel()) for a in grids]
    for i,j in pairs:
        a,b=(lcm(x,y) for x,y in zip(axes[i],axes[j]))
        expand=lambda k:np.tile(grids[k],(a//axes[k][0],b//axes[k][1]))
        histograms.append(np.bincount((expand(i)*P[j]+expand(j)).ravel()))
    out=[]
    for h in histograms:
        h=sorted((int(x) for x in h if x),reverse=True)
        out.append((sum(h),h[0],list(accumulate(h,initial=0)),
                    list(accumulate((x*x for x in h),initial=0))))
    return out

def capacity(caps,k):
    peaks=[]
    es=[]
    for den,peak,S,T in caps:
        x=den*k
        # Bounded rational support, using integer-scaled breaks.
        z=bisect_left(S,(x+1574)//1575)-1
        peaks.append(F(1575*peak,x))
        es.append(F(1575**2*T[z]+(x-1575*S[z])**2,x*x))
    return U*(1-sum(peaks[:7])),es

def variants(ell,es):
    e=[ceil(scale*x) for x in es]
    single=A0*(1+sum(w*min(es[i] for i in I) for I,_,w in terms)/pd)-1
    pair=A0*(1+F(sum(w*min(e[i] for i in J) for _,J,w in terms),scale*pd))-1
    pair=min(single,pair)
    assert 0<ell<1 and single>=pair>=0
    return single,pair
def excess(ell,v):
    return v*(1-ell)/(ell*(1-ell+v))
def envelope(k,a):
    m=F(k,1575)/d0
    upper=F(7,4)*m
    lower=(upper-m)/(F(7,4)*a-1)
    w=(upper-m)/(upper-lower)
    return ceil(10**20*(1-w*lower/(A*lower+beta)-(1-w)*upper/(A*upper+beta)))

tables=[{} for _ in range(4)]
peak=0
for i,phi in enumerate(PH):
    cap=table(phi)
    ell0,es0=capacity(cap,1095)
    per_phase=excess(ell0,variants(ell0,es0)[0])
    peak=max(peak,ceil(per_phase*10**12))
    for z in types:
        owner,k=divmod(z,1576)
        if owner!=i:
            continue
        ell,es=capacity(cap,k)
        single,pair=variants(ell,es)
        values=(F(926977884,10**12),per_phase,excess(ell,single),excess(ell,pair))
        for t,v in zip(tables,values):
            t[z]=envelope(k,K7*(1+v))
    if phi==(0,5):
        ell,es=capacity(cap,1341)
        v0,v1=variants(ell,es)
        rows=[tuple(tag(phi,u,v+5*j,p) for p in (43,127))
              for u,v in product(range(315),range(5))
              if all(tag(phi,u,v,p)!=566731091%p for p in B) for j in range(7)]
        n=len(rows)
        energies=[F(sum(w*w for w in Counter(proj).values()),n*n)
                  for proj in ([a for a,b in rows],[b for a,b in rows],rows)]
        assert (n,*energies,es[7])==(9387,F(84295,3263547),F(262319,29371923),
                                       F(23641,9790641),F(250769,88115769))
        assert energies[0]*energies[1]<energies[2]<es[7]<min(es[:2])
        assert (ceil(scale*v0),ceil(scale*v1))==(392539760464490,386413895743302)
assert peak==926977884
assert all(tables[0][z]>=tables[1][z]>=tables[2][z]>tables[3][z] for z in types)
expected=[(224367784326871,227054029949746),(224337384408248,227018378609753),
          (224242608288273,226930459504061),(224241204457099,226929032918468)]
all_totals=[]
for j,t in enumerate(tables):
    q=[sum(t[z]*w for z,w in hist[J].items()) for J in groups]
    all_totals.append(q)
    cap=(ceil(F(sum(q),216*100*M)),ceil(F(max(q),100*M)))
    assert cap==expected[j]
    if j>=2:
        assert [i for i,v in enumerate(q) if v==max(q)]==[23,131]
    print("Independent projection",j,sum(q),max(q),*cap,flush=True)
for r,row in enumerate(zip(*all_totals)):
    print("SLICE",r,*row)

sig = sha256()
for address in types:
    values = [address, *(table[address] for table in tables)]
    sig.update((" ".join(map(str, values)) + "\n").encode("ascii"))
print("TYPE_SCORES", len(types), sig.hexdigest())
