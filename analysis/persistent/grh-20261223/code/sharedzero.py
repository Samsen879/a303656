"""Here: python3 -I -B -S code/sharedzero.py | cmp - code/receipts/sharedzero.txt"""
from collections import defaultdict, Counter
from itertools import product, combinations
from math import gcd,lcm
from pathlib import Path
from functools import cache
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
import selector as s

@cache
def kernel(p,d):
    m=s.params(p)[5]//d
    A=pow(9,m,p)
    B=pow(25,m,p)
    by=defaultdict(list)
    for v in range(d):by[pow(B,v,p)].append(v)
    result=frozenset((u,v) for u in range(d) for v in by[pow(A,u,p)])
    assert len(result)==d
    return result

@cache
def column(p,c,base,r,Q,N):
    D=r*Q
    st=base%r
    inv=pow(r,-1,Q)
    return [pow(c,st+r*((k-st)*inv%Q),p) for k in range(N)]

def event(p,c,target,x,y,r,Q,N):
    a=pow(3,c//2,p)
    b=pow(5,c%2,p)
    # Ordinary exponent coordinates x,y and uniform current coordinates k,l.
    u=column(p,9,x,r,Q,N)
    v=column(p,25,y,r,Q,N)
    ind=defaultdict(int)
    for l,w in enumerate(v):ind[b*w%p]|=1<<l
    out=0
    for k,z in enumerate(u):out|=ind[(target-a*z)%p]<<(k*N)
    return out

def example(q,rows,c,x,y,case,C):
    N=max(row[1] for row in rows)
    e=N*N
    order=sorted(rows,key=lambda z:(z[1],z[0]))
    first=[]
    for p,Q,r in order:
        possible=s.active(p,c)
        if case==0:zero=possible
        elif case==1:zero=possible and p%5 not in (1,2)
        else:zero=possible and p%3==2
        if zero:first.append((p,Q,r))
    # The complete label events and their disjoint assigned parts.
    order=first+sorted(z for z in rows if z not in first)
    allhit=0
    Y=[];X=[];events=[];assigned=[]
    z=len(first)
    for i,(p,Q,r) in enumerate(order):
        D=Q*r
        target=(pow(3,2*(x%r)+c//2,p)+pow(5,2*(y%r)+c%2,p))%p or 1
        if i<z:target=0
        hit=event(p,c,target,x,y,r,Q,N)
        used=hit&~allhit
        allhit|=hit
        events.append(hit);assigned.append(used)
        Y.append(hit.bit_count());X.append(used.bit_count())
        if i<z:
            low=((2*x+c//2)%r,(2*y+c%2)%r) in kernel(p,r)
            assert Q*Y[-1]==low*e
            assert (e-Q*Y[-1])*X[-1]==0
        assert X[-1]<=Y[-1] and Q*Y[-1]<=e
    f=5*allhit.bit_count()
    assert f==5*sum(X)<=5*e
    for i in range(len(order)):
        assert f>=5*(Y[i]+sum(X[i+1:]))
        C['late']+=1
    C['states']+=1
    C['points']+=e
    C['mixed']+=0<z<len(rows)
    beta={}
    for i,j in combinations(range(z),2):
        p,Q,r=order[i]
        t,R,l=order[j]
        assert R%Q==0
        b=len(kernel(p,Q)&kernel(t,Q))
        assert b>0 and Q%b==0
        beta[i,j]=b
        assert (events[i]&events[j]).bit_count()*e==b*Y[i]*Y[j]
        assert (Q-b)*Y[i]*Y[j]>=Q*Y[i]*X[j]
        assert (Q-b)*X[i]*Y[j]>=Q*X[i]*X[j]
        C['pairs']+=1
        C['nested']+=b==Q and Y[i]*Y[j]>0
        C['strict']+=0<b<Q and Y[i]*Y[j]>0
        C['different_depth']+=Q!=R and Y[i]*Y[j]>0
    for i,(p,Q,r) in enumerate(first):
        A=Q*Y[i]
        j0=1
        total=0
        last=e
        depth=0
        while j0<=Q:
            prior=[]
            for j,(t,R,l) in enumerate(first[:i]):
                w=max(R//j0,1)
                if kernel(p,w)==kernel(t,w):prior.append(j)
            Z=A if not any(Y[j] for j in prior) else 0
            assert 0<=Z<=last and Z<=A<=Z+sum(first[j][1]*Y[j] for j in prior)
            assert Z*(e-Z)==Z*(e-A)==0 and not any(Z*Y[j] for j in prior)
            mass=e//(Q*j0)
            if j0<Q:mass-=mass//q
            total+=mass*Z
            last=Z
            j0*=q
            depth+=1
            C['layers']+=1
        C['part']+=0<X[i]<Y[i]
        assert total==X[i]*e and q**(depth-1)==Q
    for trial in (0,1,2):
        T=[i for i in range(len(order)) if trial==0 or (i+x+y)%3!=trial-1]
        H=[i for i in T if i<z]
        # Three forests. The first one includes every present zero as a vertex.
        edges=[(H[(u-1)//(trial+1)],H[u]) for u in range(1,len(H))]
        L=sum(X[i] for i in T)
        A=e*sum(Y[i] for i in T)
        V=sum(Y[i] for i in T)**2
        for i,j in combinations(H,2):
            Q=order[i][1];R=order[j][1];b=beta[i,j]
            K=Y[i]*Y[j]
            assert K%(Q*R)==0
            V-=2*(b*(Q+R)-b*b)*(K//(Q*R))
        for i,j in edges:
            b=beta[i,j]
            K=Y[i]*Y[j]
            A-=b*K
            V-=b*b*(K//(order[i][1]*order[j][1]))
        assert L*e<=A and L*L<=V
        C['forests']+=1
        C['saved']+=V<sum(Y[i] for i in T)**2

def main():
    groups=defaultdict(list)
    for p in s.fk.inert_primes(7,65536):
        q=s.fk.top_prime(p)
        if q<=31:
            a=s.params(p)
            r=a[-1];Q=a[5]//r
            if Q<=125 and r<=45:
                groups[q].append((p,Q,r))
    assert sum(map(len,groups.values()))==70
    print('true groups',[(q,len(groups[q]),max(Q for p,Q,r in groups[q]))for q in sorted(groups)])
    C=Counter()
    for q,rows in sorted(groups.items()):
        for c in range(4):
            points={(x,y) for x in range(3) for y in range(3)}
            for m in (0,1,2,7,19):
                W=lcm(*(r for _,Q,r in rows))
                points.add(((m-c//2)*pow(2,-1,W)%W,(m-c%2)*pow(2,-1,W)%W))
            for (x,y),case in product(sorted(points),(0,1,2)):
                example(q,rows,c,x,y,case,C)
        column.cache_clear()
    assert min(C[k]for k in ('part','nested','different_depth','strict','saved'))>0
    print('priority and valuation',sorted(C.items()))
    print('PASS')

if __name__=='__main__':main()
