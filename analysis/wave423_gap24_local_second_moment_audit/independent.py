#!/usr/bin/env python3
"""Independent native covariance and phase-gap controls for #3113."""
from fractions import Fraction as F
from itertools import combinations
from math import gcd, isqrt, prod

V=192
X,H,DELTA=V**96,V**64,V**82
A0,B0=17,14
PHASES=(73,181)
PANEL=tuple(p for p in range(5,V+1,4) if all(p%d for d in range(2,isqrt(p)+1)))
ANCHOR=tuple(p for p in PANEL if 16<=p<32)
BINS={}
for p in PANEL:
    j=0
    while p**(2**(j+1))<=V:
        j+=1
    BINS.setdefault(j,[]).append(p)
LATER=tuple(BINS[1])


def subsets(xs):
    return [T for s in range(len(xs)+1) for T in combinations(xs,s)]


def bounds_and_plant_gap():
    exp=F(3,4)+F(3,40)+F(2,87)+F(1,1024)
    threshold=F(17,20)
    assert threshold-exp==F(461,445440)
    print("Graded positive exponent",exp,"slack",threshold-exp)
    for phase,j in ((73,46),(181,100)):
        literal=lambda k:185*(1+k*k)+76*k-4
        assert all((literal(k+108)-literal(k))%216==0 for k in range(108))
        residues=tuple(k for k in range(108) if literal(k)%216==phase)
        assert j%108 in residues and (-j)%108 not in residues
        # Beyond this tested range the square gap is larger.
        edge=2*j+108
        pool=[k for k in range(-edge,edge+1) if k%108 in residues and k!=j]
        d=min(abs(k*k-j*j) for k in pool)
        assert (edge+1)**2-j*j>d
        gap=F(d,2*(1+j*j))
        margin=gap-F(1,20)
        assert margin>0
        print("Pinned proof seed phase",phase,residues,"square gap",d,
              "asymptotic X gap",gap,"margin after X/20",margin)


def seed_coeff(j):
    t=1+j*j
    return (2*216**2*t,2*216*(A0+B0)*t+4*j*432,
            (A0*A0+B0*B0)*t+4*j*(A0+B0)-4)


def norm(z,j):
    a,b,c=seed_coeff(j)
    return (a*z+b)*z+c


def good(p,m):
    return m*(m+24)%p==0


def local_phase(phase):
    return next(j for j in range(0,108,2) if norm(0,j)%216==phase)


def crt(a,m,b,p):
    return a+m*((b-a)*pow(m,-1,p)%p)


def residue_plan(j,hit):
    b,m=0,1
    for p in (*ANCHOR,*LATER):
        z=next(k for k in range(p) if good(p,norm(k,j))==(p==17 and hit))
        b=crt(b,m,z,p)
        m*=p
    return b,m


def native_at(j,target,plan):
    a,b,c=seed_coeff(j)
    u,v=plan
    floor_z=(isqrt(b*b+4*a*(target-c))-b)//(2*a)
    z=floor_z-(floor_z-u)%v
    assert z>=0 and norm(z,j)<=target<norm(z+v,j)
    return z


def ordinary_bruns(values):
    # Unshifted full polynomial, including the one-bin correction.
    pairs=[]
    for k,panel in sorted(BINS.items()):
        u=13+2*k
        e=[F(1)]+[F(0)]*u
        for p in panel:
            for d in range(u,0,-1):
                e[d]+=values[p]*e[d-1]
        pairs.append((sum((-1)**d*e[d] for d in range(u)),e[u]))
    return prod(U for U,W in pairs)-sum(
        W*prod(U for ell,(U,_) in enumerate(pairs) if ell!=k)
        for k,(_,W) in enumerate(pairs))


def coefficient(z,j,is_hit):
    m=norm(z,j)
    rt={p:sum(good(p,norm(z,k)) for k in range(p)) for p in PANEL}
    y={p:F(p+1,2*p-1) for p in PANEL}
    ave={p:F(rt[p],p) for p in PANEL}
    t={p:y[p]*ave[p] for p in PANEL}
    out=F(0)
    for q in ANCHOR:
        if is_hit is not None:
            assert good(q,m)==(is_hit and q==17)
        for U in subsets(LATER):
            if is_hit is not None:
                assert all(not good(p,m) for p in U)
            D=(q,)+U
            # Boolean extraction of the unshifted polynomial; the author
            # replay instead uses shifted elementary symmetric caps.
            raw=F(0)
            for S in subsets(D):
                vals={**t,**{p:F(int(p in S)) for p in D}}
                raw+=(-1)**(len(D)-len(S))*ordinary_bruns(vals)
            assert raw*(-1)**len(D)>0
            f=prod(int(good(p,m))-ave[p] for p in D)
            check=sum(prod(-ave[p] for p in D if p not in S)
                      for S in subsets(D) if all(good(p,m) for p in S))
            assert f==check
            term=f*raw*prod(y[p] for p in D)
            if is_hit is not None:
                assert (term<0)==(q==17 and is_hit)
            out+=term
    if is_hit is not None:
        assert (out<0)==is_hit
    return out


