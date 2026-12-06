#!/usr/bin/env python3
"""Independent endpoint-conditioned bounds and raw Pell cell controls."""
from bisect import bisect_left
from fractions import Fraction as F
from hashlib import sha256
from math import gcd,isqrt,lcm
from pathlib import Path
from runpy import run_path
import sys

PROOF="e0921814a6fc6123029bb97f417d96be231c94d13afc50f26cef9093934bdaea"
REPLAY="a92cc276b540374c60de991540749e9032b60a42861c6bb7bf779570def8ee44"
NATIVE="d7a0c4783c59624f41eaf118a20f02a7b39c51389a949a92c0df725ba9f2754c"
HELP441="0f086bb28d03ecc68e301f40280bd433eea888107f9b22a2db7f00c61f4e5560"
HELP443="7f41a13459ac5b8a3df4df58915493be6d9892019c4c1a13d61c31045800285f"
MODES=((1,)*6,(3,)*6,(1,3,1,3,1,3))
THRESH=(304379,2117518,820000)
T0=107671037103
ANCHOR=197


def read(path,pin):
    raw=path.read_bytes()
    assert sha256(raw).hexdigest()==pin,path
    return raw


def block_extrema(m,coeff,step):
    # Evaluate candidate residues directly using strict prefixes.
    # Check the allowed neighboring residues on both sides of each jump,
    # rather than reproducing the producer's affine-segment traversal.
    assert m%step==0
    residues=sorted(a for a,c in coeff.items() if c)
    prefixes=[0]
    for a in residues:
        prefixes.append(prefixes[-1]+coeff[a])
    C=prefixes[-1]
    extremes=[]
    for r in range(step):
        candidates={r,m-step+r}
        for a in residues:
            floor_key=a-(a-r)%step
            if floor_key>=0:
                candidates.add(floor_key)
            if floor_key+step<m:
                candidates.add(floor_key+step)
        vals=[m*prefixes[bisect_left(residues,s)]-C*s for s in candidates]
        extremes.append((min(vals),max(vals)))
    return extremes


def build(groups,M,anchor):
    values=[(0,0)]*anchor
    for m,coeff in groups.items():
        assert M%m==0
        step=gcd(m,anchor)
        extrema=block_extrema(m,coeff,step)
        scale=M//m
        values=[(lo+scale*extrema[r%step][0],hi+scale*extrema[r%step][1])
                for r,(lo,hi) in enumerate(values)]
    return values


