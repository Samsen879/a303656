import sys
from fractions import Fraction as F
from hashlib import sha256
from math import ceil, floor, isqrt
from pathlib import Path

Z = 2**26
EPS = F(27,10000)
C0 = F(99,100)*F(693147,10**6)*2**30
PANEL = (3,5,7,11,13,17,19,23,29,31,37,41,43,47)
PIN = "b1061baa1466e2697d5c03df05b25e8c26568bcaa9508de67e8989033325aef2"

def weight(n, j):
    return (n%2,4*int(n%8==4),4*int(n%8==0))[j]

def ranked_axis(ln, panel, base, a):
    from math import prod
    grid = 10**12
    speeds = ((2,2,4),(4,8,16),(8,16,32))
    J = floor(4*a*32*F(base,2)/Z)
    D = J*Z
    assert D < 2**38 and a>38
    def classify(n):
        return (int(n%base==0),min(2,sum(n%p==0 for p in panel)))
    cls = [classify(k) for k in range(J+1)]
    logs = [(F(0),F(0))]
    for k in range(1,J+1):
        l,u = ln(F(k))
        logs.append((F(floor(l*10**18),10**18),F(ceil(u*10**18),10**18)))
    z = ln(F(Z))[0]
    rest = tuple(p for p in panel if p!=base)
    nrest = len(rest)
    d0 = prod(1-F(1,p) for p in rest)
    d1 = d0*sum(F(1,p-1) for p in rest)
    B0 = 2**nrest
    B1 = nrest*2**(nrest-1)
    dens = ((1-F(1,base))*d0,(1-F(1,base))*d1,(1-F(1,base))*(1-d0-d1),
            F(0),d0/base,(1-d0)/base)
    norms = (2*B0,2*B1,2*(B1-B0+1),0,B0,B0-1)
    powers = []
    for p in panel:
        vals = []
        q = p
        while q<=Z:
            vals.append(q)
            q *= p
        powers.append((vals,q))
    excluded = [[F(0)]*(J+1) for j in range(18)]
    def exclude(n,t):
        d = n if t==2 else 4*n
        g = int(n%base==0)
        while d<=D and d//n<=Z:
            if d>Z:
                j = 0 if d%2 else (1 if d%8==4 else 2)
                excluded[6*j+3*g+t][(d+Z-1)//Z] += F(weight(d,j),d)
            d *= (4 if d==n else 2)
    for i,(v,_) in enumerate(powers):
        for p in v:
            exclude(p,1)
            for w,_ in powers[i+1:]:
                for q in w:
                    exclude(p*q,2)
    def prefix(values):
        acc = F(0)
        out = [F(0)]
        for value in values:
            acc+=value
            out.append(acc)
        return out
    M,T,mass8 = F(0),F(0),F(0)
    for j in range(3):
        tall = prefix(F(weight(k,j),k) for k in range(1,J+1))
        for g,t in ((0,0),(0,1),(0,2),(1,1),(1,2)):
            block=3*g+t
            s = speeds[j][t]*(F(base,2) if g else 1)
            stop = floor(4*a*s/Z)
            restricted = [F(weight(k,j),k) if cls[k]==(g,t) else F(0)
                          for k in range(1,stop+1)]
            W = prefix(restricted)
            V = prefix(x*logs[k][0] for k,x in enumerate(restricted,1))
            E = prefix(F(1,k) if cls[k]==(g,t) else F(0) for k in range(1,stop+1))
            smooth = mass = F(0)
            for K in range(2,stop+1):
                l,u = logs[K]
                Dk = K*Z
                prime = (2*EPS*W[K-1]+(1+EPS)*(u*W[K-1]-V[K-1]))/z
                deep = W[K]*isqrt(Dk)/Z
                deep += sum(tall[Dk//q]/q for _,q in powers)
                if j==2:
                    deep += 2*E[K//2]/Z
                smooth += excluded[6*j+block][K]
                L = dens[block]*l/2-F((1,4,4)[j]*norms[block],Z)-prime-deep-smooth
                new = max(mass,F(floor(grid*L),grid))
                T += (new-mass)*F(K*Z,s)
                mass = new
                if K==8:
                    mass8+=mass
            M+=mass
    return (M,T),mass8

def controls():
    cases = (
        ((7**9,11),30*7**8,(2,3,5,7),4,False),
        ((4,7**9),6*7**8,(2,3,7),8,False),
        ((7**8,11,53),780*7**7,(2,3,5,7,13),4,True),
    )
    for factors,k,primes,s,eligible in cases:
        from math import prod
        d = prod(factors)
        assert d>Z and all(q<=Z for q in factors)
        assert (k*s<=d)==eligible
        for b in (3,5):
            assert pow(b,k,d)==1
            assert all(pow(b,k//p,d)!=1 for p in primes)
    for b,e in ((3,16),(5,11)):
        assert max(b**e,7,53)<=Z<b**e*7*53
        assert pow(b,156,371)==1
        assert all(pow(b,156//p,371)!=1 for p in (2,3,13))

def profile(ln):
    controls()
    results = [ranked_axis(ln,PANEL,b,C0*f) for b,f in
               ((3,F(91,100)),(5,F(621,1000)))]
    rows = tuple(row for row,_ in results)
    assert rows==(
        (F(3688536843463,500000000000),F(718793376172725248,244140625)),
        (F(3522272822259,500000000000),F(2527639970168500224,1220703125)),
    )
    assert tuple(m for _,m in results)==(
        F(290762843399,10**11),F(2907628433989,10**12))
    return rows

def replay(prior, base, root, stage):
    assert sha256(prior).hexdigest()==PIN
    s = prior.decode()
    old = "165482743661983233,165450625939344202"
    assert s.count(old)==1
    s=s.replace(old,"162546921387396783,162514803664757752",1)
    env={"__name__":"audit"}
    exec(compile(s,"<pinned L20 prefix driver>","exec"),env)
    env["order"]=profile
    env["replay"](base,root,"order",stage)

if __name__=="__main__":
    stage=sys.argv[4] if len(sys.argv)>4 else "full"
    replay(Path(sys.argv[1]).read_bytes(),Path(sys.argv[2]).read_bytes(),
           Path(sys.argv[3]).resolve(),stage)
