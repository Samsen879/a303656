"""Here: python3 -I -B -S code/chargeplan.py 288 320
Integer choice of monotone thresholds, then exact verification using all endpoints.
"""
from fractions import Fraction as F
from functools import lru_cache
from hashlib import sha256
from math import ceil,isqrt
from pathlib import Path
import sys,io,contextlib
sys.path.insert(0,str(Path(__file__).resolve().parent))
import tranches
from chargedcheck import far7
from charged import out
from bandprice import small
from polarprice import reprice
from frontbands import dual,A
from blend import b,sq,root
Z=10**28
assert out==Z

def files(J,both=False,label='both'):
    def lines(name):
        return (root/(name+str(J)+'.txt')).read_text().splitlines()
    C=lines(label if both else 'charged')
    assert C[0]=='charged constants PASS'
    j,m,y,g,e=map(int,C[1].split()[1::1][:3]+C[1].split()[5::2])
    assert (j,g,e)==(J,120,Z) and (both or m==40)
    B=list(map(int,C[2].split()[1:]))
    assert B[0]==18 and B[-2:]==[64,0] and all(l<r for l,r in zip(B,B[1:-1]))
    a=[list(map(int,s.split()[1:])) for s in C if s.startswith('row')]
    assert [r[0] for r in a]==list(range(y*4,56))
    R=[r[1:] for r in a]
    assert all(len(r)==len(B) for r in R)
    tail=C[-1].split()
    assert tail[:2]==['tail','total'] and tail[-1]==sha256(repr(R).encode()).hexdigest()
    if both:return list(range(y*4,57)),B,R,m,int(tail[2])
    V=lines('twosides')
    assert list(map(int,V[0].split()[1:4]))==[J,m,y]
    Y=list(range(y*4,57))
    assert list(map(F,V[0].split()[7:]))==[F(h,4) for h in Y]
    T=[list(map(int,l.split())) for l in V[1:63]]
    assert [r[0] for r in T]==list(range(19,81))
    assert all(len(r)==len(Y)+1 for r in T)
    return Y,B,R,[r[1:] for r in T],int(tail[2])

def outer(J,Y,m=40):
    g=tranches.split()
    assert len(g)==23
    # First 13 rows through 2^18, last two rows beyond 2^80.
    def costs(group):
        D=[F(sum(t),3*tranches.S) for t in zip(*group)]
        z={y:ceil(Z*small(D,J,y,m,0,768)) for y in range(Y[0]//4,15)}
        return [z[(k+3)//4] for k in Y]
    return costs(g[:13]),costs(g[21:])
def rootup(n):
    v=isqrt(n*Z)
    return v+int(v*v<n*Z)
def first(Y,B,R):
    # Positive differences over top bins after taking the suffix minimum in each row.
    A=[[0]*len(Y) for _ in B]
    for t in reversed(range(len(R))):
        p=[min(R[t][i:]) for i in range(len(B))]
        for i in range(len(B)):
            A[i][t]=A[i][t+1]+p[i]-(p[i-1] if i else 0)
    return A

def choose(J,*,inputs=None,outer_prices=None,last_price=None):
    Y,B,R,T,late=files(J) if inputs is None else inputs
    lo,hi=outer(J,Y) if outer_prices is None else outer_prices
    A0=first(Y,B,R)
    U=[[0]*len(Y)]
    for l,h in zip(B,B[1:]):
        U.append([sum(v) for v in zip(*T[l-18:(h or 80)-18])])
    U[-1]=[x+y for x,y in zip(U[-1],hi)]
    A0[0]=[x+rootup(v) for x,v in zip(A0[0],lo)]
    best=None
    # This search only chooses the row indices. The actual sum is recomputed below.
    for n in range(1,301):
        dp=[(0,())]*len(Y)
        for p,q in zip(A0,U):
            cost=None;g0=[]
            for j,(x,v) in enumerate(zip(p,q)):
                if cost is None or dp[j]<cost:cost=dp[j]
                g0.append((cost[0]+2*n*x+2000*v,cost[1]+(j,)))
            dp=g0
        _,sel=min(dp)
        w=sum(a[k] for a,k in zip(A0,sel))
        h=sum(a[k] for a,k in zip(U,sel))
        goal=w+rootup(47**2*Z//10**6+h+14*rootup(h)//1000)
        if best is None or (goal,sel)<best:best=(goal,sel)
    _,sel=best
    assert len(sel)==len(B) and list(sel)==sorted(sel)
    ans=[Y[i] for i in sel]
    print('parameters',J,'height x4, inclusive band end (0=all)')
    print('ends',*B)
    print('plan',*ans)
    # Direct re-sum, from actual strips and outer rows.
    square=hi[sel[-1]]
    for v,t in enumerate(T,19):
        i=next(i for i,b in enumerate(B) if (b or 80)>=v)
        square+=t[sel[i]]
    assert square==sum(a[k] for a,k in zip(U,sel))
    pay=0
    for k,r in enumerate(R):
        z=[i for i,f in enumerate(sel) if f<=k]
        if z:pay+=min(r[max(z):])
    assert pay+rootup(lo[sel[0]])==sum(a[k] for a,k in zip(A0,sel))
    right=sum(far7(J)) if last_price is None else last_price
    # The very small top contribution for medium and large C is <1e-24.
    smallsum=sq(F(lo[sel[0]],Z))
    large=sq(F(square,Z))
    fixed=smallsum+F(pay+late,Z)+right+F(1,10**24)
    print('x1e12 low, strips, late, 7, fixed, high, triangle',*(ceil(10**12*x) for x in
          (smallsum,F(pay,Z),F(late,Z),right,fixed,large,fixed+large)))
    return fixed,large

@lru_cache(None)
def pre(n,end):
    stop=[10] if n==256 else [4] if n==512 else [4,end]
    with contextlib.redirect_stdout(io.StringIO()):sm,d=reprice(n,stop,'sign')
    out=[]
    for c,a in enumerate(d):
        y=[sm[c],F(0)]+[v*v for v in a[2:]]
        p=sum(dual(y,0))
        q=sum(dual(y,2))
        total=p+b*b+2*b*sq(q)
        high=sq(sum(dual(y,1)))+b
        out.append((total,high))
    return out
def cap(J,n,end,f,h,both=False):
    free=[];dmax=0
    for c,(T,H) in enumerate(pre(n,end)):
        fixed,high=(f,h) if c or both else (0,0)
        z=F('.000369633')+A+fixed+sq(T+2*H*high+high*high)
        u=ceil((F(1,5)-z)*10**8)-1
        d=z+F(u,10**8)
        assert d<F(1,5)<=d+F(1,10**8)
        dmax=max(d,dmax)
        free.append(u)
    print('cap',J,n,end,'1e8',*free,'1e15',ceil(dmax*10**15))
    return free

if __name__=='__main__':
    for k in map(int,sys.argv[1:]):
        g=choose(k)
        for n in (256,512,1024,1536,2048):
            cap(k,n,8,*g)
