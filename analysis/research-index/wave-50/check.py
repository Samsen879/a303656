from collections import Counter
from fractions import Fraction as F
from hashlib import sha1, sha256
from itertools import combinations, product
from json import loads
from math import gcd, isqrt, prod
from pathlib import Path

HERE=Path(__file__).resolve().parent
P=(7,19,31,11,71)
Q=(43,127,211,631,883)
M=prod(P)
W=F(7,4)


def check_pins():
    rows=loads((HERE/"source-map.json").read_text())["sources"]
    for row in rows:
        raw=(HERE/row["local_path"]).read_bytes()
        assert sha1(f"blob {len(raw)}\0".encode()+raw).hexdigest()==row["git_blob"],row
    p=HERE/"manifest.json"
    if p.exists():
        for row in loads(p.read_text())["files"]:
            raw=(HERE/row["path"]).read_bytes()
            assert len(raw)==row["bytes"] and sha256(raw).hexdigest()==row["sha256"],row
    print("frozen Git blobs",len(rows))


def support():
    inert=[p for p in range(7,35802,4) if all(p%v for v in range(2,isqrt(p)+1))]
    assert len(inert)==1913
    assert prod(F(p,p-1) for p in inert if p not in P)<W
    L5=prod(1+F(p-q,p*p*(q-1)) for p,q in zip(Q,(7,6,5,4,3)))
    assert L5==F(415071128604735251419050,412182348413972756153689)
    K5=F(15007470831624601,14371504259765625)/L5
    assert K5>1
    return K5


def label(phase,u,v,p):
    c,d=phase
    return (pow(3,c+2*u,p)+pow(5,d+18*v,p))%p


def old_seed(address):
    r=address%216
    phases=[(c,d) for c,d in product(range(2),range(18))
            if (r-3**c-5**d)%8 in (0,1,2,4,5)
            and ((r-5**d)%3 or (r-5**d)%27 in (9,18))]
    def live(phase):
        c,d=phase
        xs=[pow(3,c+2*u,M) for u in range(315)]
        ys=[pow(5,d+18*v,M) for v in range(5)]
        return [(u,v) for u,v in product(range(315),range(5)) if gcd(xs[u]+ys[v]-address,M)==1]
    data={phase:live(phase) for phase in phases}
    winner=min(phases,key=lambda a:(-len(data[a]),a))
    return winner,data[winner]


def local_parameters(phase,seed_cells):
    def labels(u,v):
        return tuple(label(phase,u,v,p) for p in Q)
    n=7*len(seed_cells)
    raw=[labels(u,v+5*j) for u,v in seed_cells for j in range(7)]
    H=Counter(row[0] for row in raw)
    buckets=Counter(u%21 for u,_ in seed_cells)
    alternate=Counter()
    for r,weight in buckets.items():
        for j in range(7):
            alternate[label(phase,r,j,43)] += weight
    assert H==alternate and sum(H.values())==n
    delta=prod(F(p-1,p) for p in Q)
    peaks=[max(Counter(label(phase,u,v,p) for u,v in product(range(315),range(35))).values())
           for p in Q]
    ell=(1-sum(min(F(1,7),F(d,n)) for d in peaks))/delta
    assert 0<ell<=1
    # Pair-convolution second moment from direct full five-row tuples.
    bump=F(1)
    for size in range(1,len(Q)+1):
        for cols in combinations(range(len(Q)),size):
            collision=Counter(tuple(row[i] for i in cols) for row in raw)
            bump+=F(sum(t*t for t in collision.values()),n*n*prod(Q[i]-2 for i in cols))
    var=prod(F(p*(p-2),(p-1)**2) for p in Q)*bump-1
    mu=[F(43,42)*(1-F(H[t],n)) for t in range(43)]
    assert sum(mu)==43 and min(mu)>=ell
    return ell,var,mu


