"""Here: python3 -I -B -S code/gramrows.py | cmp - code/receipts/gramrows.txt"""
from fractions import Fraction as F
from pathlib import Path
from functools import cache, lru_cache
from collections import defaultdict, Counter
from itertools import product
from math import prod, gcd, ceil
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from bridgegram import Label, I, fk, table
from tilted import divisors


def read(name):
    return [s.split() for s in Path('code/receipts/'+name+'.txt').read_text().splitlines()]


def prices():
    ps=[list(map(int,r)) for r in read('siftreal_prices')[-6:-2]]
    ps+= [list(map(int,r)) for r in read('siftreal_partition')[-4:]]
    assert len(ps)==8 and ps[0][0]==241 and ps[-1][1]==2**24
    assert all(a[1]==b[0] for a,b in zip(ps,ps[1:]))
    a=sum(p[2] for p in ps[:4])
    b=int(read('siftreal_prices')[-1][-1])
    assert a==40742058618060256 and b==a+33673178319733561
    assert max(p[2] for p in ps)*10**6<101611277229**2
    print('combined, separate prices x1e18',b,sum(p[2] for p in ps))


def true_label(p):
    # Certify primality or compositeness without relying on a Miller-Rabin bound.
    if not fk.is_prime(p):
        s=next(i for i in range(3,2100000,2) if p%i==0)
        assert 1<s<p and p%s==0
        if all(pow(v,p-1,p)==1 for v in range(2,400)):
            assert p==2683*13411*115327
            print('all Fermat 2-399 passed, composite',p,s)
        return None
    fs=fk.factorize(p-1)
    assert prod(q**a for q,a in fs.items())==p-1
    for q in fs:
        assert 2<=q<=311 and all(q%v for v in range(2,q))
        assert any(pow(v,p-1,p)==1 and gcd(pow(v,(p-1)//q,p)-1,p)==1
                   for v in range(2,1000))
    l=Label(p)
    for a,h in ((9,l.h),(25,l.g)):
        assert (p-1)%(2*h)==0 and pow(a,h,p)==1
        assert all(pow(a,h//q,p)!=1 for q in fs if h%q==0)
    assert p%12==7 and 2**41<p<2**64 and 31<l.q<=311 and l.D>2**20
    l.top=max(fs)
    assert l.kap==1 and l.top>l.q
    l.vhat=(p-1)//2//l.top**fs[l.top]
    l.i=fs[l.q]
    l.circ=l.vhat//l.q**l.i
    l.y=I(l.vhat)/((p-1)//2)
    l.t=I(l.r)*l.gamma/l.D
    assert l.circ%l.r==0
    return l


def inputs():
    primes=fk.primes_upto(311)[1:]
    @lru_cache(maxsize=420000)
    def count(x,t):
        if x==0:return 0
        if not t or x<3:return 1
        p=primes[t-1]
        return count(x,t-1)+count(x//p,t)
    first=[]
    rows=nom=0
    occ=Counter()
    for row in read('gramdrop'):
        if row[0]=='group':
            Q,n,c=map(int,row[1:])
            k=primes.index(Q)
            assert count(2**41//(3*Q),k)-count(2**40//(3*Q),k)==n
            assert c==occ[Q]
            rows+=n
            continue
        Q,u,p=map(int,row)
        assert 2**41<p<2**42 and p==2*u*Q+1
        assert pow(9,u,p)==pow(25,u,p)==1
        assert Q in primes and max(fk.factorize(u))<Q
        occ[Q]+=1
        l=true_label(p)
        if l:
            assert l.top==Q
            first.append(l)
        nom+=1
    assert len(first)==61 and nom==67
    print('drop raw, powers pass, primes, double top',rows,nom,len(first),sum(l.i>1 for l in first))
    count.cache_clear()
    rows=0
    lift=[]
    for row in read('gramlift'):
        if row[0]=='group':
            q,Q,a,n,c=map(int,row[1:])
            assert c==occ[q,Q,a]
            rows+=n
            continue
        q,Q,a,k,p=map(int,row)
        assert p==6*k*Q*q**a+1 and a in (3,4) and (a==4 or Q<=2*q)
        l=true_label(p)
        assert l is not None and (l.q,l.top,l.i,l.Q)==(q,Q,a,q**a)
        assert l.gamma==1
        occ[q,Q,a]+=1
        lift.append(l)
    assert len({l.p for l in first+lift})==len(first)+len(lift)
    print('lift scanned, primes, cube, fourth, exact C',rows,len(lift),
          sum(l.i==3 for l in lift),sum(l.i==4 for l in lift),sum(l.C==l.top for l in lift))
    return first,lift


def envelope(q,points):
    # Index -1 is the origin. Recompute the norm by testing the attaining vector.
    xx={i:F(q**i)/I(q**i) for i in points}
    xx[-1]=F(0)
    yy=dict(points)
    yy[-1]=F(0)
    v=-1
    path=[]
    cost=F(0)
    while True:
        slopes=[((yy[j]-yy[v])/(xx[j]-xx[v]),j) for j in points if j>v]
        if not slopes:break
        m,j=max(slopes)
        if m<=0:break
        assert not path or path[-1][2]>m
        for k in points:
            if v<k<=j:
                assert yy[k]<=yy[v]+m*(xx[k]-xx[v])
        path.append((v,j,m))
        cost+=m*m*(xx[j]-xx[v])
        v=j
    assert all(yy[j]<=yy[v] for j in points if j>v)
    vec=defaultdict(F)
    for i,j,m in path:
        vec[j]+=m
        if i!=-1:vec[i]-=m
    assert all(v>=0 for v in vec.values())
    assert sum((v*yy[i] for i,v in vec.items()),F(0))==cost
    assert sum((v*w*xx[min(i,k)] for i,v in vec.items() for k,w in vec.items()),F(0))==cost
    return cost


@cache
def jfn(n):
    return prod(((F(p)/I(p)-1 if a==1 else F((p-1)*p**(a-1))/I(p))
                for p,a in fk.factorize(n).items()),start=F(1))


def eligible(l):
    q=l.q
    t=l.C*l.gamma
    return (l.i>=3 and q>31 and t<=2*q) or any(
        t**3*(h-2)*(h-1)<=2*(q-1)*q**(h-1) for h in range(4,l.i+1))


def pay(seq,name):
    # Fixed q, i and Q. Every label used here has kappa=1.
    same=defaultdict(list)
    req=defaultdict(lambda:defaultdict(dict))
    by_d=defaultdict(list)
    for l in seq:
        q=l.q
        same[q].append(l)
        z=req[q][l.top]
        z[l.i]=max(z.get(l.i,F(0)),l.t/l.y)
        for d in divisors(l.circ):
            by_d[q,d].append(l)
    cost={q:sum(envelope(q,z) for z in w.values()) for q,w in req.items()}
    paid=cap=actual=F(0)
    ratios=[]
    for (q,d),v in by_d.items():
        T=sum((l.t for l in v if l.r%d==0),F(0))
        U=sum(q**min(l.i,r.i)*l.y*r.y/I(q)
              for l in v for r in v if l.top==r.top)
        assert U>0 and T*T<=cost[q]*U
        if T:
            ratios.append((T*T/U,q,d))
        cap+=jfn(d)*U
        paid+=jfn(d)*T*T
    check=budget=F(0)
    count=diff=0
    for q,v in same.items():
        for l,r in product(v,v):
            d=gcd(l.r,r.r)
            price=l.t*r.t*d/I(d)
            if l.top==r.top:
                w=gcd(l.vhat,r.vhat)
                budget+=l.y*r.y*w/I(w)
            K=table(l,r)[0]
            assert 0<=K<=price
            actual+=K
            check+=price
            count+=1
            diff+=int(l.top!=r.top)
    assert (check,budget)==(paid,cap)
    ratio=max(ratios)[0]
    assert actual<=paid<=ratio*cap
    print(name,'groups, d rows, T>0, ordered pairs, cross',len(same),len(by_d),len(ratios),count,diff)
    print('max E, max row ceil x1e12',ceil(max(cost.values())*10**12),ceil(ratio*10**12))
    print('actual K, raw T, cap ceil x1e30',*(ceil(x*10**30) for x in (actual,paid,cap)))
    if name=='lift':
        assert cost[149]>1 and ratio<F('.772') and diff>0
    if name=='uniform':
        assert max(cost.values())<=1 and diff>0


if __name__=='__main__':
    prices()
    first,lift=inputs()
    assert len(lift)==46 and sum(l.i==3 for l in lift)==29
    assert Counter(l.C//l.top for l in lift)=={1:38,3:5,5:2,9:1}
    assert all(eligible(l)==(l.C==l.top) for l in lift)
    pay(first,'drop')
    pay(lift,'lift')
    pay([l for l in lift if eligible(l)],'uniform')
    hull=0
    for q in (3,37,137):
        for values in product(range(4),repeat=5):
            envelope(q,dict(enumerate(F(i) for i in values)))
            hull+=1
    print('slope tests',hull)
    print('PASS')
