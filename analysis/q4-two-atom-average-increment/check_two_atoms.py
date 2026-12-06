"""Exact controls for two exceptional private atoms in the Q4 hard stripe."""
from collections import Counter
from fractions import Fraction as F
from math import gcd
from pathlib import Path
from runpy import run_path
import sys

ROOT = Path(__file__).resolve().parent.parent
SHIFT = ROOT / "q4-simultaneous-stripe-increment" / "check_simultaneous_stripe.py"
ONE = ROOT / "q4-squareful-average-increment" / "check_averaged_cubic.py"


def crt(values):
    out, mod = 0, 1
    for a,q in values:
        out += mod*((a-out)*pow(mod,-1,q)%q)
        mod *= q
    return out


def roots3(p,k):
    roots=[z for z in range(2,p) if z**3%p==1]
    assert len(roots)==2
    q=p
    for _ in range(1,k):
        roots=[next(z+j*q for j in range(p) if (z+j*q)**3%(p*q)==1) for z in roots]
        q*=p
    return roots


def derivative(x,q,c,d,b):
    return (c*(pow(x,-2,q)-pow(x+d,-2,q))+b)%q


def value(x,q,c,d,b):
    return (c*(pow(x+d,-1,q)-pow(x,-1,q))+b*x)%q


def check_same_side():
    ell,ep,k,kp=7,13,3,2
    W,V=ell**k,ep**kp
    n=W*V
    c,m,h0=2,5,3
    d=-h0*m
    z,zp=roots3(ell,k)[0],roots3(ep,kp)[0]
    u,up=d*pow(z-1,-1,W)%W,d*pow(zp-1,-1,V)%V
    c1,c2=c*pow(V,-1,W)%W,c*pow(W,-1,V)%V
    b1=c1*(z-1)**3*pow(d,-2,W)%W
    b2=c2*(zp-1)**3*pow(d,-2,V)%V
    a=crt([(-b1*V,W),(-b2*W,V)])
    assert -a*pow(V,-1,W)%W==b1 and -a*pow(W,-1,V)%V==b2

    # Local primal critical roots multiply exactly, even at different depths.
    roots=[x for x in range(u%ell,W,ell) if derivative(x,W,c1,d,b1)==0]
    rootsp=[x for x in range(up%ep,V,ep) if derivative(x,V,c2,d,b2)==0]
    assert len(roots)==ell and len(rootsp)==ep
    expected={crt([(x,W),(xp,V)]) for x in roots for xp in rootsp}
    actual={x for x in range(n) if x%ell==u%ell and x%ep==up%ep and derivative(x,n,c,d,-a)==0}
    assert actual==expected and len(actual)==ell*ep

    # Check the signed complete coefficient as an exact phase polynomial.
    direct=Counter(value(x,n,c,d,-a) for x in range(n) if gcd(x*(x+d),n)==1)
    a1=Counter(value(x,W,c1,d,b1) for x in range(W) if x*(x+d)%ell)
    a2=Counter(value(x,V,c2,d,b2) for x in range(V) if x*(x+d)%ep)
    split=Counter()
    for x,u0 in a1.items():
        for y,v0 in a2.items():
            split[(V*x+W*y)%n]+=u0*v0
    assert direct==split

    # The simultaneous exceptional displacement condition has exactly four
    # classes at the two prescribed depths, with both sign choices retained.
    r1,r2=ell**2,ep**2
    kap1=c1*(z-1)**3*pow(m,-2,r1)%r1
    kap2=c2*(zp-1)**3*pow(m,-2,r2)%r2
    first={h for h in range(r1*r2)
           if (b1*h*h-kap1)%r1==0 and (b2*h*h-kap2)%r2==0}
    assert first=={crt([(s*h0,r1),(t*h0,r2)]) for s in (-1,1) for t in (-1,1)}
    assert len(first)==4


def check_slanted_boundary():
    m,mp,h0,k0,D,Dp,H,band=5,11,29,13,29,13,40,20
    ell,ep=7,19
    r1,r2=ell**2,ep**2
    q1,q2=D*r1,Dp*r2
    z,zp=roots3(ell,2)[0],roots3(ep,2)[0]
    kap1=2*(z-1)**3*pow(m,-2,r1)%r1
    kap2=3*(zp-1)**3*pow(mp,-2,r2)%r2
    b1=kap1*pow(h0,-2,r1)%r1
    b2=kap2*pow(k0,-2,r2)%r2
    assert gcd(m*ell*D,mp*ep*Dp)==1
    actual={(h,k) for h in range(-H,H+1) for k in range(-H,H+1)
            if h and k and h%D==0 and k%Dp==0
            and (b1*h*h-kap1)%r1==0 and (b2*k*k-kap2)%r2==0
            and abs(h*m-k*mp)<=band}
    assert actual=={(h0,k0),(-h0,-k0)}
    # The coefficient weights are sqrt(q1*q2) in this even-depth example,
    # so the same area-only failure remains after weighting.
    L=F(2*band,min(m,mp))
    assert 4*H*L/(q1*q2)<1
    for h,k in actual:
        I=range(5,401)
        J=range(9,59)
        dr,dj=k*mp,h*m-k*mp
        original={(r+j,r) for r in I for j in J}
        literal={(v,r) for v,r in original if (v+h*m,r+dr) in original}
        cut={(r+j,r) for r in I if r+dr in I for j in J if j+dj in J}
        assert literal==cut and literal


