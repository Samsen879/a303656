import sys
from fractions import Fraction as F
from hashlib import sha256
from math import isqrt, floor, ceil
from pathlib import Path

BASE = "c6faad4ba07aff12b5ceef830da1b89fee2f88cb0dc936b2f4165b8acb56f482"
LOG = "93b950853e110326211bdaba0c08620b9998d8bd118aca83004cc3a02a6aa706"
Z = 2**26
EPS = F(27, 10000)
C0 = F(693147, 10**6)*2**30
A0 = F(91, 100)*F(99, 100)*C0
B0 = F(621, 1000)*F(99, 100)*C0

def pinned(data, digest):
    assert sha256(data).hexdigest() == digest
    return data.decode()

def weight(k, j):
    if j == 0:
        return k % 2
    if j == 1:
        return 4*int(k % 8 == 4)
    return 4*int(k % 8 == 0)

def single(ln):
    mass = F(27, 10)
    h = sum(F(1,k) for k in range(1,9))
    w = sum(F(weight(k,j),k) for j in range(3) for k in range(1,9))
    l, u = ln(F(8))
    z = ln(F(Z))[0]
    bound = 3*l/2-F(5,Z)-w*(2*EPS+(1+EPS)*u)/z-4*h*isqrt(8*Z)/Z
    assert bound > mass
    assert 8*Z < 4*min(A0,B0)
    return (mass,8*Z*mass), (mass,8*Z*mass)

def order(ln):
    axes = (A0,B0)
    factors = (2,4,8)
    stops = [[floor(4*a*s/Z) for s in factors] for a in axes]
    J = max(max(r) for r in stops)
    G = 10**18
    logs = [(0,0)]
    for k in range(1,J+1):
        l,u = ln(F(k))
        logs.append((F(floor(G*l),G),F(ceil(G*u),G)))
    harmonic = [F(0)]
    for k in range(1,J+1):
        harmonic.append(harmonic[-1]+F(1,k))
    z = ln(F(Z))[0]
    assert J*Z < 2**35 and min(axes)>35
    masses = []
    for j in range(3):
        band = [F(0),F(0)]
        exact, logsum = F(0),F(0)
        for K in range(2,J+1):
            k = K-1
            w = F(weight(k,j),k)
            exact += w
            logsum += w*logs[k][0]
            l,u = logs[K]
            prime = (2*EPS*exact+(1+EPS)*(u*exact-logsum))/z
            powers = (exact+F(weight(K,j),K))*isqrt(K*Z)/Z
            if j==2:
                powers += 2*harmonic[K//2]/Z
            L = l/2-F((1,4,4)[j],Z)-prime-powers
            band.append(max(band[-1],F(floor(10**12*L),10**12)))
        masses.append(band)
    print("mass lower bound through 8Z",sum(row[8] for row in masses),flush=True)
    rows = []
    for a,ks in zip(axes,stops):
        M,T = F(0),F(0)
        for s,Kmax,band in zip(factors,ks,masses):
            assert F(Kmax*Z,s) <= 4*a
            M += band[Kmax]
            T += sum((band[K]-band[K-1])*F(K*Z,s)
                     for K in range(2,Kmax+1))
        rows.append((M,T))
    assert tuple(rows)==(
        (F(6586154913239,10**12),F(765454714600015872,244140625)),
        (F(6170533966361,10**12),F(539666048681377792,244140625)),
    )
    return tuple(rows)

def native_controls():
    records = (
        (3**16*5, ((3,16),(5,1)), 2, (4,2*3**15), ((2,),(2,3))),
        (4*3**16, ((2,2),(3,16)), 4, (2,2*3**15), ((2,),(2,3))),
        (3*Z, ((2,26),(3,1)), 8, (2**24,2**24), ((2,),(2,))),
    )
    for d,fac,s,orders,primes in records:
        assert d>Z and all(p**e<=Z for p,e in fac)
        v=1
        for p,e in fac:
            v*=p**e
        assert v==d
        for a,k,fs in zip((3,5),orders,primes):
            unit=d
            while unit%a==0:
                unit//=a
            assert k*s<=d and pow(a,k,unit)==1
            assert all(pow(a,k//p,unit)!=1 for p in fs)

def replay(base, root, variant, stage):
    source = pinned(base,BASE)
    g = {}
    p = root/"wave-309/sources/2458/guards.py"
    exec(pinned(p.read_bytes(),LOG),g)
    assert variant in ("single","order")
    native_controls()
    vals = (single if variant=="single" else order)(g["ln"])
    print(variant,"mass and weighted period",vals,flush=True)
    if stage=="coefficients":
        return
    assert stage in ("full","guards","tail","low","scalar")
    expected = {
        "single": (175552267090987306,175520149368348276),
        "order": (165482743661983233,165450625939344202),
    }[variant]
    def one(old,new):
        nonlocal source
        assert source.count(old)==1,old
        source=source.replace(old,new,1)

    def injection(var,cls,S,lhs):
        def rat(x):
            return f"{cls}({x.numerator},{x.denominator})"
        (m3,t3),(m5,t5)=vals
        text = "\n".join((
            f"    aa,bb={cls}(91,100)*c,{cls}(621,1000)*c",
            f"    WW={cls}(3,2)*({S}-L)+{cls}(8,5)",
            f"    assert WW>{rat(max(m3,m5))}",
            f"    Phi=2*((WW-{rat(m3)})/aa+(WW-{rat(m5)})/bb)"
            f"+({cls}(3*Z,4)+{rat(t3/2)}+{cls}(9,2)*{S})/aa**2"
            f"+({cls}(3*Z,4)+{rat(t5/2)}+{cls}(15,8)*{S})/bb**2",
        ))
        return f"    {var}=edit({var},{lhs!r},{text!r})\n"

    a = "    Phi = F(50,9)*(F(3,2)*(S-L)+F(8,5))/c+F(325,108)*Z/c**2+F(775,72)*S/c**2"
    b = "    Phi=Q(50,9)*(Q(3,2)*(SQ-L)+Q(8,5))/c+Q(325,108)*Z/c**2+Q(775,72)*SQ/c**2"
    mark = "extra=r'''"
    one(mark,mark+injection("a","F","S",a)+injection("b","Q","SQ",b))
    one("184274259825611038,184242142102972007",f"{expected[0]},{expected[1]}")
    sys.argv = ["replay_L20.py",str(root),stage]
    exec(compile(source,"<pinned L20 prefix>","exec"),{"__name__":"__main__"})

if __name__=="__main__":
    baseline = Path(sys.argv[1]).read_bytes()
    tree = Path(sys.argv[2]).resolve()
    case = sys.argv[3] if len(sys.argv)>3 else "single"
    stage = sys.argv[4] if len(sys.argv)>4 else "full"
    replay(baseline,tree,case,stage)
