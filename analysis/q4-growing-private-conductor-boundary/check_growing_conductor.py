"""Exact numeric and native signed controls for the all-conductor bound."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd,prod
from pathlib import Path
from runpy import run_path
import sys

ROOT=Path(__file__).resolve().parent.parent
JOINT=ROOT/"q4-joint-frequency-boundary-increment"/"check_joint_frequency.py"
TWO=ROOT/"q4-two-atom-average-increment"/"check_two_atoms.py"


def crt(values):
    x,m=0,1
    for a,q in values:
        x+=m*((a-x)*pow(m,-1,q)%q)
        m*=q
    return x


def hensel(p,e,roots,predicate):
    q=p
    for _ in range(1,e):
        roots=[r+t*q for r in roots for t in range(p)
               if predicate(r+t*q)%(p*q)==0]
        q*=p
    return roots


def ledger_prime(p,e):
    return 4*(e+1)+(8*((e+1)//2) if p%3==1 and e>=3 else 0)


def check_profiles():
    factors=[(7,9),(11,6),(13,7),(17,2),(19,8),(31,3)]
    n=prod(p**e for p,e in factors)
    planted,congruences=5,[]
    mass=1
    for p,e in factors:
        generic=[4]*(e+1)
        split= p%3==1 and e>=3
        depths=(e+1)//2 if split else 0
        # Each exceptional disc has two root classes at fixed mode.
        expanded=generic+[2 for _ in range(2*2*depths)]
        assert sum(expanded)==ledger_prime(p,e)
        assert sum(expanded)<=8*(e+1)<=16**e
        mass*=sum(expanded)
        if not split:
            continue
        mod=p**depths
        z=hensel(p,depths,[z for z in range(2,p) if z**3%p==1],lambda t:t**3-1)[0]
        local=pow(n//p**e,-1,mod)
        kap=local*(z-1)**3*pow(2,-2,mod)%mod
        b=kap*pow(planted,-2,mod)%mod
        a=-b*(n//p**e)%mod
        roots=hensel(p,depths,[t for t in range(p) if (b*t*t-kap)%p==0],
                     lambda t:b*t*t-kap)
        assert set(roots)=={planted%mod,-planted%mod}
        congruences.append((p,e,mod,a,kap,roots))
    assert mass==prod(ledger_prime(p,e) for p,e in factors)

    a=crt((aa,q) for _,_,q,aa,_,_ in congruences)
    actual=set()
    for r in product(*(rec[-1] for rec in congruences)):
        h=crt((x,rec[2]) for x,rec in zip(r,congruences))
        actual.add(h)
        for p,e,q,aa,kap,_ in congruences:
            b=-a*pow(n//p**e,-1,q)%q
            assert (b*h*h-kap)%q==0 and gcd(h,p)==1
            rebuilt=-kap*pow(h,-2,q)*(n//p**e)%q
            assert rebuilt==aa
    assert len(actual)==2**len(congruences)==16

    # All branch exponents are checked without real approximations.
    assert 128*24<=4096 and 8*6<=128
    for p,e,q,aa,kap,_ in congruences:
        assert q*q<=p**(e+(e%2))  # odd prefactor removes the extra digit
    assert F(4,5)<2*(F(4,5)-F(3,8))


def check_weighted_gcd():
    primes=(5,7,13,19)
    n=prod(primes)
    got=Counter(gcd(h,n) for h in range(n))
    exact=Counter({1:1})
    for p in primes:
        part=Counter()
        for rad,coef in exact.items():
            part[rad]+=(p-1)*coef
            part[rad*p]+=coef
        exact=part
    assert got==exact
    assert Counter(gcd(h,n) for h in range(-3*n,3*n+1) if h)==Counter({d:6*c for d,c in exact.items()})
    # Strictly greater than n sqrt(1) in the radical expression.
    assert any(d>1 and c for d,c in exact.items())


def check_shift_support():
    m,mp,T,R,B,c=4,7,180,99,48,F(1,3)
    hcap,kcap=int(c*T/m),int(c*T/mp)
    shifts={(a,b) for a in range(hcap+1) for b in range(kcap+1)
            if abs(a*m-b*mp)<=c*B}
    exact=0
    for a in range(hcap+1):
        lo=max(0,(F(a*m-c*B,mp)).__ceil__())
        hi=min(kcap,(F(a*m+c*B,mp)).__floor__())
        exact+=max(0,hi-lo+1)
    assert exact==len(shifts)>0
    mult=Counter((a-a1,b-b1) for a,b in shifts for a1,b1 in shifts)
    assert max(mult.values())==mult[0,0]==exact
    assert all(abs(h*m-k*mp)<=2*B for h,k in mult)

    # Literal integer endpoints induced by real bounds.
    I=range(F(-17,3).__ceil__(),F(281,3).__floor__()+1)
    J=range(F(19,3).__ceil__(),F(164,3).__floor__()+1)
    assert len(I)==R and len(J)==B
    source={(r+j,r) for j in J for r in I}
    translated={(v-a*m,r-b*mp) for v,r in source for a,b in shifts}
    assert len(translated)<=(R+T+1)*(3*B+2)


def E(D,t):
    distance=abs(t-round(t))
    return min(F(D),1/(2*distance)) if distance else F(D)


def check_grids():
    n,N=35,44
    U,B=57,12
    harmonic=sum(F(1,j) for j in range(1,U+1))
    for mod,classes in ((n,(1,5,7,35)),(N,(1,4,11,44))):
        for q in classes:
            for a0 in (0,1%q,q-1):
                for theta in (F(0),F(1,mod),F(53,77),F(-1,3)):
                    for D in (B,U):
                        count=sum(E(D,theta+F(a,mod)) for a in range(a0,mod,q))/mod
                        assert count<=F(2*D,mod)+harmonic/q


def check_local():
    check_profiles()
    check_weighted_gcd()
    check_shift_support()
    check_grids()
    print("exact growing branch counts, gcd mean, shift cardinality, hard endpoints and grid constants passed",flush=True)


def replay_native():
    joint=run_path(str(JOINT))
    source=TWO.read_text()
    old="atoms = ((0,candidates[0]),(atom_side,candidates[1]))"
    assert source.count(old)==1
    source=source.replace(old,"atoms = ((0,candidates[0]),(0,candidates[1]),(1,candidates[2]))")
    patched={"__name__":"native_three_atom_dependency","__file__":str(TWO)}
    exec(compile(source,str(TWO),"exec"),patched)

    def loader(path):
        return patched if Path(path)==TWO else run_path(path)

    exact=joint["native_frequency"]

    def audit(phase,layer,atoms,h,k,m,n,mp,np,cp,cm,R,J,r,j,z,shifts,
              t,tp,S1,S2,tau,taub,i1,i2,s,old_delta):
        assert len(atoms)==3 and len({p for _,p in atoms})==3
        H=F(16*R,min(m,mp))
        L=F(J,min(m,mp))
        assert H>=1 and L>=1 and max(n,np)<=H*H
        for side,p in atoms:
            mod=n if side==0 else np
            other=np if side==0 else n
            assert mod%p**3==0 and mod%p**4!=0 and gcd(p,other)==1
            assert ledger_prime(p,3)==32
        return exact(phase,layer,atoms,h,k,m,n,mp,np,cp,cm,R,J,r,j,z,shifts,
                     t,tp,S1,S2,tau,taub,i1,i2,s,old_delta)

    replay=joint["replay_native"]
    replay.__globals__["run_path"]=loader
    replay.__globals__["native_frequency"]=audit
    replay(False)


if __name__=="__main__":
    assert sys.argv[1:] in ([],["--local-only"])
    check_local()
    if not sys.argv[1:]:
        replay_native()
