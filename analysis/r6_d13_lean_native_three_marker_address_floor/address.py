"""Three native marker masks. Every height and residue operation is exact."""
import json
import sys
from functools import cache
from hashlib import sha256
from itertools import product
from math import gcd, isqrt, prod
from pathlib import Path

B, C = 3**92378, 3**22610
K = 22610
A, S = (B-C)//2, (B+C)//2
V = isqrt(2*B*B+25)
E = (20748,45220,13260,184756,15708,20020,12540)
F = (73,1181,29,5501,53,956353,5301533)
INERT = (7,11,19,23,31,101399)
MARKERS = ((73,1,3),(956353,6,17),(5301533,7,19))
AX_HASH = "9fddd632cc9a9a1f14e8d1bbd89d6569faeaa058a88cbbd88dc23daa20733b88"


def div(x,y):
    q,r = divmod(x,y)
    assert not r
    return q


@cache
def phi(n):
    ds = {r for i in range(1,isqrt(n)+1) if n%i==0 for r in (i,n//i)}
    return div(3**n-1,prod(phi(r) for r in sorted(ds-{n})))


def first(lo,hi,test):
    """First true in an increasing predicate, with hi+1 as sentinel."""
    hi += 1
    while lo < hi:
        c = (lo+hi)//2
        if test(c):
            hi = c
        else:
            lo = c+1
    return lo


def window(lo,hi,turn,test):
    """test admits a sublevel set around the known minimum turn."""
    if not test(turn):
        return None
    return first(lo,turn,test), first(turn,hi,lambda n:not test(n))-1


def crt(a,m,b,n):
    assert gcd(m,n)==1
    return a+m*((b-a)*pow(m,-1,n)%n),m*n


def bit(i,j):
    return (i&j).bit_count()%2


class Chart:
    def __init__(self,a,d,k,l):
        self.a = div(a,3**k)
        self.d = div(d,3**l)
        self.s = div(A,self.a)
        self.t = div(S,self.d)
        assert self.a%3 and self.d%3
        assert div(self.s,3**K)%3 and div(self.t,3**K)%3

    def material(self):
        @cache
        def signed(n):
            v = self.a*self.d*3**n
            return 169*v*v-A*S,v
        cross = first(0,2*K,lambda n:signed(n)[0]>=0)
        xs = [n for n in (cross-1,cross) if 0<=n<=2*K]
        def le(i,j):
            u,v=signed(i)
            w,x=signed(j)
            return abs(u)*x<=abs(w)*v
        turn = xs[0] if len(xs)==1 or le(*xs) else xs[1]
        def allowed(n):
            z,v = signed(n)
            return z*z<=169*(V*V-B*B)*v*v
        return window(0,2*K,turn,allowed)

    def raw(self,n,k):
        l=n-k
        a,d=self.a*3**k,self.d*3**l
        s,t=div(self.s,3**k),div(self.t,3**l)
        return (13*a)**2+t*t,(13*d)**2+s*s

    def height(self,n):
        lo,hi = max(0,n-K),min(n,K)
        @cache
        def R(k):
            return self.raw(n,k)
        turn = min(hi,first(lo,hi,lambda k:9*R(k)[0]>=R(k)[1]))
        p,q=R(turn)
        assert p*q>(13*B)**2  # product is flat down this diagonal
        return window(lo,hi,turn,lambda k:sum(R(k))<=26*V)

    def masks(self,n,p,i,m):
        q=p*p
        c=(169*self.a*self.a+self.t*self.t*pow(9,-n,q))%q
        d=(self.s*self.s+169*self.d*self.d*pow(9,n,q))%q
        h=[(pow(3,e,q),bit(i,j)) for j,e in enumerate(E,1)]
        assert all((H%p==1)==bool(y) for H,y in h)
        assert len({H for H,y in h if y})==4
        assert min(j for j in range(1,m+1) if pow(81,j,p)==1)==m
        slope=div(pow(81,m,q)-1,p)
        inv=pow(676,-1,q)
        base, fine = [], {}
        for b in range(m):
            z=pow(81,b,q)
            az,dz=c*c*z%q,d*d*pow(z,-1,q)%q
            W=(az+dz+2*c*d)*inv%q
            if any(((W-H)%p==0)!=bool(y) for H,y in h):
                continue
            base.append(b)
            eta=slope*(az-dz)*inv%p
            conflicting=[div(H-W,p)%p for H,y in h if y]
            if eta:
                fine[b]={v*pow(eta,-1,p)%p for v in conflicting}
            elif 0 not in conflicting:
                fine[b]=set()
        return base,fine


def count_class(lo,hi,b,m):
    return max(0,(hi-b)//m-(lo-1-b)//m)


def masks_count(tables,band,lift):
    if band is None:
        return 0
    lo,hi=band
    total=0
    for coords in product(*(t[1 if lift else 0] for t in tables)):
        b,L=0,1
        for r,(_,_,m) in zip(coords,MARKERS):
            b,L=crt(b,L,r,m)
        assert L==969
        if not lift:
            total+=count_class(lo,hi,b,L)
            continue
        jlo,jhi= -((b-lo)//L),(hi-b)//L
        if jlo>jhi:
            continue
        choices=[]
        for (p,_,m),r,tab in zip(MARKERS,coords,tables):
            bad=tab[1][r]
            start=div(b-r,m)
            step=div(L,m)
            choices.append([None]+[(v-start)*pow(step,-1,p)%p for v in sorted(bad)])
        for bad in product(*choices):
            v,M,sign=0,1,1
            for u,(p,_,_) in zip(bad,MARKERS):
                if u is not None:
                    v,M=crt(v,M,u,p)
                    sign=-sign
            total+=sign*count_class(jlo,jhi,v,M)
    return total


def codes(U,p):
    q=p*p
    vals=[(U*U-pow(3,e,q))%q for e in E]
    return tuple(2 if n==0 else int(n%p==0) for n in vals)


def check_native(row,a,d):
    s,t=div(A,a),div(S,d)
    x=div(3*(s-13*a)+2*(t-13*d),26)
    y=div(-2*(s-13*a)+3*(t-13*d),26)
    U=div(169*(a*a+d*d)+s*s+t*t,26)
    def mul(z,w):
        return 2*(z[0]*w[0]-z[1]*w[1]),2*(z[0]*w[1]+z[1]*w[0])
    minus=mul((x,y),(x+3*a+2*d,y-2*a+3*d))
    plus=mul((x+3*a,y-2*a),(x+2*d,y+3*d))
    assert sum(v*v for v in minus)==U*U-B*B
    assert sum(v*v for v in plus)==U*U-C*C
    assert (plus[0]-minus[0],plus[1]-minus[1])==(24*a*d,10*a*d)
    assert B<U<=V and (U%64,U%3)==(27,2)
    assert sha256(format(U,"x").encode()).hexdigest()==row["expected_U_hex_sha256"]
    assert all(codes(U,p)==tuple(bit(i,j) for j in range(1,8))
               for i,p in enumerate(F,1))
    assert all(codes(U,p)==(0,)*7 for p in INERT)
    return U


def main():
    src=Path(sys.argv[1]).read_bytes()
    assert sha256(src).hexdigest()==AX_HASH
    expect=[
        ((19485,19486),[(19485,None,0,0,0,0),(19486,(0,0),21,20,1,1)]),
        ((43789,43790),[(43789,(22610,22610),2,2,1,1),
                        (43790,(22610,22610),0,0,0,0)]),
    ]
    for idx,row in enumerate(json.loads(src)):
        k,l=row["k"],row["ell"]
        a=int(row["a_hex"],16)
        d=row["q"]*3**l*prod(phi(j) for j in row["J"])
        U=check_native(row,a,d)
        chart=Chart(a,d,k,l)
        m=chart.material()
        assert m==expect[idx][0]
        result=[]
        for n in range(m[0],m[1]+1):
            tables=[chart.masks(n,*s) for s in MARKERS]
            rect=max(0,n-K),min(K,n)
            h=chart.height(n)
            counts=tuple(masks_count(tables,w,digit)
                         for w in (rect,h) for digit in (False,True))
            result.append((n,h,*counts))
            # Replay the declared small base list against direct raw axes.
            # This never searches for candidate stocks or literal-axis pairs.
            bs=[b for b in range(969)
                if all(b%m in z[0] for z,(_,_,m) in zip(tables,MARKERS))]
            candidates=[k for b in bs
                        for k in range(b+969*(-((b-rect[0])//969)),rect[1]+1,969)]
            assert len(candidates)==counts[0] <= 21
            direct=[0,0,0]
            for j in candidates:
                P,Q=chart.raw(n,j)
                vals=[codes((P+Q)*pow(26,-1,p*p)%(p*p),p)
                      for p,_,_ in MARKERS]
                signature=[tuple(bit(i,k) for k in range(1,8)) for _,i,_ in MARKERS]
                assert all(tuple(int(z!=0) for z in r)==t for r,t in zip(vals,signature))
                fine=vals==signature
                height=26*B<P+Q<=26*V
                assert height==(h is not None and h[0]<=j<=h[1])
                direct[0]+=fine
                direct[1]+=height
                direct[2]+=height and fine
            assert tuple(direct)==counts[1:]
        assert result==expect[idx][1]
        print("tag",U%2**32,"material",m,"rows",result)
        print("literal U heads",[U%(p*p) for p,_,_ in MARKERS])
        if idx==0:
            n,j=19486,1938
            M=prod(chart.raw(n,k))
            P,Q=chart.raw(n,j)
            W=[(P+Q)*pow(26,-1,p*p)%(p*p) for p,_,_ in MARKERS]
            assert M==P*Q and (13*B)**2 < M <= (13*V)**2
            assert P+Q>26*V and (P+Q)%26==0
            assert W[0]==802
            assert all((code!=0)==bool(bit(i,b)) for (p,i,_),v in zip(MARKERS,W)
                       for b,code in enumerate(codes(v,p),1))
            assert codes(W[0],73)[6]==2
            Ubad=div(P+Q,26)
            e=(pow(Ubad,2,73**3)-pow(3,12540,73**3))%73**3
            assert e%73**2==0 and e!=0
            print("adverse actual address",(j,n-j),"U heads",W,"73 row",codes(W[0],73))


if __name__=="__main__":
    main()