def record(phase,j,target,is_hit,plan):
    z=native_at(j,target,plan)
    s,t=A0+216*z,B0+216*z
    c,b=2+j*s,2+j*t
    A=s*s+t*t
    m=norm(z,j)
    assert gcd(s,t)==1 and s*b-t*c==6 and m%216==phase
    assert (s-b)**2+(t+c)**2==m and (s+b)**2+(t-c)**2==m+24
    a0=A-12+F(36,A)
    return (m,a0,coefficient(z,j,is_hit),A)


def supports(U,V0,r):
    m,a0,w,_=r
    return max(U,F(m-H),a0+H),min(V0,F(m))


def point_weight(r,z):
    m,a0,w,_=r
    return w*(int(m<=z+H)-int(m<=z))*int(a0<=z-H)


def pair(U,V0,r,s):
    a,b=supports(U,V0,r)
    c,d=supports(U,V0,s)
    assert a<b and c<d
    length=V0-U
    overlap=max(F(0),min(b,d)-max(a,c))
    formal=r[2]*s[2]*(overlap/length-(b-a)*(d-c)/length**2)
    ar=br=pr=F(0)
    cut=sorted({U,V0,a,b,c,d})
    for x,y in zip(cut,cut[1:]):
        z=(x+y)/2
        T,S=point_weight(r,z),point_weight(s,z)
        aweight=(y-x)/length
        ar+=aweight*T
        br+=aweight*S
        pr+=aweight*T*S
    assert formal==pr-ar*br
    return overlap,formal


def control(phase):
    j=local_phase(phase)
    hits=residue_plan(j,True)
    misses=residue_plan(j,False)
    r=record(phase,j,X//2,True,hits)
    m=r[0]
    U=F(m)-F(DELTA,2)+F(2,11)
    V0=U+DELTA
    w=H//6
    assert X//3<U<V0<X and 10*DELTA<X and DELTA**20>X**17
    assert V**2>7**5  # Onset margin, since loglog(V^96)<7.
    tests=[
        ("middle positive",m+H//2,True),
        ("middle negative",m+2*H//3,False),
        ("disjoint centered negative",m+3*H//2,True),
        ("near overlap edge",m+w//2,True),
        ("far overlap edge",m+H-w//2,True),
    ]
    for label,target,hit in tests:
        s=record(phase,j,target,hit,hits if hit else misses)
        assert r[3]!=s[3]
        for k in (r,s):
            m0,a0,wt,_=k
            assert a0+H<U<m0-H<m0<V0
            assert point_weight(k,F(m0-H))==wt and point_weight(k,F(m0))==0
            assert point_weight(k,F(m0-H)-F(1,19))==0
            assert point_weight(k,F(m0)-F(1,19))==wt
        dx=s[0]-m
        h,cov=pair(U,V0,r,s)
        assert h==max(0,H-dx)
        if label.startswith("middle"):
            assert w<dx<H-w
            assert (cov>0)==hit and cov
        elif label.startswith("disjoint"):
            assert dx>H and cov<0 and h==0
        elif label.startswith("near"):
            assert 0<dx<=w and H-w<=h<=H and cov>0
        else:
            assert H-w<=dx<H and 0<h<=w and cov>0
        print("native",phase,j,label,"gap 1e3/H",1000*dx//H,
              "overlap 1e3/H",1000*h//H,"covariance",1 if cov>0 else -1)

    # Fixed SMALL native top. Same-row shifts really can overlap, and the
    # subtraction of the same-row term must include different addresses.
    A=A0*A0+B0*B0
    a0=A-12+F(36,A)
    j0=isqrt(X//(2*A))
    j0-= (j0-j)%108
    m0,m1=norm(0,j0),norm(0,j0+108)
    assert m0%216==m1%216==phase and 0<m1-m0<H
    U=F(m0)-F(DELTA,2)+F(1,9)
    V0=U+DELTA
    assert a0+H<X//3<U<V0<X
    r0=(m0,a0,coefficient(0,j0,None),A)
    r1=(m1,a0,coefficient(0,j0+108,None),A)
    overlap,cov=pair(U,V0,r0,r1)
    assert r0[2] and r1[2] and cov and overlap==H-(m1-m0)
    print("same row control",phase,"shift gap",108,"distinct overlapping addresses, covariance",
          1 if cov>0 else -1)


def main():
    assert ANCHOR==(17,29) and LATER==(5,13)
    bounds_and_plant_gap()
    for phase in PHASES:
        control(phase)
    print("PASS: native middle signs, both separation edges, exact atoms and centered overlap")


if __name__=="__main__":
    main()
