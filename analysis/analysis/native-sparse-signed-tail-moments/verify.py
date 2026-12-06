"""Exact signed first and second moments of sparse truncated p-adic events."""
from bisect import bisect_left, bisect_right
from collections import defaultdict
from random import Random

class Fenwick:
    def __init__(self, addresses):
        self.a = sorted(set(addresses))
        self.f = [0]*(len(self.a)+1)
        self.total = 0

    def add(self, addr, w):
        i = bisect_left(self.a,addr)+1
        assert self.a[i-1] == addr
        self.total += w
        while i < len(self.f):
            self.f[i] += w
            i += i & -i

    def prefix(self, addr):
        i = bisect_right(self.a,addr)
        total = 0
        while i:
            total += self.f[i]
            i -= i & -i
        return total

def moments(p,D,A,B,events):
    assert p>=2 and D>=1
    P=[p**i for i in range(D+1)]
    rows=sorted((max(t,A),d,a,w) for (t,d,a,w) in events if t<=B)
    coords=defaultdict(list)
    for t,d,a,w in rows:
        assert 1<=d<=D and 0<=a<P[d]
        for e in range(1,d+1):
            coords[e,d,a%P[e]].append(a)
    trees={k:Fenwick(v) for k,v in coords.items()}
    first=second=0
    for t,e,a,w in rows:
        N=(B-a)//P[e]-(t-1-a)//P[e]
        cross=0
        for d in range(1,e):
            tree=trees.get((d,d,a%P[d]))
            if tree is not None:
                cross += N*tree.total
        for d in range(e,D+1):
            tree=trees.get((e,d,a))
            if tree is not None:
                m=P[d]
                cross+= (B//m-(t-1)//m)*tree.total
                cross+=tree.prefix(B%m)-tree.prefix((t-1)%m)
        first+=w*N
        second+=2*w*cross+w*w*N
        for d in range(1,e+1):
            trees[d,e,a%P[d]].add(a,w)
    return first,second

def brute(p,A,B,es):
    vs=[sum(w for t,d,a,w in es if k>=t and k%p**d==a) for k in range(A,B+1)]
    return sum(vs),sum(w*w for w in vs)

rand=Random(84)
for _ in range(300):
    p=rand.choice([2,3,5,7]); D=rand.randint(1,6)
    A=rand.randint(-30,20); B=rand.randint(A,100)
    es=[]
    for i in range(rand.randrange(100)):
        e=rand.randint(1,D)
        es.append((rand.randint(A-10,B+10),e,rand.randrange(p**e),rand.randint(-8,8)))
    assert moments(p,D,A,B,es)==brute(p,A,B,es)

for r,expected in [(71,(5678,30,87,5882)),(179,(5659,32,100,5891))]:
    p,q=7,216
    A=-((r-2**14)//q)
    B=(2**17-r)//q
    N=r+q*B
    labels=[9**i+25**j for i in range(7) for j in range(5) if 9**i+25**j<N]
    assert len(labels)==24 and 9**7>N and 25**5>N and 7**6<N<7**7
    def event(ds):
        return [(max(A,(s-r)//q+1),d,(s-r)*pow(q,-1,p**d)%p**d,(-1)**(d+1))
                for s in labels for d in ds]
    S,E=event(range(1,3)),event(range(3,7))
    vals=[]
    for es in (S,E,S+E):
        a,b=moments(p,6,A,B,es)
        assert (a,b)==brute(p,A,B,es)
        vals.append(b)
    actual=vals[0],vals[1],(vals[2]-vals[0]-vals[1])//2,vals[2]
    assert actual==expected
    print(r,B-A+1,*actual)
print("300 additional deterministic signed-event comparisons")
