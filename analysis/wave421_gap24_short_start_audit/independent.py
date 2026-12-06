#!/usr/bin/env python3
"""Independent signed paired cuts, annulus and asymmetric native controls."""
from fractions import Fraction as F
from itertools import combinations
from math import floor, gcd, isqrt, prod

PS=(5,13)
D=prod(PS)
PHASES=(73,181)


def subsets(items):
    return [s for k in range(len(items)+1) for s in combinations(items,k)]


def count_exponents():
    k,h=F(27,256),F(229,256)
    eps,b=F(1,1024),F(1,87)
    cc=F(3,4)+k+F(1,512)+3*b+eps
    pos=F(3,4)+k+F(5,2)*b+eps
    strip=pos-k
    far=b-F(7,6)+eps
    assert 1-k==h and h-cc==F(49,29696)
    assert strip<pos<cc<h<F(9,10) and F(9,10)-h==F(7,1280)
    assert far<0
    print("Exponent ledger",h,cc,pos,strip,"gap",h-cc,"far relative",far)


def exception(g,A,p):
    n=6//g
    return A*(g*A-n)*(g*A+n)%p==0


def weighted_annulus():
    pp=(5,13,17)
    lo,hi=49,221
    points=[s*s+t*t for s in range(-isqrt(hi),isqrt(hi)+1)
                    for t in range(-isqrt(hi),isqrt(hi)+1) if lo<=s*s+t*t<=hi]
    closed=[A for A in points if lo<A]
    assert points.count(lo)>0 and points.count(hi)>0
    for g in (1,3):
        roots={p:sum(exception(g,s*s+t*t,p) for s in range(p) for t in range(p)) for p in pp}
        assert all(roots[p]<=6*p for p in pp)
        for j in (0,1,2):
            E={p:F(p,p-2)**j-1 for p in pp}
            direct=sum(prod(1+E[p] for p in pp if exception(g,A,p)) for A in closed)
            expanded=sum(prod(E[p] for p in P)*sum(all(exception(g,A,p) for p in P)
                          for A in closed) for P in subsets(pp))
            assert direct==expanded
            both=sum(prod(1+E[p] for p in pp if exception(g,A,p)) for A in points)
            assert both-direct==points.count(lo)*prod(1+E[p] for p in pp if exception(g,lo,p))
        print("Squared annulus exact expansion g",g,"closed upper/removed lower",
              points.count(hi),points.count(lo),"prime residue roots",roots)


