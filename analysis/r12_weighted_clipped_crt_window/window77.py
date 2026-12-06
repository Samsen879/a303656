from collections import Counter, defaultdict
from math import gcd, isqrt, lcm, prod

from guarded74 import W, S
from separator76_inline import NP as NPLUS, NM as NMINUS

GUARDS = (7,19,11,151,163,31,271,251,2251,131,491,5,29)
D = (5,7,8)
WIDE = set(range(9))-{4}

def divisors(n):
    d = 2
    while d*d <= n:
        if n%d == 0:
            yield d
            while n%d == 0:
                n //= d
        d += 1
    if n > 1:
        yield n

def panel():
    base, *_ = W.base()
    columns = W.columns()
    rows = {p:(p,*ab) for p,ab in base.items()}
    rows.update({p:columns[p] for p in S})
    rows.update({5:(25,10,1),29:(841,406,203)})
    assert len(rows) == 8059 and len(S) == 68
    for p,(m,a,b) in rows.items():
        assert m in (p,p*p) and gcd(9,m)==1 and pow(9,a,m)==1
        assert all(pow(9,a//q,m)!=1 for q in divisors(a))
    return rows

def valuation(n,p):
    assert n > 0
    e = 0
    while n%p == 0:
        n //= p
        e += 1
    return e

def progression(lo,hi,r,m):
    return (hi-r)//m-(lo-1-r)//m

def profile_count(lo,hi,live,M,r,a):
    g,period = gcd(M,a),lcm(M,a)
    k = pow(M//g,-1,a//g)
    return sum(progression(lo,hi,s+M*(((r-s)//g*k)%(a//g)),period)
               for s in live if (r-s)%g==0)

def cap(points,a,k):
    hist = defaultdict(lambda:[0,0])
    for x,w,_ in points:
        hist[x%a][0] += 1
        hist[x%a][1] += w
    return max((mass for count,mass in hist.values() if count<=k),default=0)

def budget(points,rows,radical):
    value = prod(r for _,_,r in points)
    exposure = gcd(value,radical)
    charges = []
    for p,(m,a,_) in rows.items():
        if exposure%p:
            continue
        e = 1 if m==p else 2
        k = valuation(value,p)//e
        charges.append((p,k,cap(points,a,k)))
    weight = sum(w for _,w,_ in points)
    return max(0,weight-sum(c for _,_,c in charges)), exposure, tuple(charges)

def root(n,y,row):
    m,a,_ = row
    target = (n-pow(5,18*y,m))%m
    u = 3%m
    for r in range(a):
        if u==target:
            return r
        u = 9*u%m
    return None

def frozen(lo,hi,n,y,rows,domain,guards):
    assert y>=1 and lo>=0
    live = {x for x in range(lo,hi+1) if x%9 in domain}
    for p in guards:
        _,a,_ = rows[p]
        r = root(n,y,rows[p])
        if r is not None:
            live.difference_update(range(lo+(r-lo)%a,hi+1,a))
    return live

def pack(n,y,lo,hi,rows,domain,weighted=True):
    cells = defaultdict(list)
    for x in sorted(frozen(lo,hi,n,y,rows,domain,GUARDS)):
        r = n-3**(1+2*x)-5**(18*y)
        if r>0:
            w = 2**(hi-x) if weighted else 1
            cells[x%10].append((x,w,r))
    remaining = {p:v for p,v in rows.items() if p not in GUARDS}
    radical = prod(remaining)
    return {s:(tuple(x for x,_,_ in F),*budget(F,remaining,radical))
            for s,F in cells.items()}

def profile_regression(rows):
    guards = (7,19,11,151)
    M = lcm(9,10,*(rows[p][1] for p in guards))
    live = frozen(0,M-1,NPLUS,1,rows,D,guards)
    live = {s for s in live if s%10==7}
    for lo,hi in ((0,23),(65,502)):
        direct = [x for x in range(lo,hi+1) if x%M in live]
        for p in (5,29,131,491):
            _,a,_ = rows[p]
            h = Counter(x%a for x in direct)
            assert all(profile_count(lo,hi,live,M,r,a)==h[r] for r in range(a))

def main():
    rows = panel()
    profile_regression(rows)
    n = NPLUS
    assert 3**47+5**18<n<=3**49+5**18 and n<5**36
    wide = pack(n,1,0,23,rows,WIDE)
    tight = pack(n,1,0,23,rows,D)
    lower = lambda box:sum(t[1] for t in box.values())
    assert lower(wide)==4301520>2**22-1
    assert lower(tight)==99008>2**16-1
    assert wide[6]==tight[6]==((16,),128,53,((53,0,0),))
    assert wide[1]==((1,),2**22,1,())
    assert tight[7]==((7,17),2**16+2**6,1,())
    assert 0 not in frozen(0,1,n,1,rows,WIDE,GUARDS)
    assert not frozen(0,6,n,1,rows,D,GUARDS)
    print("Weighted bounds",lower(wide),lower(tight),"force x <= 1 and x <= 7")

    R = lambda x:n-3**(1+2*x)-5**18
    F = [(x,1,R(x)) for x in (7,17)]
    assert all(valuation(r,5)==1 for _,_,r in F)
    assert gcd(prod(r for _,_,r in F),25)==25
    assert budget(F,{5:rows[5]},5)==(2,5,((5,1,0),))
    assert R(23)>0 and R(23)%25==0 and R(23)%841!=0
    assert 23%1015==1038%1015 and 1038%2!=23%2
    assert R(1038)<0 and R(1038)%25!=0 and R(1038)%841!=0

    assert R(7)==107169503234**2+228573456143**2
    owners = ((0,7),(1,45701923),(2,19),(3,7),(5,151),(6,7))
    assert tuple(x for x,_ in owners)==tuple(x for x in range(7) if x%9!=4)
    for x,p in owners:
        assert p%4==3 and all(p%d for d in range(2,isqrt(p)+1))
        assert valuation(R(x),p)==1

    neg = pack(NMINUS,1,0,14,rows,WIDE,False)
    assert set(neg)=={0,1,4,7,8} and lower(neg)==0
    print("PASS: earliest wide panel x=1, earliest tight panel and true norm x=7")

if __name__ == "__main__":
    main()
