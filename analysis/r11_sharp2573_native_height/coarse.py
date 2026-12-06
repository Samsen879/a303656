# Run beside #226's frozen verify.py as base_226.py.
from collections import Counter, defaultdict
from itertools import product
from heapq import nlargest
import base_226 as base

core = {7,43,11,5,23,67}
R = {p:base.R[p] for p in base.panel}
assert len(R)==746 and all(p in R for p in core)
N=2310
def masks():
    for r3,r5,k11 in product(range(1,3),range(1,5),range(1,6)):
        M=[int(x%3!=r3 and x%21!=0 and x%5!=r5 and x%10!=0
               and x%11 not in (0,k11)) for x in range(N)]
        assert sum(M)==819
        yield M
P={p:R[p][1] for p in R.keys()-core}
def check(L):
    periods=Counter(P.values())
    group={a:k for a,k in periods.items() if a<L}
    single=sum(k for a,k in periods.items() if a>=L)
    best=L
    for M in masks():
        flags=(M*((L+N+N-1)//N))
        core_count=sum(flags[:L])
        spare=[0]*N
        for j in range(N):
            spare[j]=core_count-single
            core_count+=flags[j+L]-flags[j]
        for a,k in group.items():
            hist=[0]*a; freq=[0]*(L//a+2)
            for x in range(L):
                hist[x%a]+=flags[x]
            for v in hist:freq[v]+=1
            for j in range(N):
                left,cap=k,0
                for v in range(len(freq)-1,0,-1):
                    n=min(left,freq[v]);cap+=n*v;left-=n
                    if not left:break
                spare[j]-=cap
                if j in (0,1,17,123,933,2309):
                    h=Counter(x%a for x in range(j,j+L) if flags[x])
                    assert cap==sum(nlargest(k,h.values()))
                for x,d in ((j,-flags[j]),(j+L,flags[j+L])):
                    if d:
                        z=x%a;b=hist[z];freq[b]-=1;hist[z]+=d;freq[b+d]+=1
        best=min(best,min(spare))
    return best

obs={L:check(L) for L in (2582,3750,4620)}
assert obs=={2582:1,3750:337,4620:593}
print("uniform survivors:",obs,flush=True)
short={13:29,79:38,131:23,82219:62,17:121,6563:116,29723:172,167911:146,
       679747:34,29:117,73:207,12739:138,251287:435,1931:24,5791:354,63691:133,
       513767:318,175631:338,193:705,1928071:845,4233263:75,97:144}
a={7:1,43:0,11:1,5:0,23:0,67:3};a.update(short)
assert set(short)=={p for p in R.keys()-core if R[p][1]<2570}
low=list(range(19,2589))
uncovered=[x for x in low if all(x%R[p][1]!=t%R[p][1] for p,t in a.items())]
remaining=sorted(R.keys()-a.keys())
assert len(uncovered)==len(remaining)==718
a.update(dict(zip(remaining,uncovered)))
n,mod=0,1; target={}
for p,t in sorted(a.items()):
    m=R[p][0];u=(pow(9,t,m)+pow(5,18,m))%m
    target[p]=u
    n+=mod*((u-n)*pow(mod,-1,m)%m);mod*=m
height=9**max(low)+5**18
if n<=height:n+=mod*((height-n)//mod+1)
assert mod.bit_length()==15438 and n>height
assert all(n%R[p][0]==u for p,u in target.items())
for x in low:
    p=next(p for p,t in a.items() if x%R[p][1]==t%R[p][1])
    m=R[p][0]
    assert (n-pow(9,x,m)-pow(5,18,m))%m==0
print("PASS: one actual target covers 2570 points with positive remainders")