def check_budget():
    T,P,M,B=F(4,5),F(47,80),F(3,8),F(57,80)
    H,L=T-M,B-M
    assert H/2-P/4>0
    assert L-2*P/4==F(7,160)
    assert L/2-P/4==F(7,320)
    assert 2*P-T-B/2==F(3,160)
    axis=M+T/2+T/4-L/2
    assert axis==F(129,160) and 2*P-(T+B+axis)/2==F(1,64)


def check_local():
    check_same_side()
    check_slanted_boundary()
    check_budget()
    print("exact local multiplicities, signed CRT polynomial, isolated weighted boundary and budget passed")


def native_joint(atoms,m,n,mp,np,cp,cm,J):
    mean=run_path(str(ONE))["native_mean"]
    for side,ell in atoms:
        mm,nn,cc=(m,n,cp) if side==0 else (mp,np,cm)
        assert nn%ell**3==0 and nn%ell**4
        mean(ell,mm,nn,cc)
    left=[ell for side,ell in atoms if side==0]
    if len(left)==2:
        branches=[]
        for ell in left:
            W=ell**3
            zeta=roots3(ell,3)[0]
            local_c=cp*pow(m*(n//W),-1,W)%W
            b=local_c*(zeta-1)**3*pow(m,-2,W)%W
            branches.append((ell,b,(-b*(n//W)%W,W)))
        a=crt([pair for _,_,pair in branches])
        residues=set()
        for s in (-1,1):
            for t in (-1,1):
                h=crt([(s,left[0]**2),(t,left[1]**2)])
                for ell,b,_ in branches:
                    assert -a*pow(n//ell**3,-1,ell**3)%ell**3==b
                    assert (b*h*h-b)%ell**2==0
                residues.add(h)
        assert len(residues)==4
        print("native common Fourier mode has four simultaneous CRT classes",flush=True)
    else:
        assert len(left)==1 and abs(m-mp)<J
        print("native opposite critical modes coexist in the original slanted support",flush=True)


def replay_native(same_side):
    src=SHIFT.read_text()

    def replace(old,new):
        nonlocal src
        assert src.count(old)==1,old
        src=src.replace(old,new)

    replace("    first = M*P+(residue-M*P)%stride",
            "    candidates = [q for q in (31,37,43,61,67,73,79,97,103,109,127,139)\n"
            "                  if gcd(q,avoid*a*b)==1]\n"
            "    atoms = ((0,candidates[0]),(atom_side,candidates[1]))\n"
            "    for side,atom in atoms:\n"
            "        W = atom**3\n"
            "        atom_step = atom*W\n"
            "        atom_residue = (p*W-C-2*side*delta)*pow(2,-1,atom_step)%atom_step\n"
            "        residue = crt(residue,stride,atom_residue,atom_step)\n"
            "        stride *= atom_step\n"
            "    first = M*P+(residue-M*P)%stride")
    replace("    return ns,ps,ks,splits,(pa,pb)",
            "    for side,atom in atoms:\n"
            "        W = atom**3\n"
            "        assert ps[side][1]%W==0 and ps[side][1]%(atom*W)\n"
            "        assert ps[side][0]%atom and all(t%atom for t in ps[1-side])\n"
            "    return ns,ps,ks,splits,(pa,pb),atoms")
    replace("    ns,ps,ks,splits,local_primes = forced_aliases(",
            "    ns,ps,ks,splits,local_primes,atoms = forced_aliases(")
    replace("    assert J>100*(m+mp)*max(local_primes)",
            "    assert J>100*(m+mp)*max(local_primes)\n"
            "    native_joint(atoms,m,n,mp,np,cp,cm,J)")
    exec(compile(src,str(SHIFT),"exec"),
         {"__name__":"__main__","__file__":str(SHIFT),
          "atom_side":0 if same_side else 1,"native_joint":native_joint})


if __name__=="__main__":
    assert sys.argv[1:] in ([],["--local-only"],["--same-side"])
    check_local()
    if "--local-only" not in sys.argv:
        replay_native("--same-side" in sys.argv)
