from collections import Counter,defaultdict
from fractions import Fraction as F
from hashlib import sha1,sha256
from itertools import combinations,permutations,product
from json import loads
from math import gcd,isqrt,lcm,prod
from pathlib import Path

HERE=Path(__file__).resolve().parent


def pins():
    data=loads((HERE/"source-map.json").read_text())
    for row in data["sources"]:
        b=(HERE/row["local_path"]).read_bytes()
        assert sha1(f"blob {len(b)}\0".encode()+b).hexdigest()==row["git_blob"]
    ref=(HERE/"sources/213/verify_nine.py").read_bytes()
    assert ref==(HERE/"sources/1192/verify_nine.py").read_bytes()
    assert sha256(ref).hexdigest()=="17cc0683829590fd8f9afe92e7ec4e6ba2f9ed12a6315cdd18be67e2da082e06"
    p=HERE/"manifest.json"
    if p.exists():
        for row in loads(p.read_text())["files"]:
            b=(HERE/row["path"]).read_bytes()
            assert len(b)==row["bytes"] and sha256(b).hexdigest()==row["sha256"]
    print("frozen Git blobs",len(data["sources"]))


def ord9(p):
    a,r=9%p,1
    while a!=1:
        a=a*9%p
        r+=1
    return r


def haar():
    P=(7,19,31,11,71)
    Q=(43,127,211,631,883)
    N=prod(P)
    seed=566731091
    r=seed%216
    phases=[(c,d) for c,d in product(range(2),range(18))
            if (r-3**c-5**d)%8 in (0,1,2,4,5)
            and ((r-5**d)%3 or (r-5**d)%27 in (9,18))]
    def points(c,d):
        aa=[pow(3,c+2*u,N) for u in range(315)]
        bb=[pow(5,d+18*v,N) for v in range(5)]
        return [(u,v) for u in range(315) for v in range(5) if gcd(aa[u]+bb[v]-seed,N)==1]
    lives={z:points(*z) for z in phases}
    win=min(lives,key=lambda z:(-len(lives[z]),z))
    c,d=win
    live=lives[win]
    assert (c,d,len(live))==(0,5,1341)
    table=[tuple((pow(3,c+2*u,p)+pow(5,d+18*(v+5*j),p))%p for p in Q)
           for u,v in live for j in range(7)]
    n=len(table)
    s=F(len(live),1575)
    assert n==9387
    coll={}
    for k in range(6):
        for cols in combinations(range(5),k):
            hist=Counter(tuple(row[i] for i in cols) for row in table)
            q=F(sum(x*x for x in hist.values()),n*n)
            order=lcm(*(ord9(Q[i]) for i in cols))
            assert q<=1/(s*order)
            coll[cols]=q
    assert coll[0,1]==F(23641,9790641) and coll[0,]*coll[1,]==F(22112180105,95856651190881)
    p,q=Q[:2]
    h=Counter((row[0],row[1]) for row in table)
    a,b=Counter(x for x,_ in h.elements()),Counter(y for _,y in h.elements())
    scale=F(p*q,n*(p-1)*(q-1))
    M=[[scale*(n-a[x]-b[y]+h[x,y]) for y in range(q)] for x in range(p)]
    R=[sum(values)/q for values in M]
    assert R==[F(p*(n-a[x]),n*(p-1)) for x in range(p)] and sum(R)==p
    first=sum((x-1)**2 for x in R)/p
    second=sum((z-R[i])**2 for i,row in enumerate(M) for z in row)/(p*q)
    assert (first*10**12//1,second*10**12//1)==(62731364,8881296)
    # A nontrivial coarsening of the retained first target.
    G=[[x for x in range(p) if x%3==i] for i in range(3)]
    avg={x:sum(R[i] for i in g)/len(g) for g in G for x in g}
    coarsened=sum((z-avg[i])**2 for i,row in enumerate(M) for z in row)/(p*q)
    assert coarsened==second+sum((z-avg[i])**2 for i,z in enumerate(R))/p
    gamma=[F(x,(x-1)**2) for x in Q]
    orders=list(map(ord9,Q))
    strict=0
    for i,rp in enumerate(orders):
        old=range(i)
        expect=F(0)
        integral=F(0)
        for bits in product((0,1),repeat=i):
            j=[l for l in old if bits[l]]
            weight=prod(gamma[l] for l in j)
            expect+=weight/lcm(rp,*(orders[l] for l in j))
            integral+=weight/max([rp]+[orders[l] for l in j])
        assert expect<=integral
        strict+=expect<integral
    assert strict>0
    print("Haar: 32 collisions, direct 43x127 target energy, coarsening and strict lcm integral control")


def tail_constant():
    r=F(3,4)
    S=(r*(1+4*r+r*r)/(1-r)**4+6*r*(1+r)/(1-r)**3
       +12*r/(1-r)**2+8/(1-r))
    assert r*r>F(1,2) and S==1556
    assert F(11,4)**9<100**2
    assert sum(F(1,prod(range(1,j+1))) for j in range(5))+F(1,100)<F(11,4)
    assert 3*100*F(9,2)**3*S==42537150
    for q in (7,11,43):
        assert F(q,(q-1)**2)<=F(3,2*q)
    for a in (F(9),F(91,10),F(19,2),F(17)):
        ceil=lambda v:-(-v.numerator//v.denominator)
        assert ceil(2*a)-ceil(a)<=ceil(a)
    print("uniform absolute constant 42537150; nonintegral dyadic start checked")


def pell_mul(a,b,m=None):
    x,y=(a[0]*b[0]+2*a[1]*b[1],a[0]*b[1]+a[1]*b[0])
    return (x,y) if m is None else (x%m,y%m)


def lam(n):
    u=(3,2 if n>=0 else -2)
    s=(1,0)
    n=abs(n)
    while n:
        if n&1:
            s=pell_mul(s,u)
        u=pell_mul(u,u)
        n//=2
    return s


def add(*vecs):
    return tuple(sum(z[i] for z in vecs) for i in (0,1))


def partitions(ids):
    if not ids:
        yield ()
    else:
        i,*tail=ids
        for part in partitions(tail):
            yield ((i,),)+part
            for j,b in enumerate(part):
                yield part[:j]+((i,)+b,)+part[j+1:]


def effective_model():
    # (Y-X^2)(Y-lambda/X) on lambda=(3+2 sqrt(2)).
    A=((0,2),(2,1),(-1,1),(1,0))
    D=((1,0),(-1,0),(-3,-2),(3,2))
    # B=6,s=4.  lambda^3<576<lambda^4, since 5<lambda<6.
    assert 6**3<576<5**4
    def blocks(ids):
        if len(ids)<2:
            return
        for order in permutations(ids):
            for steps in product(range(4),repeat=len(order)-1):
                offsets=[0]
                for k in steps[::-1]:
                    offsets.append(offsets[-1]+k)
                offsets=offsets[::-1]
                assert offsets[-1]==0
                if add(*(pell_mul(D[i],lam(n)) for i,n in zip(order,offsets)))!=(0,0):
                    continue
                q=order[-1]
                yield tuple((A[i][0]-A[q][0],A[i][1]-A[q][1],n)
                            for i,n in zip(order[:-1],offsets[:-1]))
    lines=set()
    points=set()
    for parts in partitions(list(range(4))):
        for t in product(*(tuple(blocks(z)) for z in parts)):
            system=[r for block in t for r in block]
            a,b,c=system[0]
            other=next(((x,y,z) for x,y,z in system if a*y-b*x),None)
            if other:
                x,y,z=other
                d=a*y-b*x
                n,m=F(c*y-b*z,d),F(a*z-c*x,d)
                if n.denominator==m.denominator==1 and all(x*n+y*m==z for x,y,z in system):
                    points.add((int(n),int(m)))
            elif all(a*z==x*c and b*z==y*c for x,y,z in system):
                k=gcd(a,b)
                if c%k==0:
                    sig=1 if a>0 or (a==0 and b>0) else -1
                    lines.add(tuple(sig*x//k for x in (a,b,c)))
    assert lines=={(2,-1,0),(1,1,1)}
    assert all(2*n==m or n+m==1 for n,m in points)
    for n,m in product(range(-6,7),repeat=2):
        val=add(*(pell_mul(d,lam(x*n+y*m)) for (x,y),d in zip(A,D)))
        assert (val==(0,0))==(m==2*n or n+m==1)
    print("effective finite decomposition recovered 2 n_x - n_y = 0 and n_x+n_y = 1")


def obstruction():
    g=lambda x:x*x+356*x+19284
    assert 356**2-4*19284==1600*31
    assert (g(-2),g(2))==(144*129,10000*2)
    assert all(isqrt(a*d)**2!=a*d for a in (129,2,258) for d in (1,10))
    for delta in range(-4,5):
        z=lam(delta)
        # Sign of (2z-1)/(2-z) via integer/rational comparison from lambda>2.
        if delta==0:
            assert z==(1,0)
            numerator_positive=denominator_positive=True
        else:
            low,high= (F(5)**delta,F(6)**delta) if delta>0 else (F(6)**delta,F(5)**delta)
            assert high<F(1,2) or low>2
            numerator_positive=(low>2)
            denominator_positive=(high<F(1,2))
        assert (numerator_positive==denominator_positive)==(delta==0)
    print("938 three nonsquare classes and 1192 sparse-line sign")


if __name__=="__main__":
    pins()
    haar()
    tail_constant()
    effective_model()
    obstruction()
