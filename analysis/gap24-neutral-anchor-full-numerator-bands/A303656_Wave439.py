#!/usr/bin/env python3
"""Exact independent check for neutral lift multiplicities and centered products."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from hashlib import sha256
from math import gcd,isqrt,prod
from pathlib import Path
from runpy import run_path
import sys

PIN="a069cbc5a022c9de0dd47efad739553e415c48f926c36d12a837e7876402071d"
E,q,qp,W=1080,61,53,7
X,H,K=W**288,W**192,W**96


def crt(a,m,b,n):
    assert gcd(m,n)==1
    return (a+m*((b-a)*pow(m,-1,n)%n),m*n)


def norm(Q,u,z,w):
    return Q*Q+u*u+z*z+w*w-12


def marks(Q,u,z0,p):
    pivot=(-6*pow(u,-1,Q)-z0)*pow(E,-1,Q)%Q
    out=[]
    for t in range(p):
        z=z0+E*t
        w=(6+u*z)*pow(Q,-1,p)%p
        m=norm(Q,u,z,w)
        if m*(m+24)%p==0:
            out.append(crt(pivot,Q,t,p)[0])
    return pivot,out


def weight(A,p):
    # Difference in the marked variable computes its derivative exactly.
    bins=defaultdict(list)
    for r in range(5,W**3+1,4):
        if any(r%k==0 for k in range(2,isqrt(r)+1)):
            continue
        j=0
        while r**(2**(j+1))<=W**3:
            j+=1
        roots=4-2*(A%r==0)-(A%r==6%r)-(A%r==(-6)%r)
        bins[j].append((r,F(r+1,2*r-1)*F(roots,r)))
    def polynomial(value):
        uv=[]
        for j,values in bins.items():
            cap=13+2*j
            el=[F(1)]+[F()] * cap
            for r,x in values:
                if r==p:
                    x=value
                for k in range(cap,0,-1):
                    el[k]+=x*el[k-1]
            uv.append((sum((-1)**k*el[k] for k in range(cap)),el[cap]))
        return prod(u for u,v in uv)-sum(
            v*prod(uu for k,(uu,_) in enumerate(uv) if k!=j)
            for j,(_,v) in enumerate(uv))
    derivative=polynomial(F(1))-polynomial(F())
    roots=4-2*(A%p==0)-(A%p==6%p)-(A%p==(-6)%p)
    ans=-derivative*F(p+1,2*p-1)*(1-F(roots,p))
    assert ans>0
    return ans


def count_tests(Q,n,p):
    assert Q%n==0 and gcd(n,p)==1
    for target,neutral in ((p*n,True),((p+1)*n,False)):
        lo,hi=target-2*p,target+2*p
        assert F(1,2*W**48)<F(lo,p*Q)<F(hi,p*Q)<F(2,W**48)
        N=lambda g: hi//g-(lo-1)//g
        keep0=[h for h in range(lo,hi+1) if h%p==0 and h%n]
        keep1=[h for h in range(lo,hi+1) if h%p and h%n]
        assert len(keep0)==N(p)-N(p*n)
        assert len(keep1)==N(1)-N(p)-N(n)+N(p*n)
        assert (target%p==0)==neutral and target not in keep0+keep1


def center_test(same_starts_a,same_starts_b):
    n=len(same_starts_a)
    same=F(sum(a*b for a,b in zip(same_starts_a,same_starts_b)),n)
    independent=F(sum(a*b for a in same_starts_a for b in same_starts_b),n*n)
    means=F(sum(same_starts_a),n)*F(sum(same_starts_b),n)
    assert independent==means
    return same-independent


def fixture(phase,other_residue,offset,z0):
    C,_=crt(3,E,51,q)  # A=0 mod 61, so just two genuine 61 lifts.
    stride=E*q*qp
    d=W**48-(W**48-1)%stride
    assert gcd(d,C)==1
    start,step=crt(659,E,1,q)
    seed,step=crt(start,step,other_residue,qp)
    target=isqrt(X//700000)//d
    n=target-(target-seed)%step-offset*step
    Q,Qp=d*n,d*(n+stride)
    u,up=Q-C,Qp-C
    assert gcd(Q,Qp)==d and d<=W**48
    assert (Qp-Q)**48>X**7  # beyond the inherited near-pivot cutoff, e.g. eta=1/48
    for a,b in ((Q,u),(Qp,up)):
        assert gcd(a,b)==1 and gcd(q*qp,a)==1 and (a%E,b%E)==(659,656)
        assert X<=10**6*(a*a+b*b) and 1000*(a*a+b*b)<=X
    A,Ap=Q*Q+u*u,Qp*Qp+up*up
    assert 0<Ap-A<50000*H
    pivot,left_q=marks(Q,u,z0,q)
    pivot_other,left_qp=marks(Q,u,z0,qp)
    _,right_q=marks(Qp,up,z0,q)
    _,right_qp=marks(Qp,up,z0,qp)
    assert pivot==pivot_other and [len(v) for v in (left_q,left_qp,right_q,right_qp)]==[2,4,2,4]
    # Find the pinned actual upper/lower atom shared by both true anchors.
    for t in (lift+shift*q*Q for lift in left_q for shift in (0,-1)):
        if t%(qp*Q) not in left_qp:
            continue
        z=z0+E*t
        w,rem=divmod(6+u*z,Q)
        assert rem==0
        m=norm(Q,u,z,w)
        if X<3*(m-H) and m+H<X:
            break
    else:
        raise AssertionError("no common real endpoint atom")
    assert (m%216,m%5,m*(m+24)%(q*qp))==(phase,3,0)
    assert m==(Q-w)**2+(u+z)**2
    assert m+24==(Q+w)**2+(u-z)**2
    # At Y=m the actual radical gives the literal integer t on its edge.
    A0=A+F(36,A)-12
    projection=Q*z+u*w
    assert A*z+6*u==Q*projection
    assert A*(m+12-A)-36==projection*projection
    assert m==A0+F(projection*projection,A)
    def cut(Y):
        discr=Q*Q*(A*(Y+12-A)-36)
        root=isqrt(discr.numerator//discr.denominator)
        integer_root=(discr==root*root)
        if projection>0:
            return (root-6*u-A*z0)//(E*A)
        numer=-root-int(not integer_root)-6*u-A*z0
        return numer//(E*A)-int(integer_root and numer%(E*A)==0)
    # At a lower geometric edge the subtracted prefix must be strictly below f.
    cuts=[cut(Y) for Y in (F(m)-F(1,7),F(m))]
    assert cuts==([t-1,t] if projection>0 else [t,t-1])
    atom_values=[int(S<m<=S+H) for S in (F(m-H)-F(1,7),F(m-H))]
    assert atom_values==[0,1]
    assert int(m<m<=m+H)==0
    assert center_test(atom_values,atom_values)==F(1,4)

    # At an integer endpoint the two literal prefixes use t and t-1.
    # Verify the geometric numerator identity including the one exact atom.
    k=n+1
    for M in (t,t-1):
        phases={F(k*(a-M),Q)%1 for a in left_q+left_qp}
        assert len(phases)==1
        phases1={F((q*k+1)*(a-M),q*Q)%1 for a in left_q}
        assert len(phases1)==2
        for p,root_list in ((q,left_q),(qp,left_qp)):
            mod=p*Q
            h=p*k
            for root in root_list:
                assert F(h*(root-M),mod)%1==F(k*(pivot-M),Q)%1
            # (e(h/mod)-1) times the extra integer term at t.
            delta=Counter()
            delta[(h*(1-t))%mod]+=1
            delta[(-h*t)%mod]-=1
            edges=Counter({(-h*(t-1))%mod:1})
            edges[(-h*t)%mod]-=1
            assert delta==edges
    for p in (q,qp):
        count_tests(Q,n,p)
        count_tests(Qp,n+stride,p)
    assert n+1==k and k%n  # the reduced progression is the same for both labels
    assert all(p*n%n==0 and p*k%n!=0 for p in (q,qp))

    # Strip the common neutral phases/denominators, but retain each actual
    # signed Brun weight and the true lift count. Diagonal subtraction matters.
    left={q:weight(A,q)*F(2,q),qp:weight(A,qp)*F(4,qp)}
    right={q:weight(Ap,q)*F(2,q),qp:weight(Ap,qp)*F(4,qp)}
    exact=left[q]*right[qp]+left[qp]*right[q]
    merged=sum(left.values())*sum(right.values())
    assert merged-exact==sum(left[p]*right[p] for p in (q,qp))>0
    return phase,(len(left_q),len(left_qp)),d.bit_length()


def far_pair(helper):
    # Reuse only the independent rotated-row geometry from Wave 437.
    ctx=run_path(str(helper))
    residue,step=ctx["merge"](656,E,1,ctx["CC"])
    residue,step=ctx["merge"](residue,step,0,ctx["NN"])
    bound=ctx["parameter"]
    top=ctx["top"]
    Q,u=top(bound(X//16000,residue,step),1)
    A=Q*Q+u*u
    Qp,up=top(bound(A+W**228//2,residue,step),-1)
    Ap=Qp*Qp+up*up
    d=gcd(Q,Qp)
    assert d**100<X and gcd(q*qp,Q*Qp)==1
    for phase in (73,181):
        ctx["marked"](q,Q,u,phase)
        ctx["marked"](qp,Qp,up,phase)
    tau,taup=A+F(36,A)-12,Ap+F(36,Ap)-12
    center,delta=F(X,2),W**252
    left_mask=W**22*Q//(4*W**144)
    right_mask=W**22*Qp//(4*W**144)
    assert F(2*left_mask,q*Q) <= F(W**22,q*W**144)
    assert F(2*right_mask,qp*Qp) <= F(W**22,qp*W**144)
    for left_type,right_type in ((0,0),(0,1),(1,0)):
        start=K+left_mask//q+1
        h=next(q*k+left_type for k in range(start,start+10) if (q*k+left_type)%(Q//d))
        assert h-q*K>left_mask
        exact=F(h,q)**2*Ap*(center-taup)/(A*(center-tau))
        k0=isqrt(exact.numerator//exact.denominator)
        first=k0+right_mask//qp+1
        hp=next(qp*k+right_type for k in range(first,first+10) if (qp*k+right_type)%(Qp//d))
        assert right_mask<hp-qp*k0<W**24
        assert 2000*W**36<F(hp,qp)-F(h,q)<5000*W**36
        ratio=F(A,Ap)*F(hp*q,h*qp)**2
        for i in (0,1):
            for ip in (0,1):
                for Z in (center-F(delta,2),center+F(delta,2)):
                    t,tp=Z+i*H-tau,Z+ip*H-taup
                    assert F(h*h, (2*E*q)**2*A*t)*H*H<1
                    assert abs(1-ratio*t/tp)*delta/H<F(1,10**8)


if __name__=="__main__":
    if len(sys.argv)>1:
        assert sha256(Path(sys.argv[1]).read_bytes()).hexdigest()==PIN
    print("Native shared atom, lift counts, pivot gcd bits:")
    print(fixture(73,14,16,812))
    print(fixture(181,11,2,2))
    if len(sys.argv)>2:
        helper=Path(sys.argv[2])
        assert sha256(helper.read_bytes()).hexdigest()=="51c579ba05834fc27dc038974cacda56e34789a27ec4118c045abc35ee14f58a"
        far_pair(helper)
        print("Farther-out exact principal controls: types 00, 01, 10")
    assert F(2,3)+F(1,2)+F(1,10)==F(19,15)
    assert F(7,6)+F(1,87)<F(19,15)
    print("PASS: shared lifts, integer atoms, distinct labels, deleted progressions and centering")
