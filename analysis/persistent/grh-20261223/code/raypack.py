"""Here: python3 -I -B -S code/raypack.py | cmp - code/receipts/raypack.txt"""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from random import Random
def marked(x,y,lines,q):
    return sum((1<<i) for i,(a,b,c) in enumerate(lines) if (b*x+c*y)%q**a==0)
def direct(lines,q,D):
    return Counter(marked(x,y,lines,q) for x in range(D) for y in range(D))
def compact(lines,q,A):
    allmask=(1<<len(lines))-1
    counts=Counter({allmask:1})
    for d in range(A):
        base=0;at=Counter()
        for i,(a,b,c) in enumerate(lines):
            if a<=d:base|=1<<i
            else:
                # Normalized normal vector type and its residue at depth a-d.
                assert b==1 or (b%q==0 and c==1)
                at[a-d,b==1,(c if b==1 else b)%q**(a-d)]|=1<<i
        # Remove all strictly nested cells from each parent, keeping their total count.
        children=Counter()
        total=(q+1)*q**(A-d-1)
        for k,t,x in at:
            key=None
            for j in range(k-1,0,-1):
                r=j,t,x%q**j
                if r in at:key=r;break
            children[key]+=q**(A-d-k)
        size=q**(A-d-1)*(q-1)
        counts[base]+=(total-children[None])*size
        for k,t,x in at:
            mask=base
            for j in range(1,k+1):mask|=at[j,t,x%q**j]
            h=q**(A-d-k)-children[k,t,x]
            assert h>=0
            counts[mask]+=h*size
    return +counts
def packing(entries,demand):
    # Maximal shipment by alternating paths, with integer capacities.
    groups=sorted(entries)
    n=len(demand)
    y=list(demand)
    left=[entries[g]for g in groups]
    flow=Counter()
    while True:
        path={i:None for i,v in enumerate(y) if v}
        order=list(path)
        end=None
        for v in order:
            if v<n:near=(n+h for h,g in enumerate(groups) if g>>v&1)
            else:
                if left[v-n]:
                    end=v;break
                near=(i for i in range(n) if flow[i,v-n]>0)
            for w in near:
                if w not in path:
                    order.append(w);path[w]=v
        if end is None:return sum(y)
        add=left[end-n];route=[];v=end
        while path[v] is not None:
            i=path[v]
            if v<n:
                add=min(add,flow[v,i-n]);route.append((v,i-n,-1))
            else:route.append((i,v-n,1))
            v=i
        add=min(add,y[v]);assert add>0
        left[end-n]-=add;y[v]-=add
        for a,b,e in route:
            flow[a,b]+=add*e
            assert flow[a,b]>=0

def main():
    gen=Random(20261230)
    def atom(q,a):
        if gen.randrange(q+1):return (a,1,gen.randrange(q**a))
        return (a,q*gen.randrange(q**(a-1)),1)
    cases=pts=sets=checks=failed=traps=0
    for q,A in ((3,1),(3,2),(3,3),(3,4),(5,2),(5,3),(7,2),(11,2)):
        D=q**A
        for _ in range(12):
            r=atom(q,A)
            lines=[r,r,atom(q,1)]+[atom(q,gen.randrange(1,A+1))for i in range(5)]
            cells=compact(lines,q,A)
            assert cells==direct(lines,q,D) and sum(cells.values())==D*D
            assert len(cells)<=1+A*(1+len(lines))
            cases+=1;pts+=D*D
            covered=[sum(w for m,w in cells.items()if x&m)for x in range(256)]
            sets+=255
            each=[covered[1<<i]for i in range(8)]
            assert each==[D*D//q**a for a,b,c in lines]
            for i in range(24):
                d=[gen.randrange(1+k)for k in each]
                missing=max(sum(v for j,v in enumerate(d)if x>>j&1)-c
                            for x,c in enumerate(covered))
                assert packing(cells,d)==missing
                checks+=1;failed+=int(missing>0)
                traps+=int(missing>0 and sum(d)<=covered[-1])
    print('tables points nonempty_sets',cases,pts,sets)
    print('flows infeasible individual_and_total_pass',checks,failed,traps)
    assert 0<traps<failed<checks
    print('PASS')
if __name__=='__main__':main()
