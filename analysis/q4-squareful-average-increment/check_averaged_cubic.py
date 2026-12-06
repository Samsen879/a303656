"""Exact cubic multiplicities and native checks for the averaged stripe extension."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from math import gcd
from pathlib import Path
import sys

SEED = Path(__file__).resolve().parent.parent / "q4-squareful-stripe-increment" / "check_squareful_stripe.py"


def two_roots(p,k):
    roots = [x for x in range(2,p) if x**3%p==1]
    assert len(roots)==2
    q=p
    for _ in range(1,k):
        roots=[next(x+t*q for t in range(p) if (x+t*q)**3%(p*q)==1) for x in roots]
        q*=p
    return roots


def derivative(x,q,c,d,b):
    return (c*(pow(x,-2,q)-pow(x+d,-2,q))+b)%q


def phase(x,q,c,d,b):
    return (c*(pow(x+d,-1,q)-pow(x,-1,q))+b*x)%q


def critical(p,k,c,d,zeta):
    q=p**k
    x=d*pow(zeta-1,-1,q)%q
    b=c*(zeta-1)**3*pow(d,-2,q)%q
    assert x%p and (x+d)%p
    assert derivative(x,q,c,d,b)==0
    assert (pow(x+d,-3,q)-pow(x,-3,q))%q==0
    v=3*c*(pow(x,-4,p)-pow(x+d,-4,p))%p
    assert v
    return x,b,v


def root_count(p,k,delta,v):
    q=p**k
    delta%=q
    if delta==0:
        return p**(k//2)
    a=0
    while delta%p==0:
        delta//=p
        a+=1
    return 2*p**(a//2) if a>=2 and a%2==0 and pow(-delta*pow(v,-1,p),(p-1)//2,p)==1 else 0


def reduced(counts,p,k):
    step=p**(k-1)
    out=defaultdict(int)
    for x,c in counts.items():
        if x < (p-1)*step:
            out[x]+=c
        else:
            for j in range(p-1):
                out[x%step+j*step]-=c
    return {x:c for x,c in out.items() if c}


def disc_transform(p,k,c,d,b,residue):
    q=p**k
    return Counter(phase(x,q,c,d,b) for x in range(residue,q,p))


def check_stationary(p,k,c,d,zeta,delta):
    q=p**k
    x,b,v=critical(p,k,c,d,zeta)
    b=(b+delta)%q
    j=k//2
    required=j+k%2
    roots=root_count(p,required,delta,v)
    expected=Counter()
    step=p**j
    for u in range(x%p,step,p):
        if derivative(u,p**required,c,d,b)==0:
            expected[phase(u,q,c,d,b)]+=p**required
    assert sum(expected.values())==step*roots
    assert reduced(disc_transform(p,k,c,d,b,x%p),p,k)==reduced(expected,p,k)


def check_congruences(p,k,c,m):
    q=p**k
    zeta=two_roots(p,k)[0]
    kap=c*(zeta-1)**3*pow(m,-2,q)%q
    for b in (0,p,kap,kap*pow(2,-2,q)%q,3,1,kap+p):
        hits=[h for h in range(q) if (b*h*h-kap)%q==0]
        expected=0 if b%p==0 else (2 if pow(kap*pow(b,-1,p),(p-1)//2,p)==1 else 0)
        assert len(hits)==expected
        for h in hits:
            x,bc,_=critical(p,k,c,-m*h,zeta)
            assert x%p and b%q==bc
        for D in (1,2,5,10):
            assert gcd(D,p)==1
            for H in (q//3,q+1,2*q+7):
                count=sum(1 for h in range(-H,H+1) if h and h%D==0 and (b*h*h-kap)%q==0)
                assert count<=len(hits)*(2*H//(D*q)+1)


def check_budget():
    T,M,P,B=F(4,5),F(3,8),F(47,80),F(57,80)
    assert T/4-(T-M)/2==-F(1,80)
    axis=M+T/2
    assert axis+F(31,40)/4-(B-M)/2==T
    assert 2*P-(T+B+axis+T/4-(B-M)/2)/2==F(1,64)
    assert 2*P-T-B/2==F(3,160)
    assert F(3,40)<F(13,160)<F(47,80)/2


def check_local():
    check_budget()
    for p,c,d in ((7,3,1),(13,2,-3),(31,7,4)):
        for k in range(1,5 if p!=31 else 4):
            q=p**k
            for zeta in two_roots(p,k):
                x,b,v=critical(p,k,c,d,zeta)
                ns=next(a for a in range(1,p) if pow(a,(p-1)//2,p)==p-1)
                for delta in (0,1,p,-p*p*v,-p*p*v*ns,p**3,-p**4*v):
                    hits=sum(derivative(y,q,c,d,b+delta)==0 for y in range(x%p,q,p))
                    assert hits==root_count(p,k,delta,v)
    for p,k in ((7,2),(7,3),(7,4),(7,5),(13,3),(13,4),(31,3)):
        zeta=two_roots(p,k)[0]
        for delta in (0,1,p,p*p,-p*p, p**3):
            check_stationary(p,k,2,3,zeta,delta)
    # Odd precision matters: a critical residue mod p is rejected at p^2.
    p,k=31,3
    zeta=two_roots(p,k)[0]
    x,b,v=critical(p,k,1,1,zeta)
    assert root_count(p,1,p,v)==1 and root_count(p,2,p,v)==0
    assert reduced(disc_transform(p,k,1,1,b+p,x%p),p,k)=={}
    for p in (7,13,31):
        check_congruences(p,2,3,2)
    print("exact multiplicities, odd precision, two displacement classes and exponent ledger passed")


def native_mean(ell,m,n,cp):
    W=ell**3
    n0=n//W
    assert gcd(ell,n0*m)==1 and n0*W==n
    c=cp*pow(m,-1,W)*pow(n0,-1,W)%W
    d=-m
    zeta=two_roots(ell,3)[0]
    x,b,v=critical(ell,3,c,d,zeta)
    aW=-b*n0%W
    a=aW+W*((1-aW)*pow(W,-1,n0)%n0)
    assert a%n0==1 and -a*pow(n0,-1,W)%W==b
    for depth in (1,2):
        q=ell**depth
        kap=c*(zeta-1)**3*pow(m,-2,q)%q
        assert [h for h in range(q) if (b*h*h-kap)%q==0]==[1,q-1]
    assert reduced(disc_transform(ell,3,c,d,b,x%ell),ell,3)==reduced({phase(x,W,c,d,b):ell**2},ell,3)
    assert reduced(disc_transform(ell,3,c,d,b+ell,x%ell),ell,3)=={}
    print("native split atom",str(ell)+"^3","exact critical index, odd-frequency thinning and two displacements passed",flush=True)


def replay_native():
    src=SEED.read_text()
    old="(23,29,41,47,53,71,83,89,101,107)"
    assert src.count(old)==1
    src=src.replace(old,"(31,37,43,61,67,73,79,97,103,109,127)")
    old="    for d in (-m,-ell*m):"
    assert src.count(old)==1
    src=src.replace(old,"    native_mean(ell,m,n,cp)\n"+old)
    # Run the inherited native CRT/endpoint replay, including its exact
    # hard-selector and shift-axis tests.
    assert src.count("    check_local()\n")==1
    src=src.replace("    check_local()\n","")
    exec(compile(src,str(SEED),"exec"),
         {"__name__":"__main__","__file__":str(SEED),"native_mean":native_mean})


if __name__=="__main__":
    assert sys.argv[1:] in ([],["--local-only"])
    check_local()
    if not sys.argv[1:]:
        replay_native()