def ellipse(Q,u,g,chart,Y):
    a=Q*Q+u*u
    nprime=(6//g)*(1 if chart=="s" else -1)
    return F(-nprime*u,a),F(Q*Q,a)*(Y+12-g*g*a-F(nprime*nprime,a))


def key(center,radius2,width):
    return None if radius2<0 else (floor(center/width),isqrt(floor(radius2/(width*width))))


def inside(z,pair):
    center,radius2=pair
    return (z-center)**2<=radius2


def gate(p,m):
    return m*(m+24)%p==0


def prime_counts(Q,u,g,chart,p):
    # Read true residue roots via one solvable determinant base, then shift.
    nprime=(6//g)*(1 if chart=="s" else -1)
    z0=(-nprime*pow(u,-1,Q))%Q
    w0=(nprime+u*z0)//Q
    A=Q*Q+u*u
    return sum(gate(p,g*g*A+(z0+Q*k)**2+(w0+u*k)**2-12) for k in range(p))


def marked_rows(Q,g,chart):
    rows={}
    nprime=(6//g)*(1 if chart=="s" else -1)
    for u in range(-Q,Q+1):
        if gcd(u,Q)!=1 or (u-Q)%2==0:
            continue
        z0=(-nprime*pow(u,-1,Q))%Q
        w0=(nprime+u*z0)//Q
        assert Q*w0-u*z0==nprime
        points=[]
        for k in range(-5,6):
            z,w=z0+Q*k,w0+u*k
            m=g*g*(Q*Q+u*u)+z*z+w*w-12
            if m%216 in PHASES:
                assert z%2==w%2==0
                points.append((z,m))
        rows[u]=points
    return rows


def actual_centered(m,counts):
    direct=prod(int(gate(p,m))-F(counts[p],p) for p in PS)
    expand=sum(prod(-F(counts[p],p) for p in PS if p not in S) for S in subsets(PS)
               if all(gate(p,m) for p in S))
    assert direct==expand
    return direct


def level_control(Q,g,chart,phase):
    rows=marked_rows(Q,g,chart)
    ms=sorted({m for records in rows.values() for z,m in records
              if g*g*Q*Q<m<(g*g+3)*Q*Q and m%216==phase})
    assert len(ms)>=2
    Y1,Y2=ms[0],ms[-1]
    for width in (F(Q,64),F(Q,17),F(Q,7),F(Q,3),F(Q,1)):
        representatives={}
        seen=[]
        mismatches=count=0
        corrections=signed_true=signed_representative=F(0)
        pos=neg=0
        for u,data in sorted(rows.items()):
            actual=[ellipse(Q,u,g,chart,Y) for Y in (Y1,Y2)]
            ks=tuple(key(*a,width) for a in actual)
            side=int(u>=0)
            if not seen or seen[-1][0]!=(side,ks):
                seen.append(((side,ks),u))
            ur=seen[-1][1]
            assert ur<=u and key(*ellipse(Q,ur,g,chart,Y1),width)==ks[0]
            ref=[ellipse(Q,ur,g,chart,Y) for Y in (Y1,Y2)]
            # Keep one and the same pair of representative cuts for each
            # of the four signed survivor projections at this u.
            counts={p:prime_counts(Q,u,g,chart,p) for p in PS}
            vol=F(0)
            if (side,ks) not in representatives:
                representatives[side,ks]=ur
            assert representatives[side,ks]==ur
            for S in subsets(PS):
                r=prod(S)
                nr=prod(counts[p] for p in S)
                vol+=F(nr,r)*prod(-F(counts[p],p) for p in PS if p not in S)
            assert vol==0
            for z,m in data:
                if m%216!=phase:
                    continue
                t=[inside(z,e) for e in actual]
                r=[inside(z,e) for e in ref]
                assert t==[m<=Y for Y in (Y1,Y2)]
                assert int(t[1])-int(t[0])==int(Y1<m<=Y2)
                value=actual_centered(m,counts)
                delta=int(t[1])-int(t[0])
                pos+=bool(delta and value>0)
                neg+=bool(delta and value<0)
                signed_true+=value*delta
                signed_representative+=value*(int(r[1])-int(r[0]))
                count+=1
                for i,(b,c) in enumerate(zip(t,r)):
                    if b==c:
                        continue
                    mismatches+=1
                    assert ks[i] is not None
                    a,k=ks[i]
                    assert ((a-k-1)*width<=z<=(a-k+1)*width
                            or (a+k)*width<=z<=(a+k+2)*width)
                    corrections+=value*(int(b)-int(c))*(-1 if i==0 else 1)
        assert signed_true-signed_representative==corrections
        if mismatches and corrections:
            print("Paired",chart,"phase",phase,"levels",Y1,Y2,"spacing",width,
                  "pieces",len(seen),"paid discrepancies",mismatches,
                  "signed atom error",corrections,"positive/negative native summands",pos,neg)
            assert count>0
            return
    raise AssertionError("no signed boundary defect on finite control")


PANEL=[p for p in range(5,129,4) if all(p%i for i in range(2,isqrt(p)+1))]
BINS={}
for p in PANEL:
    k=0
    while p**(2**(k+1))<=128:
        k+=1
    BINS.setdefault(k,[]).append(p)


def P_D(A,c,b,s,t):
    parts=[]
    for j,ps in BINS.items():
        k=13+2*j-sum(p in PS for p in ps)
        e=[F(1)]+[F(0)]*k
        for p in ps:
            if p in PS:
                continue
            R=sum(gate(p,A+(c+s*r)**2+(b+t*r)**2-12) for r in range(p))
            T=F(R*(p+1),p*(2*p-1))
            for i in range(k,0,-1):
                e[i]+=T*e[i-1]
        parts.append(((-1)**sum(p in PS for p in ps)*sum((-1)**i*e[i] for i in range(k)),e[k]))
    return prod(u for u,v in parts)-sum(v*prod(u for k,(u,w) in enumerate(parts) if k!=i)
                                      for i,(_,v) in enumerate(parts))


def native(phase,ratio,both):
    S=2**40
    X,H=S**6,S**4
    s0,t0,c0,b0=(17,14,2,2) if phase==73 else (11,14,-2,-2)
    a0=s0*s0+t0*t0
    modulus=216*D
    def pre(j):
        return a0+(c0+s0*j)**2+(b0+t0*j)**2-12
    k=next(j for j in range(0,modulus,2) if pre(j)%216==phase and
           gate(13,pre(j)) and gate(5,pre(j))==both)
    j0=isqrt(floor(ratio*H/a0))
    j=j0-(j0-k)%modulus
    c,b=c0+s0*j,b0+t0*j
    cs,ct=modulus*c,modulus*b
    l=isqrt((X//2)//(cs*cs+ct*ct))
    s,t=s0+l*cs,t0+l*ct
    assert s*b-t*c==6 and gcd(s,t)==1 and (s%2,t%2,c%2,b%2)==(1,0,0,0)
    A=s*s+t*t
    m=A+c*c+b*b-12
    assert m%216==phase and gate(13,m) and gate(5,m)==both
    assert (s-b)**2+(t+c)**2==m and (s+b)**2+(t-c)**2==m+24
    turn=A-12+F(36,A)
    R=m-turn
    assert R==F((s*c+t*b)**2,A) and abs(R/H-ratio)<F(1,100)
    counts={p:sum(gate(p,A+(c+s*r)**2+(b+t*r)**2-12) for r in range(p)) for p in PS}
    coefficient=actual_centered(m,counts)*P_D(A,c,b,s,t)*prod(F(p+1,2*p-1) for p in PS)
    assert (coefficient>0)==both and coefficient
    return X,H,m,turn,coefficient


def lengths(phase):
    tested=[]
    for tag,ratio,both in (("zero",F(4,5),True),("partial",F(5,3),False),("full",F(7,3),True)):
        X,H,m,a0,w=native(phase,ratio,both)
        J=2**220
        U=F(m-J//3)+F(1,11)
        V=F(m+2*J//3)-F(1,17)
        assert V-U>=2**219 and X//3<U<m-H<m<V<X
        assert (V-U)**10>X**9
        def sharp(z):
            return int(m<=z+H)-int(m<=z)
        def actual(z):
            return sharp(z)*int(a0<=z-H)
        assert sharp(m-H)==1 and sharp(m)==0
        assert actual(m-H)==int(tag=="full") and actual(m)==0
        pts=sorted({U,V,F(m)-H,F(m),a0,a0+H})
        integral=wrong=F(0)
        for a,b in zip(pts,pts[1:]):
            z=(a+b)/2
            if U<z<V:
                integral+=(b-a)*actual(z)
                wrong+=(b-a)*sharp(z)*int(a0<=z)
        expected=max(F(0),min(V,F(m))-max(U,F(m)-H,a0+H))
        assert integral==expected
        if tag=="zero":
            assert integral==0<wrong
        if tag=="partial":
            assert 0<integral<H==wrong and integral==m-a0-H
            assert actual(a0+H)==1 and a0+H>m-H
        if tag=="full":
            assert integral==H==wrong
        signed_total=w*integral
        assert (signed_total<0)==(tag=="partial") and (signed_total>0)==(tag=="full")
        tested.append((tag,">0" if w>0 else "<0",actual(m-H),actual(m)))
    print("Original native phase",phase,"bulk stratum, coefficient sign, atoms",tested)



def tangent_control():
    for Q,u,chart in ((2211,1000,"s"),(2240,1003,"t")):
        g=1
        assert gcd(Q,u)==1 and (Q-u)%2
        a=Q*Q+u*u
        Y=a-12+F(36,a)
        rad=ellipse(Q,u,g,chart,Y)[1]
        nearer=ellipse(Q,u-2,g,chart,Y)[1]
        farther=ellipse(Q,u+2,g,chart,Y)[1]
        assert rad==0 and nearer>16**2 and farther<0
        print("Unit-neighbor curvature test",chart,"zero radius then radius >16, other side inactive")


def main():
    count_exponents()
    weighted_annulus()
    tangent_control()
    for Q,g,chart in ((143,1,"s"),(540,1,"t")):
        for phase in PHASES:
            level_control(Q,g,chart,phase)
    for phase in PHASES:
        lengths(phase)
    print("PASS: signed paired cuts, actual annulus, both phases and asymmetric native bulk")


if __name__=="__main__":
    main()
