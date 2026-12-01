"""Allocation-keyed two-axis fixed-chart proof; requires pinned split_cost.py."""
from collections import defaultdict
from heapq import heappop, heappush
from itertools import product
from math import gcd, isqrt, prod

from split_cost import divide, fail, pinned, require, search


def valuation(n,p):
    e=0
    while n%p==0:
        n,e=n//p,e+1
    return e


def allocations(A,anchor,primes,modes):
    """modes: (delta vector, nonnegative cost); return exact prime vectors."""
    require(type(A) is int and type(anchor) is int and A>0 and anchor>0 and A%anchor==0)
    require(len(set(primes))==len(primes) and all(type(p) is int and p>1
            and all(p%q for q in range(2,isqrt(p)+1)) for p in primes))
    caps=tuple(valuation(A,p) for p in primes)
    old=tuple(valuation(anchor,p) for p in primes)
    core=divide(anchor,prod(p**e for p,e in zip(primes,old)))
    other=divide(A,core*prod(p**e for p,e in zip(primes,caps)))
    require(gcd(core*other,prod(primes))==1)
    table={}
    for delta,cost in modes:
        require(type(cost) is int and cost>=0 and len(delta)==len(primes)
                and all(type(e) is int for e in delta))
        key=tuple(e+d for e,d in zip(old,delta))
        require(all(0<=e<=f for e,f in zip(key,caps)))
        c=min(cost,table[key][2]) if key in table else cost
        a=core*prod(p**e for p,e in zip(primes,key))
        b=other*prod(p**(f-e) for p,e,f in zip(primes,key,caps))
        require(a*b==A)
        table[key]=(a,b,c)
    return table


def union(windows):
    """Disjoint integer segments labelled by the minimum active row cost."""
    events=defaultdict(list)
    for i,(l,r,c) in enumerate(windows):
        require(l<=r)
        events[l].append((i,c))
        events[r+1].append((i,None))
    xs=sorted(events)
    heap, active, out = [],set(),[]
    for x,y in zip(xs,xs[1:]):
        for i,c in events[x]:
            if c is None:
                active.remove(i)
            else:
                active.add(i)
                heappush(heap,(c,i))
        while heap and heap[0][1] not in active:
            heappop(heap)
        if heap:
            c=heap[0][0]
            if out and out[-1][1]+1==x and out[-1][2]==c:
                out[-1]=(out[-1][0],y-1,c)
            else:
                out.append((x,y-1,c))
    return out


def cover(table,S,lo,hi,core,groups,M,heads,budget,proof=None):
    """Exact coverage on the supplied allocation table and plus chart."""
    require(all(type(v) is int for v in (S,lo,hi,core,M,budget))
            and 0<=lo<=hi and S>0 and core>0 and M>0 and budget>=0)
    mod=2*M
    require(all(type(h) is int and 0<=h<M for h in heads))
    doubled={2*h for h in heads}
    stock=core*prod(q for q,_ in groups)
    require(stock>0 and S%stock==0 and gcd(stock,mod)==1)
    by=defaultdict(list)
    pruned=[]
    for key,(a,b,c) in sorted(table.items()):
        require(all(type(v) is int for v in (a,b,c)) and a>0 and b>0 and c>=0)
        K=a*a+b*b
        if c>budget or K+2*S>2*hi:
            pruned.append(key)
            continue
        s=K%mod
        shift=(K-s)//2
        by[s].append((key,shift,lo-shift,hi-shift,c))
    if proof is not None:
        require(type(proof) is list)
    certificate, hits, empty_class = [],{},0
    for s,rows in sorted(by.items()):
        classes=[(d,mod) for d in range(mod) if gcd(d,mod)==1
                 and (s+d*d+(S*pow(d,-1,mod))**2)%mod in doubled]
        if not classes:
            empty_class+=len(rows)
            continue
        windows=[(max(0,l),r,c) for _,_,l,r,c in rows if max(0,l)<=r]
        for l,r,c in union(windows):
            key=(s,l,r,budget-c)
            ranks=None
            if proof is not None:
                require(len(certificate)<len(proof))
                key0,ranks=proof[len(certificate)]
                require(tuple(key0)==key and type(ranks) is list)
            found,ranks=search(s,S,l,r,core,groups,classes,budget-c,ranks)
            certificate.append((key,ranks))
            for (d,V),cost in found.items():
                for row,shift,ll,rr,a_cost in rows:
                    if ll<=V<=rr and a_cost+cost<=budget:
                        U=V+shift
                        require(lo<=U<=hi and U%M in heads)
                        hits[row,d,U]=a_cost+cost
    require(proof is None or len(certificate)==len(proof))
    return hits,certificate,(len(pruned),empty_class,len(certificate))