def values(ell,V,mu):
    if ell==1:
        assert all(x==1 for x in mu)
        return F(1),F(1),F(0)
    b=1+V/(1-ell)
    def quad(x):
        return (x*x-(2*b+ell)*x+b*b+2*ell*b)/(ell*b*b)
    for x in (ell,1,b,2*b,*mu):
        D=quad(x)-F(1)/x
        assert D==(x-ell)*(x-b)**2/(ell*b*b*x)>=0
        assert D>=(1-ell/b)/(ell*b*b)*max(F(0),x-b)**2
    p=(b-1)/(b-ell)
    assert p*ell+(1-p)*b==1 and p*(ell-1)**2+(1-p)*(b-1)**2==V
    sharp=p/ell+(1-p)/b
    assert sharp==1+V/(ell*b)
    stop=(1-ell/b)/(ell*b*b)*sum(max(F(0),x-b)**2 for x in mu)/43
    assert 1<=sharp-stop<=sharp
    return 1+V/ell,sharp,stop


def endpoint_controls():
    # Identity on the sharp two-point extremizer and degenerate ell=1 branch.
    ell,b=F(3,4),F(9,8)
    V=(1-ell)*(b-1)
    prev,sharp,stop=values(ell,V,[F(1)]*43)
    assert prev>sharp and stop==0
    ell=F(1)
    assert values(ell,F(3),[F(1)]*43)==(1,1,0)


def native_controls(K5):
    C,D,E=(F(n,10**24) for n in (271772074279126736580,759407019371064967,291803558458345998))
    k=C-D
    d0=prod(1-F(1,p) for p in P)
    def envelope(m,J):
        U=W*m
        c=(U-m)/(U*J-1)
        assert 0<c<=m<U
        return E+(1-E)*k*(1/(U+k)+(U-m)/((c+k)*(U+k)))
    def ceil(x,d):
        return -((-d*x.numerator)//x.denominator)
    for address,V in zip((566731091,169283315,530124059),(85488999,83461541,85322305)):
        V=F(V,10**12)  # the independent frozen #357 upper bounds
        phase,cells=old_seed(address)
        ell,var,mu=local_parameters(phase,cells)
        assert 0<var<=V
        before,sharp,stop=values(ell,V,mu)
        if address==566731091:
            assert F(168954,10**11)<stop<F(168956,10**11)
            assert F(116607,10**12)<before-sharp<F(116610,10**12)
        m=F(len(cells),1575)/d0
        J0,J1,J2=[K5*v/m for v in (before,sharp,sharp-stop)]
        caps=[envelope(m,J) for J in (J0,J1,J2)]
        assert caps[2]<=caps[1]<caps[0]
        rounded=[ceil(x,10**20) for x in caps]
        assert all(F(n-1,10**20)<p<=F(n,10**20) for p,n in zip(caps,rounded))
        print(address,phase,len(cells),"true V",f"{float(var):.12g}",
              "sharp gain",f"{float(before-sharp):.12g}","p43 gain",f"{float(stop):.12g}",
              "native control ceilings",*rounded)


def readback():
    p=HERE/"receipts/1174-original.stdout"
    if not p.exists():
        return
    lines=p.read_text().splitlines()
    scores=[x for x in lines if x.startswith("score tables sha256 ")]
    if not scores:
        return
    assert scores==["score tables sha256 d1e810ad3fbad5ae410c552fec8ace4d2f5ed22531c2af0e017d54e16da2c84c"]
    out={int(s[0]):(int(s[1]),int(s[2])," ".join(s[3:])) for x in lines
         if (s:=x.split()) and len(s)>=4 and s[0].isdigit()}
    expected=[(224919250630854,227614963118998),(224885250841748,227577731963238),
              (224885250841757,227577731963248),(224885250845665,227577731966424),
              (224885201419459,227577671136124),(224884168390095,227576622691762),
              (224884118974985,227576561873583),(224883859964835,227576361000963)]
    assert [out[i] for i in range(8)]==[(*row,"[23, 131]") for row in expected]
    print("read back full replay digest and eight rows; worst slices [23, 131]")


if __name__=="__main__":
    check_pins()
    endpoint_controls()
    native_controls(support())
    readback()
