#!/usr/bin/env python3
"""Replay: python3 -I -B code/rank_angles.py"""
from collections import Counter,defaultdict
from fractions import Fraction as F
from itertools import product
from math import comb,prod,gcd,lcm,isqrt
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import fk,fac,divisors

def settings():
    assert 5000*84*65*8<3**18 and 168<2**8
    for m,s in product((2,3,4,5,8,16),(1,2,3,4,7,10)):
        K=(32*m*s)**2
        for n in [K,K+1,2*K,3*K+7]:
            assert 4*n<=3**isqrt(n)
            assert 3**(n//(2*m))>=(5000*84*65*8*n)**2*(4*n)**s
            assert (2*n+1)*4<=12*n
            assert comb((8*m+1)*s-1,s)<=comb((8*m+1)*s,s)
    print("threshold checks",144)

def big():
    # Compare the scale bin endpoints by integer powers in the true theorem range.
    m,s=4,2
    K=(32*m*s)**2
    assert K%(4*m*s)==0
    base=3**(K//(4*m*s))
    E=base**s
    powers=[base**t for t in range(8*m*s+2)]
    from bisect import bisect_right
    groups=defaultdict(list)
    total=layers=0
    low=3**K;high=low**2
    for a,b in product([0,43,2080,4096,27933,45000,K,82000,100001,2*K-1],
                       [0,1,17,321,11000,17335,33001,45794,57000,71500]):
        D=3**a*5**b
        if not low<=D<high:continue
        total+=1
        used=0
        for i,j,many in [(0,0,False),(a//3,b//3,True),
                         (max(0,a//2-1),max(0,b//2-1),False)]:
            d=3**i*5**j
            w=d*(4 if i else 1)*(6 if j else 1)//((3 if i else 1)*(5 if j else 1)) if many else 1
            used+=w*d**3
            z=tuple(bisect_right(powers,y)-1 for y in (3**(a-i),5**(b-j)))
            assert sum(z)<8*m*s
            groups[z].append((D,d,w))
            layers+=1
        assert (9*used)**2<=16**2*D**3
    for z,xs in groups.items():
        L=gcd(*(D//d for D,d,_ in xs))
        nn=0
        for D,d,w in xs:
            r=D//(L*d)
            assert r<E and L*r*d==D
            nn+=w*d*r*r
        Z=isqrt(nn-1)+1
        B=42*Z
        assert L>=5000*65*B*E*(2*B).bit_length()
    print("sampled joint periods, depths, groups",total,layers,len(groups))

def rad(d):
    return prod((F(q+1,q) for q in fac(d)),start=F(1))

def length(d):
    t=d*rad(d);assert t.denominator==1
    return int(t)

def dirs(D):
    # Canonical representative on each local projective line, then CRT.
    sets=[]
    for q,j in fac(D).items():
        d=q**j;u=(D//d)*pow(D//d,-1,d)
        sets.append([(u,t*u) for t in range(d)]+[(t*u,u) for t in range(0,d,q)])
    return [(sum(a for a,b in line)%D,sum(b for a,b in line)%D) for line in product(*sets)]

def assignment(D,ps):
    out=[]
    shape=dirs(D)
    assert len(shape)==length(D) and all(gcd(a,b,D)==1 for a,b in shape)
    for p in ps:
        roots=[v for v in shape if pow(9,v[0],p)==pow(25,v[1],p)]
        assert len(roots)==1
        out.extend(roots)
    return shape,out

def box(D,d,m):
    f=fac(D);s=len(f)
    z=1;index=[]
    for q,e in f.items():
        g=q**fac(d).get(q,0)
        v=g**(2*m*s)
        k=0;scale=1
        while scale<v:scale*=D;k+=1
        index.append(k)
    assert sum(index)<=(m-1)*s
    index[0]+=(m-1)*s-sum(index)
    for (q,e),k in zip(f.items(),index):
        t=0
        while t<e and q**((t+1)*2*m*s)<=D**k:t+=1
        z*=q**t
    assert z%d==0 and z**(2*m)<=D**(m-1)
    return z

def check(D,ps,m):
    s=len(fac(D))
    shape,pts=assignment(D,ps)
    counts={}
    for d in divisors(D):
        sub=Counter((i%d,j%d) for i,j in shape)
        assert all(v*length(d)==length(D) for v in sub.values())
        counts[d]=Counter((i%d,j%d) for i,j in pts)
        for p,(i,j) in zip(ps,pts):
            assert pow(9,i*(D//d),p)==pow(25,j*(D//d),p)
    for a,b in (0,0),(1,1),(1,0),(0,1):
        # Verify actual zero fibres on every full primitive line representative.
        for p,w in zip(ps,pts):
            h,g=fk.periods(p)
            valid=pow(3,h*a,p)*pow(5,g*b,p)%p==p-1
            for i,j in shape:
                x=(i-a)*pow(2,-1,h)%h;y=(j-b)*pow(2,-1,g)%g
                assert ((pow(3,2*x+a,p)+pow(5,2*y+b,p))%p==0)==(valid and w==(i,j))
    ds=[d for d in divisors(D) if d**(2*m)<=D**(m-1)]
    def moment(v,d):
        return F(counts[d][v[0]%d,v[1]%d]*length(d),length(D))
    def cost(d):return F(d*sum(z*z for z in counts[d].values()),D*D)
    for d in ds:assert sum(moment(v,d)**2 for v in shape)<=cost(d)*len(shape)
    # Branch: inspect an earlier direction, then choose a different precision.
    l=min(ds[1:] or [1])
    selected=Counter()
    for v in shape:
        opts=[d for d in ds if d%l==0]
        d=opts[(v[0]%l+v[1]%l)%len(opts)]
        selected[d,v[0]%d,v[1]%d]+=1
    used=sum(d**3 for d,a,b in selected)
    assert F(used)**m<=F(4,3)**(s*m)*D**(2*m-2)
    tot=F(0);right=F(0)
    for (d,a,b),v in selected.items():
        assert v*length(d)==len(shape)
        tot+=v*moment((a,b),d)**2/len(shape)
        right+=F(d*counts[d][a,b]**2,D**2)
    assert tot<=right
    # Hindsight: all eligible projections simultaneously, even if incomparable.
    ds0=[d for d in ds if d**(2*m)<=D**(m-2)]
    windows={box(D,d,m) for d in ds0}
    assert len(windows)<=comb(m*s-1,s-1)
    lhs=sum(max(moment(v,d) for d in ds0)**2 for v in shape)/len(shape)
    rhs=F(0)
    for z in windows:
        a=sum(max(moment(v,d) for d in divisors(z))**2 for v in shape)/len(shape)
        b=sum(moment(v,z)**2 for v in shape)/len(shape)
        assert a<=4**s*b
        rhs+=a
    assert lhs<=rhs
    return len(shape),len({d for d,a,b in selected})>1,len(windows),len(set(pts))

def mixed():
    # Explicit fixed-target same-round tests, with primitive biased old marginals.
    groups=defaultdict(list)
    for p in fk.inert_primes(7,100000):
        D=lcm(*fk.periods(p))
        q=max(fac(D)); d=D
        while d%q==0:d//=q
        if d>1 and d**24<=D**11 and D<=5000:
            groups[q,d].append((p,D))
    n=0
    for (q,d),xs in groups.items():
        if len({D for _,D in xs})<=1:continue
        ss=dirs(d)
        for a,b in fk.CLASSES:
            pct=Counter();diag=F(0);cap=F(0);N=len({D for p,D in xs})
            for D in {D for p,D in xs}:
                trace=Counter()
                for p,t in xs:
                    if t!=D:continue
                    h,g=fk.periods(p)
                    if pow(3,a*h,p)*pow(5,b*g,p)%p!=p-1:continue
                    roots=[u for u in ss if pow(9,u[0]*D//d,p)==pow(25,u[1]*D//d,p)]
                    assert len(roots)==1
                    trace[roots[0]]+=1
                for u,c in trace.items():pct[u]+=F(d*c,D)
                diag+=F(d**2*sum(j*j for j in trace.values()),D**2*len(ss))
                cap+=F(d*sum(j*j for j in trace.values()),D**2)
            k=(len(ss)+1)//2
            test=sum(pct[u]**2 for u in ss[:k])/k
            assert test<=2*sum(v*v for v in pct.values())/len(ss)<=2*N*diag<=2*N*cap
            n+=1
    assert n
    print("same round Cauchy and density",n)

def main():
    settings();big();mixed()
    groups=defaultdict(list)
    for p in fk.inert_primes(7,120000):
        D=lcm(*fk.periods(p))
        if D<=1200:groups[D].append(p)
    result=[check(D,ps,12) for D,ps in groups.items() if len(ps)>=2 or D<=150 or D%15==0]
    assert sum(b for a,b,c,d in result)>0 and max(x[2] for x in result)>1
    print("D, directions, mixed depths, boxes, most actual directions",
          len(result),sum(x[0] for x in result),sum(x[1] for x in result),
          sum(x[2] for x in result),max(x[3] for x in result))

if __name__=='__main__':
    assert __debug__
    main()
