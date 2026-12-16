#!/usr/bin/env python3
"""Here: python3 -I -B -S code/rank_fit.py 24 code/receipts/rpool{2,20,100}.txt"""
from bisect import bisect_right
from collections import Counter,defaultdict
from math import isqrt
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from rank_pool import D,beta,parse,scale,dual,ceiling_root

def fit(cells,iterations):
    # H=sum_{x>0} f[x] 1_[0,x/D). Choose xi=H/norm(H), then round integrals down.
    buckets=[];f=Counter()
    for j,row in sorted(cells.items()):
        s=0;r=[(0,0)]
        for code,w in sorted(row.items(),reverse=True):
            s+=w
            r.append((s,r[-1][1]+int(w*scale(code))))
        buckets.append([(x,r[-1][1]-c) for x,c in r])
        f[s]+=1
    if not buckets:return 0,0,0
    best=-1;at=0;upper=D*1000000
    # Each update uses whole prefixes. Only explicit dual values certify the lower bound.
    fullcap=0
    for it in range(1,iterations+1):
        knots=sorted(f)
        count=sum(f.values())
        left=[0];right=[count]
        n=0;x0=0
        for x in knots:
            n+=(x-x0)*count**2
            left.append(left[-1]+x*f[x])
            count-=f[x];right.append(count)
            x0=x
        assert count==0
        norm=ceiling_root(n*D)
        def area(x):
            i=bisect_right(knots,x)
            return (left[i]+right[i]*x)*D//norm
        if it==1:assert sum(area(x)*r for x,r in f.items())<=norm
        sol=[min((area(x)+c,x,c) for x,c in choices) for choices in buckets]
        val=sum(v for v,x,c in sol)
        if it==1:assert val==dual(cells)[0]
        if val>best:best=val;at=it
        # Diagnostics only: feasible average on the *rounded relaxation*.
        upper=min(upper,(norm+fullcap+it*(it+1)//2-1)//(it*(it+1)//2))
        for v,x,c in sol:
            if x:f[x]+=it+1
            fullcap+=c*(it+1)
        assert upper>=best
    return best,at,upper
def collect(names):
    modes=[defaultdict(lambda:defaultdict(Counter)) for _ in range(2)]
    z=400000000
    for name in names:
        h,cells=parse(Path(name).read_text())
        assert h[0]==400000000 and h[1]==z and h[3:5]==[10000,0]
        z=h[2]
        for (q,m,l,k),(n,w) in cells.items():
            for md,j in zip(modes,(m,l)):md[q][j][k]+=w
    return modes
def show(names,it):
    for md in collect(names):
        r=[fit(md.get(i,{}),it) for i in range(6)]
        print('at',[x[1] for x in r])
        for k in (0,2):
            vals=[x[k] for x in r]
            v=sum((p*D+1000000*y)**2 for p,y in zip(beta,vals))
            print('lower' if k==0 else 'rounded-input diagnostic','x10^12',[x*10**12//D for x in vals],'all x10^15',v*1000//D**2)
if __name__=='__main__':
    assert __debug__ and int(sys.argv[1])>=1
    show(sys.argv[2:],int(sys.argv[1]))
