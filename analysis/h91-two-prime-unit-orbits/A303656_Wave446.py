#!/usr/bin/env python3
"""Independent replay of the #3205 allocation, descent and frozen controls."""
from hashlib import sha256
from itertools import product
from math import gcd, isqrt
from pathlib import Path
import re
import sys

NATIVE = "d7a0c4783c59624f41eaf118a20f02a7b39c51389a949a92c0df725ba9f2754c"
P, Q, k, r = 10079, 1439, 1621, 90227
C = P*Q
PI = ((64,15),(64,-15))
OMEGA = ((5,0),(6,1),(6,-1))
LAMBDA = (10,3)


def mul(x,y,d=11):
    return x[0]*y[0]+d*x[1]*y[1],x[0]*y[1]+x[1]*y[0]


def norm(x):
    return x[0]**2-11*x[1]**2


def conjugate(x):
    return x[0],-x[1]


def w(z):
    return 100*z**4+36*z*z+5


def prime(n):
    return n>1 and all(n%d for d in range(2,isqrt(n)+1))


def orbit_power(n):
    unit = LAMBDA if n>=0 else conjugate(LAMBDA)
    out = (1,0)
    for _ in range(abs(n)):
        out = mul(out,unit)
    return out


def alloc(z):
    X,Y = z
    root = -64*pow(15,-1,k)%k
    assert root*root%k==11
    flags = [(X+s*Y)%k==0 for s in (root,-root)]
    assert sum(flags)==1
    if X%5==Y%5==0:
        side = 0
    else:
        flags5 = [(X+Y*s)%25==0 for s in (-6,6)]
        assert sum(flags5)==1
        side = 1+flags5.index(True)
    return flags.index(True),side


def divides(z,f):
    den = norm(f)
    return all(v%den==0 for v in mul(z,conjugate(f)))


def orientation():
    assert all(norm(pi)==k for pi in PI)
    assert all(norm(omega)==25 for omega in OMEGA)
    assert norm(LAMBDA)==1 and mul(LAMBDA,LAMBDA)==(199,60)
    assert C%88==49 and k*C*C%88==45
    # Exhaust the actual frozen cofactor residue domain, including both
    # possible failed and successful residues. Conjugation preserves it.
    good = bad = 0
    for x,y in product(range(88),repeat=2):
        if norm((x,y))%88 != 49:
            continue
        accept = (x-4*(-1)**y)%11==0
        good += accept
        bad += not accept
        for z in (conjugate((x,y)),mul((x,y),LAMBDA)):
            assert ((z[0]-4*(-1)**z[1])%11==0)==accept
        for pi,omega in product(PI,OMEGA):
            tx,ty = mul(mul(mul((x,y),pi),omega),(C,0))
            candidates = [(tx,ty),mul((tx,ty),LAMBDA)]
            assert len([a for a,b in candidates if a%2==0])==1
            assert any(a%44==20 and b%2==1 for a,b in candidates)==accept
    assert good and good==bad
    print("frozen mod-88 residues by orientation:",good,bad)


def six():
    Z = 1008
    A, W = 50*Z*Z+9,w(Z)
    M = A*A+44
    v = (363830,79019)
    assert M==25*W and W%5 and W%k==0 and W%k**2
    assert norm(v)==W//k==63688242929 and v[0]>0
    assert Z%88!=0
    expected = ((5534482,-38231050),(71910442,267386150),
                (51417754,198822502),(1141114,15691162),
                (9359090,53529482),(2742050,-25296778))
    observed = []
    control = None
    for j,i in product(range(3),range(2)):
        seed = mul(mul(v,PI[i]),OMEGA[j])
        candidates = []
        # Enumerate both signs of the unit exponent independently of the
        # forward-parity then balancing descent in the archived replay.
        for n in range(-12,13):
            X,Y = mul(seed,orbit_power(n))
            assert norm((X,Y))==M
            if (X-A)%44==11 and Y%2 and 0<X and X*X<=100*M:
                candidates.append((X,Y,n))
        assert len(candidates)==1
        X,Y,n = candidates[0]
        R,D = 2*(X-A)//11,2*Y
        assert R>0 and R%8==2 and 11*R<=18*A
        assert D*D==11*R*R+4*A*R-16 and (11*R+2*A)**2<=10000*W
        assert alloc((X,Y))==(i,j)
        assert divides((X,Y),PI[i]) and not divides((X,Y),PI[1-i])
        assert [jj for jj,z in enumerate(OMEGA) if divides((X,Y),z)]==[j]
        if (i,j)==(0,1):
            control=(X,Y)
        observed.append((R,D))
        print("nonfrozen allocation / unit power / (R,D):", (i,j),n,(R,D))
    assert tuple(observed)==expected
    assert len({R for R,D in observed})==6
    assert 7113370**2+7255247**2==W
    assert 1390**2+383**2==w(12) and 12%88!=0
    for f in (PI[1],OMEGA[2],OMEGA[0]):
        den = norm(f)
        residue = tuple(x%den for x in mul(control,conjugate(f)))
        assert residue!=(0,0)
        print("wrong signed factor / denominator / numerator residues:",f,den,residue)
    assert alloc(conjugate(control))==(1,2)


