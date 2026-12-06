"""Exact prime-power Fourier controls and native replay for the #2667 extension."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from math import gcd
from pathlib import Path
import sys

SEED = Path(__file__).resolve().parent.parent / "q4-simultaneous-stripe-increment" / "check_simultaneous_stripe.py"


def phase(x, modulus, c, d, b):
    return (c*(pow(x+d,-1,modulus)-pow(x,-1,modulus))+b*x)%modulus


def derivative(x, modulus, c, d, b):
    return (c*(pow(x,-2,modulus)-pow(x+d,-2,modulus))+b)%modulus


def second(x, modulus, c, d):
    return (2*c*(pow(x+d,-3,modulus)-pow(x,-3,modulus)))%modulus


def full(ell, k, c, d, b):
    q=ell**k
    return Counter(phase(x,q,c,d,b) for x in range(q) if x*(x+d)%ell)


def stationary(ell, k, c, d, b):
    q=ell**k
    layer=ell**(k//2)
    out=Counter()
    for u in range(q//layer):
        if u*(u+d)%ell and derivative(u,layer,c,d,b)==0:
            out[phase(u,q,c,d,b)] += layer
    return out


def cyclotomic(counts, ell,k):
    """Sparse exact reduction modulo Phi_(ell^k)."""
    slot=ell**(k-1)
    remainder=defaultdict(int)
    for index,c in counts.items():
        if index < (ell-1)*slot:
            remainder[index] += c
        else:
            for j in range(ell-1):
                remainder[index%slot+j*slot] -= c
    return {e:c for e,c in remainder.items() if c}


def equal(a,b,ell,k):
    return cyclotomic(a,ell,k)==cyclotomic(b,ell,k)


def valuation_reduction(ell, k, c, d, b):
    q=ell**k
    g=0
    while g<k and d%ell**(g+1)==0:
        g+=1
    if g==0:
        return
    actual=full(ell,k,c,d,b)
    if g==k:
        # Negative scalar is a legitimate coefficient in the polynomial.
        value=q-q//ell if b%q==0 else (-(q//ell) if b%(q//ell)==0 else 0)
        assert equal(actual,{0:value},ell,k)
        return
    scale=ell**g
    if b%scale:
        assert equal(actual,{},ell,k)
        return
    q0=q//scale
    expected=Counter()
    for x in range(q0):
        if x*(x+d)%ell:
            f=(-c*(d//scale)*pow(x*(x+d),-1,q0)+(b//scale)*x)%q0
            expected[scale*f] += scale
    assert equal(actual,expected,ell,k)


def check_local():
    for ell,k,c,d in ((5,2,3,1),(5,3,2,-2),(5,4,3,5),
                      (11,3,2,-11),(7,2,3,1),(31,3,1,31)):
        for b in (0,1,ell,ell**(k-1)):
            assert equal(full(ell,k,c,d,b),stationary(ell,k,c,d,b),ell,k)
            valuation_reduction(ell,k,c,d,b)
    for d in (0,5**3):
        for b in (0,1,5**2):
            valuation_reduction(5,3,2,d,b)
    for ell in (5,11,23):
        for d in range(1,ell):
            assert all(second(x,ell,1,d) for x in range(ell) if x*(x+d)%ell)

    # A genuinely degenerate allowed private prime. Exact cyclotomic result.
    ell,k=31,3
    assert [x for x in range(1,30) if derivative(x,31,1,1,715)==0]==[8]
    assert derivative(8,31**2,1,1,715)==second(8,31,1,1)==0
    assert cyclotomic(full(31,3,1,1,715),31,3)=={28477:961}
    for c,d in ((2,-3),(17,12)):
        q=31**3
        b=715*c*pow(d,-2,q)%q
        assert equal(full(31,3,c,d,b),{28477*c*pow(d,-1,q)%q:961},31,3)

    # Same fixed prime and a deeper exact cubic phase. The full sum is
    # evaluated by exact stationarity, avoiding a loop of length 31**6.
    for k in (3,6):
        lift,mod=5,31
        for _ in range(1,k):
            lift=next(lift+t*mod for t in range(31) if ((lift+t*mod)**3-1)%(31*mod)==0)
            mod*=31
        x=pow(lift-1,-1,mod)
        b=(pow(x+1,-2,mod)-pow(x,-2,mod))%mod
        assert x%31==8 and b%31==2
        expected={phase(x,mod,1,1,b):31**(2*k//3)}
        assert equal(stationary(31,k,1,1,b),expected,31,k)

    # Full mixed modulus. Verify the two local transform polynomials and
    # the hard interval orthogonality under a real rational twist.
    n,c,d,b=25*7,3,-4,11
    direct=Counter(phase(x,n,c,d,b) for x in range(n) if gcd(x*(x+d),n)==1)
    left=full(5,2,c*pow(7,-1,25),d,b*pow(7,-1,25))
    right=full(7,1,c*pow(25,-1,7),d,b*pow(25,-1,7))
    split=Counter()
    for u,nu in left.items():
        for v,nv in right.items():
            split[(7*u+25*v)%n]+=nu*nv
    assert direct==split
    lo,hi,theta=F(-5,3),F(94,11),F(53,77)
    ints=range(lo.__ceil__(),hi.__floor__()+1)
    literal=Counter((F(phase(x,n,c,d,0),n)+theta*x)%1 for x in ints if gcd(x*(x+d),n)==1)
    orthogonal=Counter((F(phase(y,n,c,d,0),n)+theta*x)%1 for x in ints
                       for y in range(n) if gcd(y*(y+d),n)==1 and (y-x)%n==0)
    assert literal==orthogonal and literal
    print("exact prime-power Fourier, Ramanujan, valuation, cubic and hard-cut controls passed")


def native_atom(ell,m,n,cp):
    W=ell**3
    assert n%W==0 and n%(W*ell)!=0 and gcd(m,W)==1
    n0=n//W
    c=cp*pow(m,-1,W)*pow(n0,-1,W)%W
    assert c%ell
    for d in (-m,-ell*m):
        u=next(u for u in range(1,ell) if u*(u+d)%ell)
        b=-derivative(u,W,c,d,0)%W
        assert derivative(u,W,c,d,b)==0
        assert equal(full(ell,3,c,d,b),stationary(ell,3,c,d,b),ell,3)
        valuation_reduction(ell,3,c,d,b)


def replay_native():
    src=SEED.read_text()

    def replace(old,new):
        nonlocal src
        assert src.count(old)==1, old
        src=src.replace(old,new)

    replace("    first = M*P+(residue-M*P)%stride",
            "    atom = next(q for q in (23,29,41,47,53,71,83,89,101,107)\n"
            "                if gcd(q,avoid*a*b)==1)\n"
            "    W = atom**3\n"
            "    atom_step = atom*W\n"
            "    atom_residue = (p*W-C)*pow(2,-1,atom_step)%atom_step\n"
            "    residue = crt(residue,stride,atom_residue,atom_step)\n"
            "    stride *= atom_step\n"
            "    first = M*P+(residue-M*P)%stride")
    replace("    return ns,ps,ks,splits,(pa,pb)",
            "    assert ps[0][1]%W==0 and ps[0][1]%atom_step!=0\n"
            "    assert all(q%atom for q in (ps[0][0],*ps[1]))\n"
            "    return ns,ps,ks,splits,(pa,pb),atom")
    replace("    ns,ps,ks,splits,local_primes = forced_aliases(",
            "    ns,ps,ks,splits,local_primes,atom = forced_aliases(")
    replace("    assert gcd(beta*c,total)==1",
            "    assert gcd(beta*c,total)==1\n"
            "    native_atom(atom,m,n,cp)\n"
            "    print(phase,(e,f),'exact native squareful atom',str(atom)+'^3',flush=True)")
    exec(compile(src,str(SEED),"exec"),
         {"__name__":"__main__","__file__":str(SEED),"native_atom":native_atom})


if __name__=="__main__":
    assert sys.argv[1:] in ([],["--local-only"])
    check_local()
    if not sys.argv[1:]:
        replay_native()
