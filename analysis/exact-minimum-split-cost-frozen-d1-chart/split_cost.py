"""Exact minimum split cost in a fixed chart, Python 3.10+."""
from bisect import bisect_left, bisect_right
from functools import cache
from hashlib import sha256
from itertools import product
from math import gcd, isqrt, prod


def require(ok):
    if not ok:
        raise ValueError("invalid chart, proof, or result")


def divide(n, d):
    require(d > 0 and n % d == 0)
    return n//d


def cap(K, S, h):
    T = 2*h-K
    if T < 2*S:
        return []
    s = isqrt(T*T-4*S*S)
    a = 1+isqrt((T-s+1)//2-1)
    b = min(S, isqrt((T+s)//2))
    return [(a,b)] if a <= b else []


def slabs(K,S,lo,hi):
    outer, inner = cap(K,S,hi), cap(K,S,lo-1)
    if not outer or not inner:
        return outer
    a,b = outer[0]
    l,r = inner[0]
    return [(x,y) for x,y in ((a,l-1),(r+1,b)) if x <= y]


def local(stock, modes):
    """Modes are (nonnegative cost, [(token, capacity), ...])."""
    vals = {}
    for cost, atoms in modes:
        require(type(cost) is int and cost >= 0 and
                all(type(q) is int and q > 1 and type(e) is int and e >= 1 for q,e in atoms)
                and prod(q**e for q,e in atoms) == stock)
        for es in product(*(range(e+1) for _,e in atoms)):
            v = prod(q**t for (q,_),t in zip(atoms,es))
            vals[v] = min(vals.get(v,cost),cost)
    require(vals)
    return vals


def half(menus, limit):
    D = {1:0}
    for menu in menus:
        new = {}
        for x,a in D.items():
            for y,b in menu.items():
                if a+b <= limit:
                    new[x*y] = min(new.get(x*y,a+b),a+b)
        D = new
    return D


def search(K,S,lo,hi,core,groups,classes,limit,proof=None):
    """Return least cost per hit and a replayable deterministic rank certificate."""
    require(all(type(x) is int for x in (K,S,lo,hi,core,limit)) and
            K>=0 and S>0 and core>0 and 0<=lo<=hi and limit>=0)
    require(S % (core*prod(q for q,_ in groups)) == 0)
    require(all(type(r) is int and type(m) is int and 0<=r<m and
                all((r-s)%gcd(m,n) for s,n in classes[:i])
                for i,(r,m) in enumerate(classes)))
    menus = [local(*g) for g in groups]
    n = len(menus)//2
    left, right = half(menus[:n],limit), half(menus[n:],limit)
    by_cost = {}
    for v,b in sorted(right.items()):
        by_cost.setdefault(b,[]).append(v)
    layers = sorted(by_cost)

    @cache
    def buckets(m,c):
        out = {}
        for v in by_cost[c]:
            out.setdefault(v%m,[]).append(v)
        return out

    hits, transcript = {}, []
    for u,a in sorted(left.items()):
        x = u*core
        for l,h in slabs(K,S,lo,hi):
            A,B = (l+x-1)//x,h//x
            for r,m in classes:
                g = gcd(x,m)
                if r%g:
                    continue
                mod = m//g
                rr = r//g*pow(x//g,-1,mod)%mod
                for b in layers:
                    if a+b>limit:
                        break
                    v = buckets(mod,b).get(rr,[])
                    if proof is None:
                        i,j = bisect_left(v,A),bisect_right(v,B)
                    else:
                        require(len(transcript)<len(proof))
                        i,j = proof[len(transcript)]
                        require(type(i) is int and type(j) is int and 0<=i<=j<=len(v)
                                and (i==0 or v[i-1]<A) and (i==len(v) or v[i]>=A)
                                and (j==0 or v[j-1]<=B) and (j==len(v) or v[j]>B))
                    transcript.append((i,j))
                    for t in v[i:j]:
                        d = x*t
                        z = K+d*d+divide(S,d)**2
                        if z%2==0:
                            U = z//2
                            require(lo<=U<=hi and d%m==r)
                            hits[d,U] = min(hits.get((d,U),a+b),a+b)
    require(proof is None or len(proof)==len(transcript))
    return hits,transcript


def certify(c,k,admit,below,at):
    """Verify a minimum k using the two rank certificates."""
    require(type(k) is int and k>=0 and type(below) is list and type(at) is list)
    if k:
        lower,_ = search(*c,k-1,below)
        require(not any(admit(d,U) for d,U in lower))
    else:
        require(below==[])
    upper,_ = search(*c,k,at)
    winners = [(d,U) for d,U in upper if admit(d,U)]
    require(winners)
    return winners


@cache
def phi(n):
    small = [j for j in range(1,isqrt(n)+1) if n%j==0]
    divs = small+[n//j for j in small if j*j!=n]
    return divide(3**n-1,prod(phi(j) for j in divs if j<n))


def group(q,*factors):
    return q,[(0,[(q,1)]),(1,[(f,1) for f in factors])]


def pinned():
    J=(3,12,18,19,24,27,38,51,72,76,108,136,152,153,171,342,408,513,612,646,
       684,969,1368,1836,2052,2907,3672,7752,8721,23256)
    G=((918,1),(1026,-1),(5814,-1),(17442,1))
    a=2*3**21088*956353*18445783*prod(phi(j) for j in J)
    a*=prod(gcd(phi(j),3**(j//6)+1+t*3**((j//6+1)//2)) for j,t in G)
    B,C=3**92378,3**22610
    b=divide((B-C)//2,a)
    K,S=a*a+b*b,(B+C)//2
    d=divide(23676985187207678801*prod(phi(j) for j in
        (272,304,816,2448,2736,8208,139536)),1155979998277555969873265235621575441)
    groups=[]
    core=d
    for j,s,fs in [(272,17,(23229617,5641553)),(2448,1326817,(4269313,)),
                   (139536,1,(5302369,))]:
        q=divide(phi(j),s)
        core=divide(core,gcd(d,q))
        groups.append(group(q,*fs,divide(q,prod(fs))))
    require(all(gcd(q,p)==1 for i,(q,_) in enumerate(groups) for p,_ in groups[:i]))
    require(gcd(core*prod(q for q,_ in groups),384)==1)
    classes=[(r,384) for r in range(384) if gcd(r,384)==1 and
             (K+r*r+(S*pow(r,-1,384))**2)%384==310]
    return (K,S,B+1,isqrt(2*B*B+25),core,groups,classes),d


def fail(U):
    E=(20748,45220,13260,184756,15708,20020,12540)
    F=(73,1181,29,5501,53,956353,5301533)
    I=(7,11,19,23,31,101399)
    require(all(all(p%k for k in range(2,isqrt(p)+1)) for p in F+I))
    for j,p in enumerate(F,1):
        for i,e in enumerate(E,1):
            v=(i&j).bit_count()%2
            m=p**(v+1)
            r=(U*U-pow(3,e,m))%m
            if r==0 or r%p**v:
                return (j,i,p,v,r)
    for p in I:
        if any((U*U-pow(3,e,p))%p==0 for e in E):
            return ("inert",p)
    return None


def replay():
    c,dstar=pinned()
    low,lp=search(*c,2)
    high,hp=search(*c,3)
    winners=certify(c,3,lambda d,U: fail(U) is None,lp,hp)
    ledger=sorted((cost,U%2**32,fail(U)) for (_,U),cost in high.items())
    require(ledger==[(2,758506715,(1,1,73,1,90)),
                     (2,2069252827,(1,1,73,1,66)),(3,2228068315,None)])
    require([d for d,U in winners]==[dstar] and len(low)==2)
    require(sha256(format(winners[0][1],"x").encode()).hexdigest()==
            "6e8d3c81ed3106733862a1b2afb3c02e37de4f5694d93ee1cf2a27bf36b78ee3")
    print(ledger, "minimum 3")

    c=(13,210,181,isqrt(2*180**2+25),1,
       [group(6,2,3),group(35,5,7)],[(2,4),(3,4)])
    x,p=search(*c,2)
    _,b=search(*c,1)
    require(set(certify(c,2,lambda d,U: True,b,p))==x.keys() and x=={(14,217):2,(15,217):2})
    require(search(*c[:-1],[(2,4)],2)[0]=={(14,217):2})
    require(local(12,[(2,[(2,2),(3,1)]),(1,[(4,1),(3,1)])])[4]==1)
    clipped=p[:]
    k=next(k for k,(i,j) in enumerate(clipped) if i<j)
    i,j=clipped[k]
    clipped[k]=(i+1,j)
    for bad in (p[:-1],p+[(0,0)],clipped):
        try:
            search(*c,2,bad)
        except ValueError:
            pass
        else:
            raise ValueError("accepted missing or extra rank")
    print(x, "minimum 2; alternate-mode and rank mutations pass")


if __name__=="__main__":
    replay()