def join(classes):
    a,m = 0,1
    for b,n in classes:
        g = gcd(m,n)
        assert (b-a)%g==0
        q = n//g
        digit = (b-a)//g*pow(m//g,-1,q)%q
        a,m = a+m*digit,m*q
    return a,m


def frozen(data):
    text = data.decode()
    E,S = (int(re.search(r"^"+key+r" = (\d+)$",text,re.M)[1]) for key in ("E","S"))
    gamma = tuple(map(int,re.search(r"^GAMMA = \((\d+),(\d+)\)$",text,re.M).groups()))
    assert gamma[0]**2-250*gamma[1]**2==1
    assert all(prime(x) for x in (P,Q,k,r))
    assert all(pow(11,(p-1)//2,p)==p-1 for p in (P,Q,r))
    assert C==14503681

    def times(x,y,m):
        return tuple(z%m for z in mul(x,y,250))

    def pell(n,m):
        v=(1,0)
        for j in bin(n)[2:]:
            v=times(v,v,m)
            if j=="1":
                v=times(v,gamma,m)
        return v

    def z(t,m):
        return pell(E+S*t,m)[1]

    def value(t,m):
        return w(z(t,m))%m

    def vunit(t,p):
        n=1
        while (v:=value(t,p**n))==0:
            n+=1
        return n-1,v//p**(n-1)

    def root_cycle(p,d):
        point = start = pell(E,p)
        step = pell(S,p)
        roots = []
        for t in range(d):
            if w(point[1])%p==0:
                roots.append(t)
            point=times(point,step,p)
            assert (point==start)==(t+1==d)
        return roots

    assert pell(S,2200)==(1,0)
    assert z(0,2200)%88==0 and z(0,2200)%25==8
    assert value(0,88)*pow(k*C*C,-1,88)%88==49
    assert value(0,25)%5!=0
    assert root_cycle(66587,2561)==[1725]
    d=197*229
    base=22025
    rroots=root_cycle(r,d)
    assert base in rroots
    # Find the first lifted digit by linearizing in the native r-root clock.
    first=pell(E+S*base,r*r)
    step=pell(S*d,r*r)
    assert step[0]==1 and step[1]%r==0
    slope=(400*first[1]**3+72*first[1])*(step[1]//r)*first[0]%r
    intercept=value(base,r*r)//r
    assert slope and value(base,r)==0
    even_phase=base+d*((-intercept*pow(slope,-1,r))%r)
    odd_phase=130488821
    assert even_phase==1184869857 and (even_phase-odd_phase)%d==0
    assert value(even_phase,r*r)==0 and value(odd_phase,r*r)!=0
    a,B=join(((6982058,5039*P),(205,719)))
    assert (a,B)==(1175107921,36516630239)
    previous=(P,Q,k,161263,1523,3547,13003,66587)
    expected = (
        (767614310432095860928562190232390994260,
         3103533795195778929287928163878875899541,80476,66107),
        (64631324164245514393583497656027420890866667,
         280022543739129545452861894442299335787885807,79139,9687),
    )
    for e,phase,receipt in zip((1,2),(odd_phase,even_phase),expected,strict=True):
        t,T=join(((a,B*P),(a+B*596,B*Q**2),(0,761),(43494,811*k),(phase,d*r**e)))
        tv,period,actual_unit,leading=receipt
        assert (t,T)==(tv,period)
        assert tuple(vunit(t,p)[0] for p in previous)==(2,2,1,0,0,0,0,0)
        assert vunit(t,r)==(e,actual_unit)
        assert actual_unit*pow(k*C*C,-1,r)%r==leading
        exponents=(3,3,2,1,1,1,1,e+1)
        for p,j in zip(previous[:-1]+(r,),exponents,strict=True):
            assert pell(S*T,p**j)==(1,0)
        assert t%197==158 and T%197==0 and 1725%197!=158
        assert vunit(t+T,r)==(e,actual_unit)
        print("frozen exact class / r-depth / W unit / V unit:",t,T,e,actual_unit,leading)
        if e==2:
            assert 31748**2%r==leading and 31748%r!=0
    print("native 90227 roots / common one-step normalized slope:",rroots,slope)


if __name__=="__main__":
    assert len(sys.argv)==2,"supply the pinned h91_first_joint_odd_veto.py"
    source=Path(sys.argv[1]).read_bytes()
    assert sha256(source).hexdigest()==NATIVE
    orientation()
    six()
    frozen(source)