def obstruction(args,budget,proof,admit):
    """Replay a no-hit claim for a caller's exact final predicate."""
    require(type(proof) is list)
    hits=cover(*args,budget,proof)[0]
    table,S=args[:2]
    for key,d,U in hits:
        a,b,_=table[key]
        require(not admit(a,b,d,divide(S,d),U))
    return len(hits)


PAIRS=((37,41),(109,103),(433,409),(613,647),(13,1871))


def real():
    (K,S,lo,hi,core,groups,_),dstar=pinned()
    A=divide(3**92378-3**22610,2)
    a=(isqrt(K+2*A)-isqrt(K-2*A))//2
    b=divide(A,a)
    require(a*a+b*b==K and all(a%p==b%q==0 for p,q in PAIRS))
    primes=tuple(p for pair in PAIRS for p in pair)
    bits=list(product((0,1),repeat=5))
    modes=[(tuple(z for bit in bs for z in (-bit,bit)),0) for bs in bits]
    table=allocations(A,a,primes,modes)
    anchor=tuple(valuation(a,p) for p in primes)
    labels={tuple(x+y for x,y in zip(anchor,delta)):sum(bit<<i for i,bit in enumerate(bs))
            for (delta,_),bs in zip(modes,bits)}
    require(len(table)==len(labels)==32)
    args=(table,S,lo,hi,core,groups,192,{155})
    return args,labels,dstar


def replay():
    args,labels,dstar=real()
    low,p0,s0=cover(*args,2)
    high,p1,s1=cover(*args,3)
    require(obstruction(args,2,p0,lambda a,b,d,e,U: fail(U) is None)==len(low)==8)
    require(cover(*args,3,p1)[0]==high and len(high)==12)
    good=[(z,d,U,c) for (z,d,U),c in high.items() if fail(U) is None]
    require(len(good)==1 and labels[good[0][0]]==0 and good[0][1]==dstar and good[0][3]==3)
    rows=sorted((labels[z],c,U%2**32,fail(U)) for (z,_,U),c in high.items())
    print("real",s0,s1,"hits",len(low),len(high),"winner tag",good[0][2]%2**32)
    print(rows)
    # Keeping the least a within each residue class destroys the only winner.
    table=args[0]
    phase=defaultdict(list)
    for z,(a,b,_) in table.items():
        if a*a+b*b+2*args[1]<=2*args[3]:
            phase[(a*a+b*b)%384].append((a,z))
    representatives={min(v)[1]:table[min(v)[1]] for v in phase.values()}
    require(not any(fail(U) is None for _,_,U in cover(representatives,*args[1:],3)[0]))
    require(labels[min(phase[324])[1]]==10)
    print("equal-head representative mask 10 loses mask 0")

    # The two rows share a head class. The cheaper row's exact height misses.
    toy=allocations(105,5,(3,5),[((0,0),0),((1,-1),1)])
    toyargs=(toy,385,1270,1310,1,[(385,[(0,[(5,1),(7,1),(11,1)])])],4,{2})
    h,p,stats=cover(*toyargs,1)
    require(not cover(*toyargs,0)[0] and cover(*toyargs,1,p)[0]==h)
    require({(d,U,c) for (_,d,U),c in h.items()}=={(11,1290,1),(35,1290,1)})
    require(union([(5,8,4),(7,9,1),(11,12,0)])==[(5,6,4),(7,9,1),(11,12,0)])
    print("toy",stats,"minimum 1; interval gap preserved")
    # 32 and 96 have the same mod-16 residue but their actual quotients differ.
    require([(5+d*d+(96//d)**2)//2%8 for d in (32,96)]==[7,3])
    tangent=cover({(): (1,1,0)},9,10,10,1,[(9,[(0,[(3,2)])])],2,{0},0)[0]
    require(tangent=={((),3,10):0})
    for f in (lambda: cover(*args,3,p1[:-1]),lambda: cover(*args,3,[(*p1[0][:1],None)]+p1[1:]),
              lambda: allocations(105,5,(3,5),[((2,-1),0)]),
              lambda: cover({(): (1,2,0)},96,0,5000,1,[(96,[(0,[(2,5),(3,1)])])],8,{7},0)):
        try:
            f()
        except ValueError:
            pass
        else:
            raise ValueError("accepted damaged proof or allocation")
    print("tangent kept; nonunit quotient collision, invalid ownership and proof mutations checked")


if __name__=="__main__":
    replay()