def exact_error(groups,M,lo,hi):
    N=hi-lo+1
    return sum(c*(M*((hi-a)//m-(lo-1-a)//m)-N*(M//m))
               for m,coeff in groups.items() for a,c in coeff.items())


def any_length_bounds(v,N):
    D=len(v)
    return (min(v[(r+N)%D][0]-v[r][1] for r in range(D)),
            max(v[(r+N)%D][1]-v[r][0] for r in range(D)))


def uniform(caps,rows,h,threshold):
    M=lcm(*(m for row in rows for _,_,m in row))
    grp=h["pass_groups"](h["moments_table"](rows))
    p=build(grp,M,1)
    v=build(grp,M,ANCHOR)
    D=ANCHOR
    lower,upper=min(lo for lo,_ in v),max(hi for _,hi in v)
    plain=F(p[0][1]-p[0][0],M)
    improved=F(upper-lower,M)
    assert improved < plain and improved < F(threshold,1000)
    # Finite exact controls: negative start, true wrap, and logical endpoints.
    for lo,hi in ((0,T0-1),(0,10**12),(T0-20,T0+21),(1175107921,1175107921),
                  (M-33,M+90),(-33,90)):
        delta=exact_error(grp,M,lo,hi)
        s,r=(hi+1)%D,lo%D
        assert v[s][0]-v[r][1] <= delta <= v[s][1]-v[r][0]
        a,b=any_length_bounds(v,hi-lo+1)
        assert a<=delta<=b
    assert exact_error(grp,M,37,36+M)==0
    # For the native 197 block, t=88 is a real signed jump.
    # Using hi instead of hi+1 treats a singleton as an empty prefix difference.
    native=grp[197]
    assert {a:c for a,c in native.items() if c}=={88:-1,90:-1,164:-1,166:-1}
    correct=F(exact_error({197:native},M,88,88),M)
    assert correct==-1+F(4,197)
    assert exact_error(grp,M,0,196)!=0
    # Display outward millionths certified without floating point.
    def million(x):
        ceil=-(-10**6*x.numerator//x.denominator)
        assert x < F(ceil,10**6)
        return f"{ceil//10**6}.{ceil%10**6:06d}"
    print("caps",caps,"plain <",million(plain),"197-conditioned <",million(improved))


def cell(h,E,S,G):
    P,q=10079,1439
    dP,dq=5039*P,719
    period=dP*dq
    assert gcd(dP,dq)==1
    r=6982058+dP*((205-6982058)*pow(dP,-1,dq)%dq)
    assert (r,period)==(1175107921,36516630239)
    assert r+2*period<T0<=r+3*period
    for p in (P,q):
        assert all(p%d for d in range(2,isqrt(p)+1))
        assert pow(11,(p-1)//2,p)==p-1 and p%4==3
    power=h["power"]
    W=h["value"]
    def value(t,p,k):
        z=power(G,E+S*t,p**k)[1]
        return W(z)%p**k
    assert power(G,S*dq,q)==(1,0) and power(G,S,q)!=(1,0)
    assert value(205,q,1)==0
    assert value(6982058,P,2)==0
    assert power(G,S,88)==(1,0) and power(G,E,88)[1]==0
    # With Z=0 mod 88, 1000*Z^2 is 0 mod 88 and U must be 40 mod 88.
    # At |Z|>=1, (1000 Z^2+216)^2 > 10000 W but the aligned 128 bound
    # is still below the original squared height.
    assert 216%88==128%88==40
    assert 2000*216-360000 +216**2-50000>0
    assert (360000-2000*128)>0 and (50000-128**2)>0
    assert 40*pow(P,-1,88)%88==72  # u=U/P after the exact division.
    ps=[p for p,_ in h["PARAMETERS"]]
    expected=((6247,394,295),(2163,939,210),(8158,45,125))
    for j,(punit,qunit,reduced_unit) in enumerate(expected):
        t=r+j*period
        assert value(t,P,3)==punit*P**2 and value(t,q,2)==qunit*q
        assert all(value(t,p,1)!=0 for p in ps[1:])
        normalized=100*value(t,q,2)*pow(P*P,-1,q*q)%(q*q)
        assert normalized==q*reduced_unit
    lock=lcm(5039*P**2,761,13*197,719*q)
    assert lock==1032198368578629288920039
    for p,k in ((P,3),(161263,1),(1523,1),(3547,1),(13003,1),(66587,1),(q,2)):
        assert power(G,S*lock,p**k)==(1,0)

    # The short CRT cell period is not a period of 1439 valuation.
    # Solve its affine first-lift progression for a genuine even read.
    a,b=(value(r+j*period,q,2) for j in (0,1))
    assert a%q==b%q==0
    slope=(b-a)//q%q
    assert slope==545
    j=(-(a//q)*pow(slope,-1,q))%q
    t=r+j*period
    assert (j,t)==(596,21765086730365)
    assert value(t,q,3)==1006*q*q and t>T0
    assert value(t,1523,2)==1205*1523
    print("Cell:", [r+j*period for j in range(3)], "outside-window false-period control:",t)


def main(path,helper441,helper443):
    read(path/"PROOF.md",PROOF)
    read(path/"ROOT_REPLAY.txt",REPLAY)
    read(helper441,HELP441)
    read(helper443,HELP443)
    h=run_path(str(helper441))
    h2=run_path(str(helper443))
    E,S,G=h2["native_params"](read(path/"h91_first_joint_odd_veto.py",NATIVE))
    terms={cap:h["native_rows"](E,S,G,cap)[0] for cap in (1,3)}
    for caps,threshold in zip(MODES,THRESH,strict=True):
        uniform(caps,[terms[cap][i] for i,cap in enumerate(caps)],h2,threshold)
    cell(h,E,S,G)
    print("PASS: independently checked endpoint bounds, finite false passes, and period adverse")


if __name__=="__main__":
    assert len(sys.argv)==4,"give #3199 source directory, independent Wave441.py and Wave443.py"
    main(*(Path(p) for p in sys.argv[1:]))
