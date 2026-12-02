"""Recover all positive native integer axes from signed material products."""
from math import gcd, isqrt


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def divide(num, den):
    q,r = divmod(num,den)
    require(r == 0, "inexact quotient")
    return q


def ceil(n,d):
    return -((-n)//d)


def first(last, good):
    """First true index in [0,last] of an increasing predicate."""
    lo,hi = 0,last+1
    while lo<hi:
        mid = (lo+hi)//2
        if good(mid):
            hi = mid
        else:
            lo = mid+1
    return lo


def powers_in(lo,hi,K,base=3):
    return first(K,lambda e:base**e>=lo),first(K,lambda e:base**e>hi)-1


class Axes:
    def __init__(self,A,S,v,w):
        require(min(A,S,v,w)>0 and v*w==A*S, "bad positive products")
        self.g = gcd(v,S)
        self.m = divide(v,self.g)
        self.T = divide(S,self.g)
        self.E = divide(A,self.m)  # failure rules out every integer allocation
        require(gcd(self.m,self.T)==1, "bad normalized parts")
        self.D = gcd(self.g,self.E)
        K = first(self.D.bit_length(),lambda i:3**i>=self.D)
        require(3**K==self.D, "common stock must be a pure power of 3")
        self.K = K
        self.L = 169*self.m**2+self.T**2
        self.R = 169*self.g**2+self.E**2
        self.M = self.L*self.R
        require(self.M == (13*(A+S))**2+(169*v-w)**2, "raw product mismatch")
        self.A,self.S,self.v,self.w = A,S,v,w

    def factors(self,i):
        require(0<=i<=self.K,"outside normalized factor stock")
        j = 3**i
        return (self.m*j,divide(self.g,j),divide(self.E,j),self.T*j)

    def factor_band(self,bounds):
        """Caller supplies intervals for a,d,s,t in that order, or None."""
        low,high = 1,self.D
        require(len(bounds)==4, "expected four factor intervals")
        for lim,c,inc in zip(bounds,(self.m,self.g,self.E,self.T),(1,0,0,1)):
            if lim is None:
                continue
            l,r = lim
            require(0<l<=r,"invalid positive factor interval")
            u,v = (ceil(l,c),r//c) if inc else (ceil(c,r),c//l)
            low,high = max(low,u),min(high,v)
        return powers_in(low,high,self.K)

    def height_band(self,B,V):
        require(B==self.A+self.S and V*V<=2*B*B+25<(V+1)**2,
                "wrong native height floor")
        require(self.M>(13*B)**2, "strict lower height needs nonzero determinant")
        W = 26*V
        disc = W*W-4*self.M
        if disc<0:
            return 1,0
        z = isqrt(disc)
        require(z*z<=disc<(z+1)**2, "bad discriminant certificate")
        low,high = ceil(W-z,2*self.L),(W+z)//(2*self.L)
        lo,hi = powers_in(low,high,self.K,9)
        # Independent endpoint checks without square-root rounding.
        def trace_gate(i):
            p,q = self.L*9**i,divide(self.R,9**i)
            return 26*B<p+q<=W
        if lo<=hi:
            require(trace_gate(lo) and trace_gate(hi), "invalid boundary")
            require(lo==0 or not trace_gate(lo-1),"left endpoint lost")
            require(hi==self.K or not trace_gate(hi+1),"right endpoint lost")
            require(W*W>=9*self.M or lo==hi,"impossible native height width")
        return lo,hi

    def signed_class(self,rho):
        require(rho%13==0 and self.T%13!=0, "unsigned or singular read")
        require(pow(3,39,169)==1,"wrong phase period")
        hits = []
        for e in range(39):
            j = pow(3,e,169)
            if (self.E-8*self.T*j*j-rho*j)%169==0:
                hits.append(e)
        require(len(hits)<=1,"ambiguous signed class")
        return hits[0] if hits else None

    def clipped(self,bounds=(None,None,None,None),height=None,rho=None):
        """Return all possible exponents as one clipped arithmetic progression."""
        lo,hi = self.factor_band(bounds)
        if height is not None:
            h,k = self.height_band(*height)
            lo,hi = max(h,lo),min(k,hi)
        if rho is None:
            return range(lo,hi+1)
        e = self.signed_class(rho)
        return range(0) if e is None else range(lo+(e-lo)%39,hi+1,39)

"""Proof-carrying inversion of an unsigned material value, using integers only."""
from math import isqrt


def require(test, message):
    if not test:
        raise ValueError(message)


def produce(c, H, N):
    """N is the input material value after subtracting the known baseline."""
    require(c > 0 and H > 0, "nonpositive input")
    if N < 0:
        return ("negative",)
    r = isqrt(N)
    if r*r != N:
        return ("gap", r)
    D = N+4*c*H
    T = isqrt(D)
    return ("roots" if T*T == D else "discriminant", r, T)


def verify(c, H, N, cert):
    """Return all (v,w,signed difference) with positive v*w=H."""
    require(c > 0 and H > 0, "nonpositive input")
    tag, *qs = cert
    require(all(type(q) is int and q >= 0 for q in qs), "bad square-root type")
    if tag == "negative":
        require(not qs and N < 0, "false negative")
        return ()
    if tag == "gap":
        require(len(qs) == 1 and qs[0]**2 < N < (qs[0]+1)**2, "bad first floor")
        return ()
    require(tag in ("discriminant","roots") and len(qs) == 2, "bad certificate")
    r,T = qs
    require(r*r == N, "bad first exact root")
    D = N+4*c*H
    if tag == "discriminant":
        require(T*T < D < (T+1)**2, "bad second floor")
        return ()
    require(T*T == D and (T-r)%2 == 0, "bad second exact root")
    hi,lo = (T+r)//2,(T-r)//2
    require(hi >= lo > 0 and hi*lo == c*H, "bad reconstructed limbs")
    pairs = {(X//c,Y,X-Y) for X,Y in ((hi,lo),(lo,hi)) if X%c == 0}
    require(H%c == 0 or len(pairs)<=1, "asymmetric orientation failure")
    return tuple(sorted(pairs))


def native(candidates):
    """Additional exact native shell, before distributing factors on axes."""
    return tuple((v,w,I) for v,w,I in candidates if
                 v%13 == 0 and v%169 != 0 and w%13 != 0)

"""Exact composable native D=13 range gate. Python 3.10+, stdlib."""
from collections import Counter
from dataclasses import dataclass
from math import isqrt


E = (20748,45220,13260,184756,15708,20020,12540)
MARKS = (73,1181,29,5501,53,956353,5301533)
INERT = (7,11,19,23,31,101399)
NS13 = (2,5,6,7,8,11)
RES = tuple(b for b in range(52) if b%4==2 and b%13 in NS13)


def need(x,message):
    if not x:
        raise ValueError(message)


def ceil(n,d):
    return -((-n)//d)


def sqrt_up(n):
    return 0 if n==0 else isqrt(n-1)+1


def order3(n):
    need(n!=0,"zero has no finite 3-order")
    x=abs(n)
    lo,hi=0,x.bit_length()
    while lo<hi:
        e=(lo+hi+1)//2
        if x%3**e==0:
            lo=e
        else:
            hi=e-1
    return lo


def union(intervals):
    merged=[]
    for lo,hi in sorted((lo,hi) for lo,hi in intervals if lo<=hi):
        if merged and lo<=merged[-1][1]+1:
            merged[-1]=(merged[-1][0],max(hi,merged[-1][1]))
        else:
            merged.append((lo,hi))
    return tuple(merged)


def folded_orders(K,orders):
    need(all(0<=l<=h<=2*K for l,h in orders),"bad order interval")
    a=[(max(1,l),min(K-1,h)) for l,h in orders]
    b=[(2*K-min(2*K-1,h),2*K-max(K+1,l)) for l,h in orders]
    return union(a+b)


def count(lo,hi,b,m):
    return max(0,(hi-b)//m-(lo-1-b)//m)


@dataclass(frozen=True)
class Run:
    exponent: int
    lo: int
    hi: int
    excluded: int

    def count(self):
        q=self.excluded
        inv=pow(52,-1,q)
        return sum(count(self.lo,self.hi,b,52)-
                   count(self.lo,self.hi,b+52*((-b)*inv%q),52*q) for b in RES)

    def values(self):
        for b in RES:
            first=self.lo+(b-self.lo)%52
            for k in range(first,self.hi+1,52):
                if k%self.excluded:
                    yield (3**self.exponent)*k


def code(U,p,e):
    return (U*U-pow(3,e,p*p))%(p*p)


def marked(U,i):
    p=MARKS[i-1]
    return all(((z%p==0)==bool((i&j).bit_count()%2)) and z!=0
               for j,e in enumerate(E,1) for z in (code(U,p,e),))


def oriented(a,d,s,t):
    x,r=divmod(3*s+2*t-13*(3*a+2*d),26)
    y,z=divmod(-2*s+3*t-13*(-2*a+3*d),26)
    if r or z:
        return None
    B,C=a*s+d*t,d*t-a*s
    U=B+2*(x*x+y*y)
    def mul(x,y,v,w):
        return 2*(x*v-y*w),2*(x*w+y*v)
    f=mul(x,y,x+3*a+2*d,y-2*a+3*d)
    g=mul(x+3*a,y-2*a,x+2*d,y+3*d)
    need(26*U==169*(a*a+d*d)+s*s+t*t,"trace identity failed")
    need(sum(z*z for z in f)==U*U-B*B and sum(z*z for z in g)==U*U-C*C,
         "norm identity failed")
    need((g[0]-f[0],g[1]-f[1])==(24*a*d,10*a*d),"signed difference failed")
    return U


class Gate:
    def __init__(self,b=92378,K=22610):
        need(type(b) is type(K) is int and b>K>0,"invalid stock power")
        self.K=K
        self.B,self.C=3**b,3**K
        self.A,self.S=(self.B-self.C)//2,(self.B+self.C)//2
        self.V=isqrt(2*self.B**2+25)
        self.baseline=(13*self.B)**2
        self.cap=(13*self.V)**2
        self.H=self.A*self.S
        need(self.S%2==1 and self.S%13!=0 and self.A%169!=0 and self.A%13==0
             and self.H%169!=0,"native residue guards failed")
        need(order3(self.A)==order3(self.S)==K,"wrong ternary stock")

    def plan(self,material,orders):
        lower,upper=material
        need(lower<=upper,"reversed material interval")
        lo,hi=max(1,lower-self.baseline),min(self.cap,upper)-self.baseline
        folded=folded_orders(self.K,orders)
        if lo>hi:
            return ()
        r0,r1=sqrt_up(lo),isqrt(hi)
        need((r0-1)**2<lo<=r0**2 and r1**2<=hi<(r1+1)**2,"bad square floor")
        return tuple(Run(a,ceil(r0,3**a),r1//3**a,3**(b-a+1)) for a,b in folded)

    def check_magnitude(self,r,orders,panel,inert):
        """Exact leaf gate. Caller certifies the material-range membership."""
        N=r*r
        D=N+676*self.H
        T=isqrt(D)
        if T*T!=D:
            need(not verify(169,self.H,N,("discriminant",r,T)),"invalid floor rejection")
            return "nonsquare discriminant",None
        pairs=native(verify(169,self.H,N,("roots",r,T)))
        if not pairs:
            return "no native product",None
        need(len(pairs)==1,"ambiguous native products")
        v,w,_=pairs[0]
        sigma=order3(v)
        if not any(l<=sigma<=h for l,h in orders):
            return "wrong order alias",None
        a=Axes(self.A,self.S,v,w)
        js=a.clipped(height=(self.B,self.V))
        if not js:
            return "no height allocation",None
        need(len(js)==1,"ambiguous height fibre")
        axes=a.factors(js.start)
        U=oriented(*axes)
        if U is None or (U%64,U%3)!=(27,2):
            return "phase or heads",None
        need(self.B<U<=self.V,"height inverse failed")
        if inert and any(code(U,p,e)%p==0 for p in INERT for e in E):
            return "inert rows",None
        if not all(marked(U,i) for i in panel):
            return "marked rows",None
        return "accepted",(r,axes,U)

    def check(self,material,orders,*,panel=range(1,8),inert=True,limit):
        orders,panel=tuple(orders),tuple(panel)
        need(type(limit) is int and limit>=0,"invalid replay limit")
        need(all(i in range(1,8) for i in panel),"invalid marker index")
        runs=self.plan(material,orders)
        total=sum(r.count() for r in runs)
        need(total<=limit,"exact projection count exceeds caller replay limit")
        tally=Counter()
        hits=[]
        for run in runs:
            for r in run.values():
                reason,hit=self.check_magnitude(r,orders,panel,inert)
                if hit is None:
                    tally[reason]+=1
                else:
                    hits.append(hit)
        need(total==len(hits)+sum(tally.values()),"lost candidate")
        return total,dict(tally),tuple(hits)

"""Deterministic range certificates for the native D=13 gate."""
from collections import Counter
from dataclasses import dataclass, replace
from math import isqrt


PRIMES = (5,7,11,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97)
TAIL = tuple(q for q in range(101,312)
             if all(q%d for d in range(2,isqrt(q)+1)))


@dataclass(frozen=True)
class Slice:
    exponent: int
    lo: int
    hi: int
    excluded: int
    m: int
    b: int

    def size(self):
        p=self.excluded
        bad=self.b+self.m*(-self.b*pow(self.m,-1,p)%p)
        return count(self.lo,self.hi,self.b,self.m)-count(self.lo,self.hi,bad,self.m*p)

    def restrict(self,q,b):
        return replace(self,m=self.m*q,b=self.b+self.m*((b-self.b)*pow(self.m,-1,q)%q))

    def bisect(self):
        p=(self.lo+self.hi)//2
        return replace(self,hi=p),replace(self,lo=p+1)

    def values(self):
        for k in range(self.lo+(self.b-self.lo)%self.m,self.hi+1,self.m):
            if k%self.excluded:
                yield k


@dataclass(frozen=True)
class Budget:
    nodes: int = 10000
    ranks: int = 250000
    leaves: int = 10000
    roots: int = 1000
    tile: int = 32
    depth: int = 128


class Stats:
    def __init__(self,budget):
        need(all(type(v) is int for v in vars(budget).values()) and
             min(vars(budget).values())>=0 and budget.tile>0 and budget.depth<=256,"invalid budget")
        self.policy=budget
        self.nodes=self.ranks=self.leaves=self.roots=self.modular=self.height_roots=0
        self.bisections=self.sieves=0

    def add(self,name,n=1):
        value=getattr(self,name)+n
        if hasattr(self.policy,name):
            need(value<=getattr(self.policy,name),f"{name} budget exhausted")
        setattr(self,name,value)

    def size(self,s):
        self.add("ranks")
        return s.size()


class Query:
    def __init__(self,gate,material,orders,panel=range(1,8)):
        self.gate=gate
        self.orders=tuple(orders)
        self.panel=tuple(sorted(set(panel)))
        need(all(type(i) is int and 1<=i<=7 for i in self.panel),"invalid panel")
        self.tables={}
        self.space=tuple(Slice(r.exponent,r.lo,r.hi,r.excluded,52,b)
                         for r in gate.plan(material,self.orders) for b in RES)

    def table(self,exponent,p):
        key=exponent,p
        if key not in self.tables:
            self.tables[key]=self.make_table(exponent,p)
        return self.tables[key]

    def make_table(self,exponent,p):
        need(p in PRIMES or p in TAIL,"unsupported wheel prime")
        squares={s*s%p for s in range(p)}
        constant=676*self.gate.H%p
        base=self.gate.baseline%p
        step=pow(3,exponent,p)
        use_mark=p in MARKS and MARKS.index(p)+1 in self.panel
        use_inert=p in INERT
        heads=None
        if use_mark or use_inert:
            s=[pow(3,e,p) for e in E]
            if use_mark:
                i=MARKS.index(p)+1
                heads={u for u in squares if
                    all((u==v)==bool((i&j).bit_count()%2) for j,v in enumerate(s,1))}
            else:
                heads=squares-set(s)
        out=[]
        for k in range(p):
            r2=(step*k)**2%p
            if (r2+constant)%p in squares and (heads is None or
               any((676*u-4*(base+r2))%p in squares for u in heads)):
                out.append(k)
        return tuple(out)

    def split(self,s,p,stats):
        children=[]
        for b in self.table(s.exponent,p):
            child=s.restrict(p,b)
            n=stats.size(child)
            if n:
                children.append((child,n))
        return children

    def seeds(self,stats):
        for s in self.space:
            n=stats.size(s)
            if n:
                yield s,n

    def issue(self,budget,*,primes=PRIMES):
        """Deterministic choice by projected cost with rank budget."""
        primes=tuple(primes)
        need(all(type(p) is int and p in PRIMES for p in primes) and
             len(set(primes))==len(primes),"invalid issue prime subset")
        stats=Stats(budget)
        frontier=[]

        def walk(s,n,menu,depth):
            need(depth<=budget.depth,"depth budget exhausted")
            stats.add("nodes")
            if n<=budget.tile:
                stats.add("leaves",n)
                return ["leaf"]
            best=None
            for p in menu:
                kids=self.split(s,p,stats)
                mass=sum(w for _,w in kids)
                if mass<n:
                    key=(mass+len(kids),mass,p)
                    if best is None or key<best[0]:
                        best=(key,p,kids)
            if best is not None:
                _,p,kids=best
                stats.add("sieves")
                more=tuple(q for q in menu if q!=p)
                return ["sieve",p,[walk(t,w,more,depth+1) for t,w in kids]]
            stats.add("bisections")
            kids=[(t,stats.size(t)) for t in s.bisect()]
            return ["bisect",[walk(t,w,menu,depth+1) for t,w in kids if w]]

        for s,n in self.seeds(stats):
            frontier.append(walk(s,n,tuple(primes),0))
        return frontier,stats

    def validate(self,certificate,budget):
        """Check coverage before any expensive leaf evaluation."""
        stats=Stats(budget)
        leaves=[]

        def walk(s,n,menu,node,depth):
            need(depth<=budget.depth,"depth budget exhausted")
            stats.add("nodes")
            need(type(node) is list and node,"malformed certificate node")
            if node==["leaf"]:
                need(n<=budget.tile,"leaf exceeds tile")
                stats.add("leaves",n)
                leaves.append((s,n))
                return
            if node[0]=="sieve" and len(node)==3:
                _,p,sub=node
                need(type(p) is int and p in menu,"unavailable prime")
                kids=self.split(s,p,stats)
                need(sum(w for _,w in kids)<n,"sieve does not reduce exact mass")
                more=tuple(q for q in menu if q!=p)
                stats.add("sieves")
            elif node[0]=="bisect" and len(node)==2:
                sub=node[1]
                need(s.lo<s.hi,"cannot bisect a singleton")
                kids=[(t,stats.size(t)) for t in s.bisect()]
                need(sum(w for _,w in kids)==n,"bad bisection mass")
                kids=[(t,w) for t,w in kids if w]
                more=menu
                stats.add("bisections")
            else:
                raise ValueError("unknown certificate node")
            need(type(sub) is list and len(sub)==len(kids),"missing or excess child")
            for (t,w),entry in zip(kids,sub):
                walk(t,w,more,entry,depth+1)

        seeds=list(self.seeds(stats))
        need(type(certificate) is list and len(certificate)==len(seeds),"wrong root count")
        for (s,n),node in zip(seeds,certificate):
            walk(s,n,PRIMES,node,0)
        return sum(n for _,n in seeds),leaves,stats

    def replay(self,certificate,budget):
        initial,leaves,stats=self.validate(certificate,budget)
        pending=[]
        projected_tables={}
        for s,n in leaves:
            row=[]
            if s.exponent not in projected_tables:
                projected_tables[s.exponent]=tuple(
                    (p,frozenset(self.table(s.exponent,p))) for p in TAIL)
            tail=projected_tables[s.exponent]
            seen=0
            for k in s.values():
                seen+=1
                for p,allowed in tail:
                    stats.add("modular")
                    if k%p not in allowed:
                        break
                else:
                    stats.add("roots")
                    row.append(k)
            need(seen==n,"incorrect leaf length")
            if row:
                stride=3**s.exponent
                pending.extend(stride*k for k in row)
        counts=Counter()
        hits=[]
        for r in pending:
            reason,hit=self.gate.check_magnitude(r,self.orders,self.panel,True)
            counts[reason]+=1
            if reason not in ("nonsquare discriminant","no native product","wrong order alias"):
                stats.add("height_roots")
            if hit is not None:
                hits.append(hit)
        return initial,stats,dict(counts),tuple(hits)

from functools import cache
from hashlib import sha256
from math import gcd,isqrt,prod


G=Gate()

@cache
def phi(n):
    ds={d for j in range(1,isqrt(n)+1) if n%j==0 for d in (j,n//j)}
    return divide(3**n-1,prod(phi(d) for d in sorted(ds-{n})))

def right():
    return divide(3**13*23676985187207678801*prod(phi(j) for j in
        (272,304,816,2448,2736,8208,139536)),1155979998277555969873265235621575441*5641553)

def positive():
    J=(3,9,12,19,24,27,57,76,102,136,152,153,171,204,228,459,646,684,
       1224,2907,3672,3876,4104,7752,8721,11628,23256,69768,4,8,18,68,323)
    return 8*divide(prod(phi(j) for j in J)*gcd(phi(918),3**153+1+3**77),
                    4*37*956353*647)

def negative():
    J=(3,4,6,8,9,12,17,18,34,36,38,54,57,68,72,76,102,114,136,152,153,
       204,306,342,456,513,612,969,1026,1292,1368,1836,1938,2052,2584,5814,17442,34884)
    a=2*G.C*divide(prod(phi(j) for j in J)*gcd(phi(918),3**153+1+3**77),
                   4*19927*956353*3886548956077*1162320517*58207944947919348661687*42433591867081431926031613)
    return divide(a,56795)*70523

def case(a,tag,positive):
    d=right()
    s,t=divide(G.A,a),divide(G.S,d)
    axes=(a,d,s,t)
    U=oriented(*axes)
    rows=tuple(i for i in range(1,8) if marked(U,i))
    assert (U%2**32,U%64,U%3)==(tag,27,2) and G.B<U<=G.V
    assert rows==((1,2,3,4,5) if positive else ())
    if positive:
        assert sha256(format(U,"x").encode()).hexdigest()==(
            "477ff1dc7fdb8989868834b78a68fd6ca121be3ffc05b0050dd47bb309d1c316")
    P,Q=169*a*a+t*t,169*d*d+s*s
    delta=169*a*d-s*t
    r=abs(delta)
    assert G.baseline+r*r==P*Q
    sigma=order3(a*d)
    tau=min(sigma,2*G.K-sigma)
    assert tau==order3(delta)
    stride=3**tau
    lo,hi=r-52*stride,r+52*stride
    material=(G.baseline+lo*lo,G.baseline+hi*hi)
    args=(material,((sigma,sigma),))
    assert G.baseline<material[0]<=material[1]<G.cap
    total,tally,hits=G.check(*args,panel=range(1,6),limit=20)
    relaxed=G.check(*args,panel=(),limit=20)
    assert relaxed[2]==((r,axes,U),)
    assert bool(hits)==positive
    assert sum(tally.values())+(1 if positive else 0)==total
    opp=2*G.K-sigma
    alias=G.check(material,((opp,opp),),panel=(),limit=20)
    assert alias[0]==total and not alias[2] and alias[1]["wrong order alias"]==1
    # Enumerate just the prefiltered stride grid by an independently
    # written index loop, never the full determinant interval.
    direct=[k*stride for k in range(r//stride-52,r//stride+53)
            if k%3 and k%4==2 and pow(k,6,13)==12]
    got=sorted(r for row in G.plan(*args) for r in row.values())
    assert got==direct and len(got)==total
    assert G.check(material,((G.K,G.K),),panel=(),limit=20)==(0,{},())
    if positive:
        wide=((12,15),(2*G.K-14,2*G.K-12))
        assert folded_orders(G.K,wide)==((12,15),)
        k0,k1=-(-lo//3**12),hi//3**12
        direct_wide=[k*3**12 for k in range(k0,k1+1)
                     if k%81 and k%4==2 and pow(k,6,13)==12]
        packed=G.plan(material,wide)
        assert sum(c.count() for c in packed)==len(direct_wide)
        assert sorted(r for c in packed for r in c.values())==direct_wide
        wide_result=G.check(material,wide,panel=(),limit=100)
        assert wide_result[2]==((r,axes,U),)
        print("overlapping order intervals: one folded band,",
              wide_result[0],"magnitudes and one allocation")
    try:
        G.check(*args,panel=(),limit=total-1)
    except ValueError as exc:
        assert "replay limit" in str(exc)
    else:
        raise AssertionError("budget mutation passed")
    print("tag",tag,"order",sigma,"stride exponent",tau,"projected",total,
          "verdicts",tally,"accepted",len(hits),"opposite alias",opp)

RADIUS=2**18
BUDGET=Budget(nodes=1024,ranks=50000,leaves=10000,roots=1,tile=32)

def window(a,d,width):
    s,t=divide(G.A,a),divide(G.S,d)
    delta=169*a*d-s*t
    r=abs(delta)
    sigma=order3(a*d)
    tau=min(sigma,2*G.K-sigma)
    step=width*3**tau
    assert 0<r-step and G.baseline+(r+step)**2 < G.cap
    return (G.baseline+(r-step)**2,G.baseline+(r+step)**2),sigma,delta

def stats_tuple(s):
    return (s.nodes,s.ranks,s.leaves,s.modular,s.roots,s.height_roots)

def old_evidence():
    import json
    pending=[]
    for a,tag,panel,expected in (
        (positive(),993846107,range(1,6),(40331,9311,26361)),
        (negative(),1621374171,range(1,8),(40330,9312,26103)),
    ):
        mat,sigma,_=window(a,right(),RADIUS)
        q=Query(G,mat,((sigma,sigma),),panel)
        tree,issued=q.issue(BUDGET)
        pending.append(tree)
        n,s,res,hits=q.replay(tree,BUDGET)
        assert (n,s.leaves,s.modular)==expected and (s.nodes,s.ranks,s.roots,s.height_roots)==(996,996,1,1)
        assert (issued.ranks,issued.sieves)==(44856,72)
        assert res==({"accepted":1} if tag==993846107 else {"marked rows":1})
        assert tuple(U%2**32 for _,_,U in hits)==((tag,) if tag==993846107 else ())
        print(tag,sigma,n,stats_tuple(s),res)
    h=sha256((json.dumps(pending,separators=(",",":"))+"\n").encode()).hexdigest()
    assert h=="b87adee5e5c012cdc2c55fddc473f68f3f75c7aa6bd8f6a49063c20439a105c6"
    print("old trees",h)

def literal_points():
    #!/usr/bin/env python3
    """Two original D=13 SEVEN-row integers; standard library, no inputs/search.
    
    The 168 actual factors are reconstructed from cyclotomic/Aurifeuillian gcds
    and 97 explicit proper divisors. No primality of any large factor is assumed.
    Frozen main: 21ca85cc4eb2058ea165ceedabeb60425532a54d.
    """
    from functools import cache
    from math import gcd, isqrt, prod
    from hashlib import sha256
    import json
    
    F=(73,1181,29,5501,53,956353,5301533)
    E=(20748,45220,13260,184756,15708,20020,12540)
    I=(7,11,19,23,31,101399)
    assert all(all(p%r for r in range(2,isqrt(p)+1))for p in F+I+(13,))
    B,C=3**92378,3**22610;A,S=(B-C)//2,(B+C)//2
    def divisors(n):
        return sorted({d for r in range(1,isqrt(n)+1)if n%r==0 for d in(r,n//r)})
    @cache
    def phi(g,n):
        q=3**(g*n)-1
        for d in divisors(n)[:-1]:
            q,r=divmod(q,phi(g,d));assert r==0
        return q
    def vp(x,p):
        assert x>0
        e=0
        while x%p==0:x//=p;e+=1
        return e
    def refine(values):
        values=set(values)-{1}
        while True:
            order=sorted(values)
            hit=next(((x,y,gcd(x,y))for i,x in enumerate(order)
                      for y in order[:i]if gcd(x,y)>1),None)
            if hit is None:return order
            x,y,g=hit;values.difference_update((x,y))
            values.update({g,x//g,y//g}-{1})
    
    base_word=(1,3,6,17,18,34,36,153,204,216,408,459,612,1224,3672)
    base,r=divmod(2*prod(v//(v&-v)for n in base_word for v in(phi(19,n),)),7)
    assert r==0 and A%base==0
    words=[phi(1,n)for n in divisors(69768)]
    for n in divisors(69768):
        if n%12==6:
            j=n//6
            words.extend(gcd(phi(1,n),3**j+1+e*3**((j+1)//2))for e in(-1,1))
    drop={2,13,73,956353,5301533}
    old=[(q,vp(A,q))for q in refine(words+[base,A//C//base,*drop])if q not in drop]
    assert len(old)==71 and sorted(c for q,c in old)==[1]*70+[2]
    
    # Each row replaces old[index] by these proper factors and their exact quotient.
    SPLITS={
    10:[613],11:[103,307],12:[1871],14:[3079],15:[2851],16:[109,433],
    17:[1597],22:[12853],23:[229,248749],25:[436357],26:[919],
    27:[42509373931],28:[25309],29:[137,6458150122561],30:[409,49637281],
    31:[761,31769,3302353],32:[2161,15121,10512289,16569793],
    33:[457,2281,7753],34:[6213394261,35106034213],35:[119701],
    36:[53958784909638588059956801],37:[889321681],38:[2842147681],
    39:[54163,78031,1309455397],40:[13339,2370225727729,18922857792733],
    41:[2053,796177,36441469,366009862219342685069818843],42:[1138519513],
    43:[108541352593,1508513413743631110686752766593],44:[3877,475441789],
    45:[647,1600789,39039719,29134285181591],
    46:[3673,230736771829,889501314241,11786772814775877294179029,122217754676326531200106433310349],
    47:[122985481,371973907,521988673,7838445147111847,228305540799690255462485437,1848212935645687272656073991399],
    50:[883139339233,129518276313630399553,211063205771765084788013164175857],
    51:[27361,2440513,554918257,16623820924559970193,4423467837534931894322017,65728693546627445845131812634758774881],
    53:[68477,779415797],55:[28729,61561,595081,738721,12283273],
    56:[87211,1116289,1261639],57:[133723],58:[379849,11240401],
    59:[26423713],63:[6790753],64:[139537],65:[17443],
    66:[302329,334793377],68:[2697697,129349873],70:[279073]}
    atoms=[]
    for i,(q,c)in enumerate(old):
        pieces=SPLITS.get(i,[]);last,r=divmod(q,prod(pieces));assert r==0
        atoms.extend((v,c)for v in pieces+[last])
    atoms.sort()
    assert len(atoms)==168 and all(q>1 for q,c in atoms)
    assert sorted(c for q,c in atoms)==[1]*167+[2]
    assert all(gcd(q,r)==1 for i,(q,c)in enumerate(atoms)for r,k in atoms[:i])
    assert C*16*13*73*956353*5301533*prod(q**c for q,c in atoms)==A
    
    # h,k,b73,b956353,b5301533; seven little-endian group codes; actual plus word.
    CASES=[
    ((3,0,0,1,0),(13265393,14699238,13777760,1753529,6242336,14948540,10374696),
     2523089,19486,(144,304,2736,5168,7344,8208,15504,46512),
     1694572635,1975165424043182580,'484b230801f38866727421baad031c45c6cd2df93d028325244f9c6b20de3adf'),
    ((1,22610,1,0,0),(6381200,490855,5235742,13893999,14630719,5494999,7244860),
     1,21179,(272,304,816,912,2736,5168,8208,15504,46512),
     337744603,1962447964874440035,'5c52d5d29f916e42b0380f4663e05027505869de21eb0dc2dd2f8259081ede3f')]
    def mul(z,w):return(z[0]*w[0]-z[1]*w[1],z[0]*w[1]+z[1]*w[0])
    seen=set()
    answer=[]
    for anchor,codes,q,ell,js,low32,height,digest in CASES:
        h,k,b73,bP,bQ=anchor
        a=13*2**h*3**k*73**b73*956353**bP*5301533**bQ
        for g,code in enumerate(codes):
            for v,c in atoms[g::7]:
                width=2 if c==2 else 1;e=code&((1<<width)-1);code>>=width
                assert e<=c;a*=v**e
            assert code==0
        d=q*3**ell*prod(phi(1,j)for j in js)
        assert A%a==S%d==0
        assert(vp(a,3),vp(d,3))==(k,ell) and 0<ell<22610
        s,t=A//a,S//d
        x,rx=divmod(3*(s-13*a)+2*(t-13*d),26)
        y,ry=divmod(-2*(s-13*a)+3*(t-13*d),26)
        U,ru=divmod(169*(a*a+d*d)+s*s+t*t,26)
        assert rx==ry==ru==0 and U==B+2*(x*x+y*y)
        # Literal z=3-2i, iz=2+3i, both ORIGINAL Gaussian norm targets.
        minus=tuple(2*v for v in mul((x,y),(x+3*a+2*d,y-2*a+3*d)))
        plus=tuple(2*v for v in mul((x+3*a,y-2*a),(x+2*d,y+3*d)))
        assert sum(v*v for v in minus)==U*U-B*B
        assert sum(v*v for v in plus)==U*U-C*C
        assert(plus[0]-minus[0],plus[1]-minus[1])==(24*a*d,10*a*d)
        n,H=25+U*U,25+B*B
        assert H<n<=2*H and(U%64,U%3)==(27,2)
        values=[U*U-3**e for e in E]
        matrix=[[vp(v,p)for p in F]for v in values]
        assert matrix==[[(i&j).bit_count()%2 for j in range(1,8)]for i in range(1,8)]
        assert all(v%p for v in values for p in I)
        assert U%2**32==low32 and 10**18*n//H==height and U not in seen
        assert sha256(format(U,'x').encode()).hexdigest()==digest
        seen.add(U)
        answer.append((a,d,s,t,U))
    return tuple(answer)

def folded_reflect(bands):
    return tuple((2*G.K-r,2*G.K-l) for l,r in reversed(bands))

def tree_digest(tree):
    import json
    return sha256((json.dumps(tree,separators=(",",":"))+"\n").encode()).hexdigest()

def oracle(material,folded):
    """A separate index loop using only tail discriminants."""
    lower,upper=material
    r0=sqrt_up(lower-G.baseline)
    r1=isqrt(upper-G.baseline)
    counts=[]
    passed=[]
    for l,h in folded:
        stride=3**l
        first=ceil(r0,stride)
        last=r1//stride
        omit=3**(h-l+1)
        assert last+1-first<=2**19
        cover=52*omit
        p0=first%cover
        checks=[(p,first%p,stride%p,676*G.H%p) for p in TAIL]
        n=0
        for i in range(max(0,last+1-first)):
            v=p0+i
            if v%omit and v%4==2 and pow(v,6,13)==12:
                n+=1
                if all(pow(((c+i)*z)**2+H,(p-1)//2,p)!=p-1
                       for p,c,z,H in checks):
                    passed.append(stride*(first+i))
        counts.append(n)
    return tuple(counts),tuple(passed)

def run_new(name,mat,orders,folded,budget,expected_root):
    q=Query(G,mat,orders)
    assert folded_orders(G.K,orders)==folded
    count_by_band,tails=oracle(mat,folded)
    assert len(tails)==expected_root
    tree,planned=q.issue(budget)
    initial,leaves,sc=q.validate(tree,budget)
    by_band=tuple(sum(k.size() for k in q.space if k.exponent==l) for l,_ in folded)
    n,s,out,hits=q.replay(tree,budget)
    assert initial==n==sum(by_band)==sum(count_by_band)
    assert by_band==count_by_band and stats_tuple(sc)[:3]==stats_tuple(s)[:3]
    remain=tuple(sum(d for x,d in leaves if x.exponent==l) for l,_ in folded)
    assert sum(remain)==s.leaves and s.roots==expected_root
    print(name,"folded",folded,"cover",by_band,"leaves",remain,
          "plan",stats_tuple(planned),"verify",stats_tuple(s),"verdict",out,
          "tree",tree_digest(tree))
    return q,tree,s,out,hits,tails

def union_evidence():
    pts=literal_points()
    fixed=((12,13),(16,17),(45206,45207),(45202,45204))
    fold=((12,14),(16,18))
    r0=7*isqrt(G.cap-G.baseline)//8+1
    r1=r0+(2**18)*3**12-1
    mat=(G.baseline+(r0-1)**2+1,G.baseline+(r1+1)**2-1)
    assert mat[1]<G.cap and r0==(isqrt(mat[0]-1-G.baseline)+1)
    assert isqrt(mat[1]-G.baseline)==r1
    for a,d,s,t,_ in pts:
        assert not r0<=abs(169*a*d-s*t)<=r1
    d=right()
    for a in (positive(),negative()):
        assert not r0<=abs(169*a*d-(G.A//a)*(G.S//d))<=r1
    b=Budget(nodes=2500,ranks=180000,leaves=22000,roots=0,tile=24)
    q,tree,scan,out,hits,passed=run_new("off-center",mat,fixed,fold,b,0)
    assert not out and not hits and not passed and scan.height_roots==0
    # Changing the supplied union must not silently drop a whole folded band.
    malformed=Query(G,mat,(fixed[0],fixed[2]))
    try:
        malformed.replay(tree,b)
    except ValueError as exc:
        assert str(exc)=="wrong root count"
    else:
        raise AssertionError("lost-band mutation passed")
    print("lost-band mutation rejected")

    for (a,d,s,t,U),sgn in zip(pts,(1,-1),strict=True):
        tag=U%2**32
        m,sigma,delta=window(a,d,2**9)
        assert sgn*delta>0
        e=min(sigma,2*G.K-sigma)
        fold=((e-1,e+1),(e+3,e+4))
        reflected=folded_reflect(fold)
        order=fold+reflected
        b=Budget(nodes=300,ranks=24000,leaves=900,roots=1,tile=12)
        q,tree,scan,out,hits,passed=run_new(str(tag),m,order,fold,b,1)
        assert tuple(h[2] for h in hits)==(U,) and out=={"accepted":1}
        assert passed==(abs(delta),)
        root=verify(169,G.H,delta*delta,produce(169,G.H,delta*delta))
        assert root==((a*d,s*t,delta),)
        opposite=reflected if sigma<G.K else fold
        mirror=Query(G,m,opposite)
        same,ascan,reason,miss=mirror.replay(tree,b)
        assert same==sum(r.size() for r in q.space)
        assert reason=={"wrong order alias":1} and not miss and ascan.height_roots==0
        print(tag,"sign",sgn,"true order",sigma,"reflection",2*G.K-sigma,"rejected")

if __name__ == "__main__":
    import sys
    assert sys.argv[1:] in ([],["prior"],["union"])
    if sys.argv[1:] != ["union"]:
        old_evidence()
    if sys.argv[1:] != ["prior"]:
        union_evidence()
